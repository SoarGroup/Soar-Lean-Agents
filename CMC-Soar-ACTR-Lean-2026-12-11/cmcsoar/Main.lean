import Soar.Cycle
import Soar.Parse
import Soar.Store
/-!
# `soar-lean`: run a Soar program on the formal model

Usage: `soar-lean FILE.soar [-d N] [--wm] [--watch] [--rl] [--rl-values F] [--trace-file F] [--wm-file F] [--hints F]`

Runs `N` decision cycles (default 100, stopping at `halt`) and prints the decision trace in
the style of Soar's `watch 1`, any `write` output, and optionally the final working memory.
-/
open Soar

def wmLines (st : St) (all : Bool := false) : List String :=
  -- (the elements reachable from the states through elements, as Soar's `print --depth` from
  -- the states shows them: an identifier held only by a preference, such as an operator with a
  -- numeric-indifferent preference and no acceptable one, is in working memory but not shown)
  let wm := st.wm
  let shown := reach wm (st.goals.map (·.id) ++ st.neverLinked)
  (wm.filter (fun w => all || shown.contains w.id)).map fun w =>
    let act := if st.wma.on then s!" [{fmtG2 (st.wmaAct st.wmaS w true)}]" else ""
    s!"{w.id} {w.attr.toSoar} {w.val.toSoar}{act}{if w.acc then " +" else ""}"

/-- A float with nine decimal places (for comparison with Soar's printed values). -/
def fmtFloat (x : Float) : String :=
  let neg := x < 0
  let y := (if neg then -x else x) * 1000000000
  let n := y.round.toUInt64.toNat
  let ip := n / 1000000000
  let fp := toString (n % 1000000000)
  (if neg then "-" else "") ++ s!"{ip}." ++ "".pushn '0' (9 - fp.length) ++ fp

/-- The change in brace depth of a line of Soar source (ignoring `|…|` constants and
comments). -/
def braceDelta (l : String) : Int := Id.run do
  let mut d : Int := 0
  let mut inBar := false
  let mut prev := ' '
  for c in l.toList do
    if inBar then
      if c == '|' && prev != '\\' then inBar := false
    else if c == '|' then inBar := true
    else if c == '#' && (prev == ' ' || prev == '\t' || prev == ' ') && d == 0 then break
    else if c == '{' then d := d + 1
    else if c == '}' then d := d - 1
    prev := c
  return d

/-- Read a source file. Soar reads bytes: a file that is not valid UTF-8 (for example one with
Windows-1252 quotation marks in a comment) is read byte by byte as Latin-1. -/
def readSource (path : System.FilePath) : IO String := do
  let bs ← IO.FS.readBinFile path
  match String.fromUTF8? bs with
  | some t => pure t
  | none => pure (String.ofList (bs.toList.map fun b => Char.ofNat b.toNat))

/-- The name of the production a line starts, if it starts one (`sp {name`). -/
def prodNameOf (l : String) : Option String :=
  let t := l.trimAscii.toString
  if t.startsWith "sp" then
    let rest := (t.drop 2).trimAscii.toString
    let rest := if rest.startsWith "{" then (rest.drop 1).toString else rest
    match (rest.splitOn " ").filter (· != "") with
    | n :: _ => some ((n.splitOn "\n").headD n |>.trimAscii.toString)
    | [] => none
  else none

/-- Soar 9.6.5 `excise NAME…` at the top level removes the named productions loaded so far (a later
`sp` of the same name loads it again). The text is one expanded source file; each production is
from its `sp` line to the line where the braces close. -/
def applyExcise (text : String) : String := Id.run do
  -- items: a production (name, its lines) or another line
  let mut items : Array (Option String × Array String) := #[]
  let mut cur : Option (String × Array String) := none
  let mut depth : Int := 0
  for l in text.splitOn "\n" do
    match cur with
    | some (n, ls) =>
      let ls := ls.push l
      depth := depth + braceDelta l
      if depth ≤ 0 then items := items.push (some n, ls); cur := none; depth := 0
      else cur := some (n, ls)
    | none =>
      let ws := (l.trimAscii.toString.splitOn " ").filter (· != "")
      match ws with
      | "excise" :: names =>
        if names.all (fun n => !n.startsWith "-") then
          items := items.filter fun (n?, _) => match n? with
            | some n => !names.contains n
            | none => true
        else items := items.push (none, #[l])
      | _ =>
        match prodNameOf l with
        | some n =>
          depth := braceDelta l
          if depth ≤ 0 then items := items.push (some n, #[l]); depth := 0
          else cur := some (n, #[l])
        | none => items := items.push (none, #[l])
  if let some (n, ls) := cur then items := items.push (some n, ls)
  return "\n".intercalate (items.toList.flatMap fun (_, ls) => ls.toList)

/-- Soar 9.6.5's short option `-s` for `--set` (`epmem -s trigger dc`, `smem -s learning on`,
`rl -s learning on`, `wma -s activation on`): the text is rewritten to the long form the settings
readers take. -/
def normalizeSetOption (text : String) : String :=
  "\n".intercalate ((text.splitOn "\n").map fun l =>
    match (l.trimAscii.toString.splitOn " ").filter (· != "") with
    | c :: "-s" :: rest =>
      if ["epmem", "smem", "rl", "wma"].contains c then " ".intercalate (c :: "--set" :: rest) else l
    | _ => l)

/-- Follow `source`, `pushd`, `popd` and `cd` commands (outside productions), as Soar 9.6.5's
command line does: a sourced file is read from the current directory, and while it is read
the current directory is the file's own (checked 2026-10-30). The argument is the rest of the
line, without the braces or quotes around it (a path may contain spaces). A file that cannot
be read stops all loading, as in Soar ("Failed to open file for reading"; the rules read until
then are kept): the result's last component is then true. The result is one text, in loading
order. -/
partial def expandSource (dir : System.FilePath) (text : String) (stack : List System.FilePath := [])
    (fuel : Nat := 64) : IO (String × System.FilePath × List System.FilePath × Bool) := do
  let mut out : Array String := #[]
  let mut dir := dir
  let mut stack := stack
  let mut depth : Int := 0
  for l in text.splitOn "\n" do
    let line := l.trimAscii.toString
    let ws := (line.splitOn " ").filter (· != "")
    -- the argument: the rest of the line after the command word
    let rest : String := match ws with
      | c :: _ :: _ => ((line.drop c.length).trimAscii).toString
      | _ => ""
    let arg : String :=
      if (rest.startsWith "\"" && rest.endsWith "\"") || (rest.startsWith "{" && rest.endsWith "}") then ((rest.drop 1).dropEnd 1).toString
      else (ws.drop 1).headD ""
    if depth == 0 then
      match ws with
      | "source" :: _ :: _ =>
        let path := dir / arg
        if fuel == 0 then throw (IO.userError s!"source nested too deeply at {path}")
        match ← (readSource path).toBaseIO with
        | .error _ =>
          IO.eprintln s!"Failed to open file for reading: {arg} (loading stops there, as in Soar)"
          return ("\n".intercalate out.toList, dir, stack, true)
        | .ok t =>
          let fdir := path.parent.getD dir
          let (t', _, _, stop) ← expandSource fdir t [] (fuel - 1)
          out := out.push t'
          if stop then return ("\n".intercalate out.toList, dir, stack, true)
      | "pushd" :: _ :: _ => stack := dir :: stack; dir := dir / arg
      | ["popd"] => match stack with
        | d :: r => dir := d; stack := r
        | [] => pure ()
      | "cd" :: _ :: _ => dir := dir / arg
      | _ => out := out.push l
    else out := out.push l
    depth := depth + braceDelta l
  return ("\n".intercalate out.toList, dir, stack, false)

/-- An input script (`--input F`; see tools/simenv.py): lines `K + ID ^attr VALUE` and
`K - ID ^attr VALUE`, changes to the input link made before the input phase of decision
cycle K. `I2` is the input link; `#name` is an identifier the script names, given a number
from 1,000,000 up in order of first appearance. Lines `K svs LINE` are SGEL input for SVS,
sent before the input phase of decision cycle K (`Agent::SendSVSInput`). -/
def inputEnv (text : String) : Env :=
  let lines := (text.splitOn "\n").filterMap fun l =>
    match (l.trimAscii.toString.splitOn " ").filter (· != "") with
    | k :: op :: i :: a :: rest =>
      if (op == "+" || op == "-") && a.startsWith "^" && !rest.isEmpty then
        some (k.toNat!, op == "+", i, (a.drop 1).toString, " ".intercalate rest)
      else none
    | _ => none
  -- resolve names: each `+ … #name` makes a new identifier (as SML's CreateIdWME does); other
  -- uses refer to the latest one
  let (resolved, _, _) := lines.foldl (fun (acc : List (Nat × Bool × Nat × Sym × Sym) × List (String × Nat) × Nat)
      (k, add, i, a, v) =>
    let (out, names, next) := acc
    let cur (t : String) : Option Nat :=
      if t == "I2" || t == "input-link" then some inputLink else (names.find? (·.1 == t)).map (·.2)
    let (vSym, names, next) :=
      if v.startsWith "#" then
        if add then (Sym.id next, (v, next) :: names, next + 1)
        else ((cur v).map Sym.id |>.getD (.str v), names, next)
      else
        let t' := if v.startsWith "|" && v.endsWith "|" && v.length ≥ 2 then ((v.drop 1).dropEnd 1).toString else v
        let y : Sym := if t'.length < v.length then .str t' else match Parse.constOf v with
          | .ok y => y
          | .error _ => .str v
        (y, names, next)
    match cur i with
    | some n => (out ++ [(k, add, n, Sym.str a, vSym)], names, next)
    | none => (out, names, next)) ([], [], 1000000)
  -- SVS input: `K svs LINE`, the rest of the line as written (after `# ` comments are removed)
  let svsLines := (text.splitOn "\n").filterMap fun l =>
    let l := ((l.splitOn " # ").headD l).trimAscii.toString
    match (l.splitOn " ").filter (· != "") with
    | k :: "svs" :: _ :: _ =>
      k.toNat?.map fun n => (n, ((l.drop k.length).trimAscii.toString.drop 3).trimAscii.toString)
    | _ => none
  { input := fun dc _ =>
      (resolved.filter (·.1 ≤ dc + 1)).foldl (fun (acc : List WME) (_, add, n, a, v) =>
        let w : WME := { id := n, attr := a, val := v }
        if add then acc ++ [w] else acc.erase w) []
    svsIn := fun k => (svsLines.filter (·.1 == k)).map (·.2) }

/-- The empty semantic store with the settings read from the file. -/
def smemInit (cfg : Parse.SMemConfig) : SMemDB :=
  { activateOnQuery := cfg.activateOnQuery, frequency := cfg.frequency, baseLevel := cfg.baseLevel,
    baseDecay := cfg.baseDecay, baseUpdate := cfg.baseUpdate, baseThreshes := cfg.baseThreshes,
    baseOffset := cfg.baseOffset, baseInhibition := cfg.baseInhibition, thresh := cfg.thresh,
    activateOnAdd := cfg.activateOnAdd, spreading := cfg.spreading, spBaseline := cfg.spBaseline,
    spContinue := cfg.spContinue, spLimit := cfg.spLimit, spDepth := cfg.spDepth, spLoop := cfg.spLoop,
    spWmaSource := cfg.spWmaSource, spEdgeUpd := cfg.spEdgeUpd, spEdgeFactor := cfg.spEdgeFactor }

/-- Options that take a value, and flags that do not (every other argument is the file). -/
def valueOptions : List String :=
  ["--chunks-file", "-d", "--trace-file", "--wm-file", "--hints", "--rl-values", "--smem-file",
   "--ep-file", "--settings", "--mem-support", "--smem-debug", "--wma-debug", "--input",
   "--rete-debug", "--db-dir"]
def flagOptions : List String := ["--wm", "--watch", "--rl", "--no-rete", "--check-match", "--all-wm"]

/-- The file to run: the last argument that is neither an option nor an option's value. -/
partial def positionalArg (file : Option String := none) : List String → Option String
  | [] => file
  | o :: r =>
    if valueOptions.contains o then positionalArg file r.tail
    else if flagOptions.contains o then positionalArg file r
    else positionalArg (some o) r

def main (args : List String) : IO UInt32 := do
  -- the value of an option, and all the values of one that may be repeated
  let optVal (o : String) : Option String := (args.zip (args.drop 1)).findSome? fun (a, b) => if a == o then some b else none
  let optVals (o : String) : List String := (args.zip (args.drop 1)).filterMap fun (a, b) => if a == o then some b else none
  let file := positionalArg none args
  let n := ((optVal "-d").map String.toNat!).getD 100
  let showWM := args.contains "--wm"
  let tf := optVal "--trace-file"
  let wf := optVal "--wm-file"
  let hf := optVal "--hints"
  let watch := args.contains "--watch"
  let rlOn := args.contains "--rl"
  let rvf := optVal "--rl-values"
  let smf := optVal "--smem-file"
  let epf := optVal "--ep-file"
  let some file := file | do
    IO.eprintln "usage: soar-lean FILE.soar [-d N] [--wm] [--trace-file F] [--wm-file F]"; return 2
  let src ← readSource file
  let (src, _, _, _) ← expandSource ((System.FilePath.mk file).parent.getD ".") src
  let src := normalizeSetOption (applyExcise src)
  -- Soar 9.6.5 stops sourcing at a production it cannot parse ("Production addition failed"),
  -- keeping what came before: cut the text at that production (as the command line's `source`
  -- abandons the file and the files that sourced it)
  let src ← match Parse.parseFile src with
    | .error e =>
      match (e.splitOn "in production ").getLast?.map (fun r => (r.splitOn ":").headD "") with
      | some n =>
        -- the production that fails: the first one of that name whose text does not parse
        -- after what comes before it (a file may redefine a rule; simple-robot-with-avoidance-star)
        let sep := "sp {" ++ n
        let pieces := src.splitOn sep
        let ok (x : String) : Bool := match Parse.parseFile x with | .ok _ => true | .error _ => false
        let cut := (List.range pieces.length).drop 1 |>.find? fun k =>
          let pre := sep.intercalate (pieces.take k)
          let body := ((pieces.getD k "").splitOn "sp {").headD ""
          ok pre && !ok (pre ++ sep ++ body)
        match cut with
        | some k => do
          IO.eprintln s!"warning: {e}; loading stops there, as in Soar"
          -- Soar excises a rule of the same name as soon as it has read the name, before the
          -- rest fails to parse (parser.cpp `parse_production`)
          pure (applyExcise (sep.intercalate (pieces.take k) ++ s!"\nexcise {n}\n"))
        | none => pure src
      | none => pure src
    | .ok _ => pure src
  let ac := Parse.agentConfig src
  let cfg ← match Parse.smemConfig src with
    | .ok c => pure c
    | .error e => do IO.eprintln s!"parse error: {e}"; return 1
  match Parse.parseFile src with
  | .error e => IO.eprintln s!"parse error: {e}"; return 1
  | .ok pm =>
    IO.println s!"{pm.length} productions loaded"
    let hints ← match hf with
      | some f => do
        let ls ← IO.FS.lines f
        pure (ls.toList.filterMap fun l => match l.splitOn " " with
          | k :: rest => some (k.toNat!, " ".intercalate rest)
          | _ => none)
      | none => pure []
    -- `database file`: a store kept at `path` (relative paths under `--db-dir D` if given)
    let dbDir := optVal "--db-dir"
    let dbPath (p : String) : System.FilePath :=
      let fp := System.FilePath.mk p
      match dbDir with | some d => if fp.isAbsolute then fp else System.FilePath.mk d / fp | none => fp
    let readStore (p : String) : IO (Option String) := do
      if ← (dbPath p).pathExists then pure (some (← IO.FS.readFile (dbPath p))) else pure none
    let smemFile := cfg.database == "file" && cfg.path != ""
    let db0 ← if smemFile && cfg.append then
        match ← readStore cfg.path with
        | some txt => match Store.getSMem (Store.tokens txt) with
          | some stored => pure (SMemDB.reopen stored (smemInit cfg))
          | none => do IO.eprintln s!"cannot read the semantic store {cfg.path}"; return 1
        | none => pure (smemInit cfg)
      else if smemFile then
        match ← readStore cfg.path with
        | some txt => pure (((Store.getSMem (Store.tokens txt)).map (SMemDB.reopenEmpty · (smemInit cfg))).getD (smemInit cfg))
        | none => pure (smemInit cfg)
      else pure (smemInit cfg)
    let mut sdb := db0
    -- the symbols in the agent's symbol table while the commands run: the predefined ones and
    -- the constants of the loaded rules (`SMemDB.cliRemove`)
    let agentSyms := Parse.symbolOrder ("\n".intercalate (pm.map Production.toSoar))
    for o in cfg.ops do
      sdb := sdb.runOp agentSyms.contains o
      if let .backup f := o then IO.FS.writeFile (dbPath f) (Store.render (Store.putSMem sdb))
    let db := sdb
    let pol : RLPolicy := match ac.policy with
      | "q-learning" => .q | "on-policy-gq-lambda" => .onGQ | "off-policy-gq-lambda" => .offGQ | _ => .sarsa
    let dec : RLDecay := match ac.decay with
      | "exp" => .exp | "log" => .log | "delta-bar-delta" => .deltaBarDelta | _ => .normal
    let rlp : RLParams := { learning := rlOn || ac.rlLearning == some true, alpha := ac.alpha, gamma := ac.gamma, temporalExtension := ac.temporalExtension, hrlDiscount := ac.hrlDiscount,
                            policy := pol, lambda := ac.lambda, etTolerance := ac.etTolerance, decay := dec, eta := ac.eta, theta := ac.theta, temporalDiscount := ac.temporalDiscount }
    let symOrd := Parse.symbolOrder src
    let st0 : St := { St.init with hints := hints, verbose := watch, rl := rlp, reteOn := !args.contains "--no-rete", checkMatch := args.contains "--check-match" }
    -- RL templates: the loaded rules' duplicate keys and names, and the template counter
    -- (`rl_update_template_tracking`: a loaded rule named rl*…*N moves it past N)
    let tmplNum (nm : String) : Option Nat :=
      if nm.startsWith "rl*" && nm.length ≥ 6 then ((nm.splitOn "*").getLast?.bind String.toNat?) else none
    let tc := pm.foldl (fun c p => match tmplNum p.name with | some k => if k > c then k + 1 else c | none => c) 1
    let st0 : St := { st0 with rlKnownKeys := (pm.filter (!·.template)).map Production.dupKey, rlTemplCount := tc,
                               rlKnownNames := pm.map (·.name) ++ symOrd.filterMap (fun y => match y with | .str t => some t | _ => none) }
    let st0 : St := { st0 with maxElab := ac.maxElab, maxGoalDepth := ac.maxGoalDepth, waitSnc := ac.waitSnc, keepTopOprefs := ac.keepTopOprefs }
    let st0 : St := { st0 with smemOn := cfg.enabled, smem := db, wma := Parse.wmaConfig src }
    let ec := Parse.epConfig src
    let edb : EpDB := { trigger := ec.trigger, graphMatch := ec.graphMatch, exclusions := ec.exclusions, gmOrder := ec.gmOrder, phaseSel := ec.phaseSel, balance := ec.balance }
    let epFile := ec.database == "file" && ec.path != ""
    let edb ← if epFile && ec.append then
        match ← readStore ec.path with
        | some txt => match Store.getEp (Store.tokens txt) with
          | some stored => pure (EpDB.reopen stored edb)
          | none => do IO.eprintln s!"cannot read the episodic store {ec.path}"; return 1
        | none => pure edb
      else pure edb
    let st0 : St := { st0 with epOn := ec.enabled, ep := edb, chunkCfg := Parse.chunkConfig src, multi := Parse.multiAttributes src, symRank := symOrd.toArray, symIx := symOrd.enum.foldl (fun m (k, y) => m.insert y k) {} }
    -- commands given with `--settings "c₁; c₂"` run before the file
    let pre := optVals "--settings"
    let (xc, seed) := Parse.exploreConfig ("\n".intercalate (pre.flatMap (·.splitOn ";")) ++ "\n" ++ src)
    let st0 : St := { st0 with explore := xc, rng := MT.seed (seed.getD 0) }
    -- `svs` commands, in order (the top state exists when they run)
    let st0 : St := (Parse.svsConfig src).foldl (fun (st : St) d => match d with
      | .enable => st.svsEnable
      | .disable => { st with svs := { st.svs with on := false } }
      | .enableSub => { st with svs := { st.svs with inSub := true } }
      | .disableSub => { st with svs := { st.svs with inSub := false } }
      | .sgel nm text => match st.goals.find? (fun g => s!"S{g.id}" == nm) with
        | some g => st.svsSgel g.id text
        | none => st) st0
    let env ← match optVal "--input" with
      | some f => do pure (inputEnv (← IO.FS.readFile f))
      | none => pure ({} : Env)
    let st := st0.run pm env n
    -- the stores kept in files, written when the agent ends (Soar closes its databases then)
    if smemFile && (cfg.enabled || !cfg.ops.isEmpty) then
      IO.FS.writeFile (dbPath cfg.path) (Store.render (Store.putSMem st.smem))
    if epFile && st.ep.connected then
      IO.FS.writeFile (dbPath ec.path) (Store.render (Store.putEp st.ep))
    if watch then
      for l in st.firings do IO.println l
    for l in st.log do IO.println l
    unless st.out.isEmpty do
      IO.println "--- write output ---"
      IO.println (String.join st.out)
    if st.halted then IO.println "System halted."
    if showWM then
      IO.println "--- working memory ---"
      for l in wmLines st do IO.println l
    if let some f := tf then IO.FS.writeFile f ("\n".intercalate st.log)
    if let some f := wf then IO.FS.writeFile f ("\n".intercalate (wmLines st (args.contains "--all-wm")))
    if let some f := rvf then
      let rules := (pm ++ st.chunks ++ st.rlGen).filterMap fun p => p.rlInit?.map (p.name, ·)
      let st := rules.foldl (fun (st : St) (n, v) => st.rlMod n fun x => { x with init := some v }) st
      IO.FS.writeFile f ("\n".intercalate (rules.map fun (nm, _) =>
        let ev := (st.rlRefValue nm).getD 0
        let c := ((st.rlEntry nm).map (·.count)).getD 0
        s!"{nm} {c} {ev}"))
    -- `--mem-support F`: the support of each memory-system result element on a result link
    if let some f := optVal "--mem-support" then
      let resIds := st.wm.filterMap fun w => if w.attr == .str "result" then (match w.val with | .id n => some n | _ => none) else none
      let ls := st.prefs.filterMap fun p =>
        if resIds.contains p.id && ((st.instById p.inst).map (·.kind == .memory)).getD false &&
           st.wm.any (fun w => w.id == p.id && w.attr == p.attr && w.val == p.val) then
          some s!"{p.attr.toSoar} {if p.osup then ":O" else ":I"}" else none
      IO.FS.writeFile f ("\n".intercalate ((ls.toArray.qsort (· < ·)).toList))
    if let some f := smf then
      let db := st.smem
      let ls := db.ltis.flatMap fun l =>
        (db.edgesOf l).map (fun e => s!"{l} {e.attr.toSoar} " ++ match e.val with
          | .const (.float b) => fmtFloat (Float.ofBits b)
          | .const c => c.toSoar
          | .lti m => s!"@{m}") ++
        [s!"{l} ACT {match db.spread.fake.find? (fun (x : Nat × Fake) => x.1 == l) with
          | some (_, f) => f.value
          | none => ((db.ltiAct.find? (fun (x : Nat × Float) => x.1 == l)).map (fun (x : Nat × Float) => x.2)).getD 0}"]
      IO.FS.writeFile f ("\n".intercalate ls)
    -- `--rete-debug F`: the Rete's size and the new matches it did not have
    if let some f := optVal "--rete-debug" then
      let wmNow := st.wm
      let tts := ((st.tt.filter (fun (w, _) => wmNow.contains w)).mergeSort (fun a b => a.2 ≤ b.2)).map fun (w, t) => s!"{t}: {w.id} {w.attr.toSoar} {w.val.toSoar}{if w.acc then " +" else ""}"
      let lv := (st.rete.live.toList.mergeSort (fun a b => a.2 ≤ b.2)).map fun ((n, ts), k) => s!"live {k} {n} {ts}"
      let showT (t : Test) : String := " ".intercalate (t.map fun x => match x with
        | .var v => s!"<{v}>" | .const c => c.toSoar | _ => "~")
      let co := pm.map fun p => s!"order {p.name}: " ++ " ".intercalate ((placeGoals (soarCondOrder st.rank st.multi (reteConds p.conds))).map fun (i, c) =>
        match c with
        | .pos q => s!"[{i.getD 99}]({showT q.id} ^{showT q.attr} {showT q.val}{if q.goal then " G" else ""})"
        | _ => "-(...)")
      let lv := lv ++ co
      IO.FS.writeFile f (s!"{reprStr st.rete}\nmisses {st.rete.misses}\n" ++ "\n".intercalate (st.rete.missEx ++ tts ++ lv))
    -- `--wma-debug F`: each working-memory element's decay history, as Soar's `wma --history`
    if let some f := optVal "--wma-debug" then
      let ls := st.wm.filterMap fun w =>
        (st.wmaS.el (st.ttOf w)).map fun e =>
          s!"{w.id} {w.attr.toSoar} {w.val.toSoar} [{fmtG2 (st.wmaAct st.wmaS w true)}] :: ({e.histRefs}/{e.total}, first @ d{e.first}) " ++
          " ".intercalate (e.hist.map fun (dc, n) => s!"{n}@d{dc}") ++ s!" refs={e.refs}"
      IO.FS.writeFile f ("\n".intercalate (ls ++ [s!"cycle {st.wmaS.cycle}"]))
    -- `--smem-debug F`: the activation bookkeeping (clock, access records, histories, prohibits)
    if let some f := optVal "--smem-debug" then
      let db := st.smem
      let ls := [s!"clock {db.clock}"] ++ db.accTimes.map (fun (l, t, f) =>
          s!"acc {l} n={((db.accesses.find? (·.1 == l)).map (·.2)).getD 0} last={t} first={f}") ++
        db.history.map (fun (l, h) => s!"hist {l} {h}") ++ db.prohib.map (fun (l, d) => s!"prohib {l} dirty={d}") ++
        [s!"spread inWm={db.spread.inWm} adds={db.spread.adds} rems={db.spread.rems} spreadTo={db.spread.spreadTo}",
         s!"spread cur={db.spread.cur.map fun ((s, r), (n, nN)) => (s, r, n, nN)}",
         s!"spread like={db.spread.like} trajNum={db.spread.trajNum}",
         s!"spread fake={db.spread.fake.map fun (l, f) => (l, f.base, f.spread, f.value)}",
         s!"spread traj={db.spread.traj}"]
      IO.FS.writeFile f ("\n".intercalate ls)
    if let some f := optVal "--chunks-file" then
      IO.FS.writeFile f ("\n\n".intercalate (st.chunks.map (fun c => chunkToSoar (storedRule st.rank st.multi c))))
    if let some f := epf then
      let db := st.ep
      let ls := (List.range (db.time - 1)).flatMap fun k =>
        (db.episode (k + 1)).map fun (p, a, v, l) =>
          s!"{k + 1} {p} {a.toSoar} " ++ match v with
            | .node n => if l != 0 then s!"#{n}@{l}" else s!"#{n}"
            | .const (.float b) => fmtFloat (Float.ofBits b)
            | .const c => c.toSoar
      IO.FS.writeFile f ("\n".intercalate ls)
    return 0
