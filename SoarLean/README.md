# SoarLean: agentgen, the World library, worldcheck, rosiegen and familygen (candidate of 2 January 2027)

## Candidate of 2 January 2027 (`SoarLean-2027-01-02-candidate.zip`, for library v2.79 and later)

The release of 31 December below, whose zip it replaces, with one change: the repeated-situation rule (L14-068) follows L5-013.
It tests `^tried-tied-operator` on the evaluate-operator state, in place of `^look-ahead-operator` there and `^local-version` on
the look-ahead world. Changed in `spec_backend.py` (`repeat_rules`) and `Compile.lean` (`repeatRules`).

Why: the library makes `^local-version` from its own bookkeeping (`^stamp`, `^look-ahead-steps`), and a learned rule keeps what
its result rests on. So rules learned from a repeated situation tested `(<w> ^look-ahead-steps <n> ^stamp <v>)`, and applied in
fewer places (missionaries and cannibals, seed 1, 300 decisions: 26 of 46 learned rules; now none). With learning off the old
rule did no harm. Without either test the rule fires before the operator is applied, and learns to reject every operator.

Six stored agents have the rule, and are generated again. Decisions, seeds 1, 2, 3, `chunk only`, limit 5,000:

| Agent | Before | After |
|---|---|---|
| missionaries-cannibals | not solved | 960, 925, 956 |
| towers-of-hanoi | not solved | 3632, 3146, 3597 |
| blocks-world | 269, 224, 183 | 159, 222, 153 |
| water-jug | 565, 444, 345 | 413, 413, 280 |
| eight-puzzle | 1622, 1597, 921 | 1037, 1204, 590 |
| bridge-and-torch | 1981, 2260, 2202 | 1356, 1372, 1531 |

- "After" is the same on Soar 9.6.6 (built from source, e6d0e90) and Soar-Rust 0.1.0 in all 18 runs; "before" was run on Soar-Rust.
  Every action was replayed on the task description: all are legal, and the goal holds at the end.
- With `chunk never`, seed 1, decisions change by 0 to 10 percent (blocks-world 345 and 345, water-jug 654 and 717, eight-puzzle
  2367 and 2437, bridge-and-torch 4548 and 4618); missionaries and hanoi still reach the limit.
- On Soar 9.6.5, which the library does not support, missionaries-cannibals is still not solved within 5,000 decisions.
- Checked with Lean 4.35.0: all agents generated again, nothing else changes; worldcheck: 595 files, no violation. worldcheck does
  not check L5-013. No stored agent of path A has the rule, so the Lean form was built but not run.
- Not done: the full regression runs, and the 2-episode and `chunk always` runs.

## Release of 31 December 2026 (`SoarLean-2026-12-31-release.zip`, for library v2.79 and later)

Candidate (b) of 30 December below, packaged with library v2.87. Its sources are unchanged; only this README differs. Library
v2.87 adds no reserved name (`reserved_names.py --check`), and the shared copies of the generator files are identical. The Lean
programs were not built again and the agents not generated again: nothing they are made from has changed since the candidate's checks.

## Candidate of 30 December 2026 (b) (for library v2.79 and later; its zip is replaced by the release of 31 December)

The release of 30 December below, whose zip it replaces, with three changes (gaps that the Soar-Rust project found while regenerating the agents, 30 Dec 2026):
- **Goals over a relation that goes away and comes back** (L8-032, L11-003). `worldgen/goal_pass.py` refused them ("nothing says
  that an object has no ^on, which an operator removes"), 11 of the 19 PDDL agents among them. It adds `^no-<relation>` for the
  objects that the goal names; an operator that adds the relation removes it, and now an operator that removes the relation
  gives it back. So each pair of objects in the goal always has exactly one of the two. It still stops where the goal does not
  name every argument of such a relation, since another object may then still have it.
- **An operator that adds the same relation twice** (a swap) got two rules of one name for `^no-<relation>`, and Soar kept the second only. They are numbered.
- **No rules file for a refused task**: `spec_backend.py` left an empty file, which loads as an agent that does nothing. It now
  removes the file, also an older one, and exits with the error as before. `world_backend.py` builds its text before it opens the file.

The library and the Lean sources are unchanged. Checked with Lean 4.35.0 (148 jobs) and Soar 9.6.5:
- Every stored agent (Rosie with its search-control variants, English, classic-AI, WorldSpec paths A and B, the 67 family
  variants) comes out identical. worldcheck, one run per agent: 0 violations in 576 files and in the 19 PDDL agents.
- The 19 PDDL agents are generated, with a `pddl2ws.py` merged from the branch `pddl-tasks-2026-11-23` and the naming fix of
  7 December (that folder is not on main). A Fast Downward plan for each replays to the goal in the WorldSpec semantics.
- The 11 agents that were refused, and a small test domain with a move, a swap, a lift and a drop: in every world looked at, the
  real one and those of look-ahead, each pair of the goal had exactly one of the relation and `^no-<relation>` (300 decisions
  each, and up to 1,500 decisions with random operators in the real world).
- Runs of the 19, seed 1, 5,000 decisions, learning off and chunk only: 4 are solved, with valid plans (Blocksworld-3ops 1 and
  2, Ferry 1, Mystery). Up to 60,000 decisions with learning off, seeds 1 and 2, Blocksworld-4ops 1 and 3 are solved too, and
  Blocksworld-4ops 1 to 3 and Ferry 2 and 3 take the same decisions as the agents made with the goal pass off. The rest reach the limit: the
  search, as before (To-do row 63).
- Not done: runs with other learning settings, and storing the PDDL agents (the Soar-Rust project regenerates them).

## Release of 30 December 2026 (for library v2.79; its zip is replaced by candidate (b))

Contains candidate (b) of 29 December below, whose zip it replaces, with three changes:
- **Relation goals** (L8-034, L11-005): `worldgen/wg.py` and `familygen` (`Family/Task.lean`) declare `^desired-named-relation` in
  place of `^desired-relation`, so learned rules keep the goal's object handles as constants. With `^desired-relation`,
  worldgen's eight puzzle ran out of memory with chunk only. **The generated agents need library v2.79.**
- **Fifteen puzzle** (`Family/Families/EightPuzzle.lean`): the start that can reach the goal, as in the stored agents since
  28 December.
- `World/Reserved.lean` made again (adds `remembered-counter-range`, library v2.75).

Which agents change: worldgen's blocks world, eight puzzle and Hanoi, and 17 files of familygen's variants (blocks world, Towers of
Hanoi, fifteen puzzle). No stored Rosie, English or WorldSpec agent declares a relation, so none of them changes.

Checked with Lean 4.35.0 (148 jobs) and Soar 9.6.5: worldcheck finds no violation in the changed agents. All 85 runs of the
agents of those three families and generators (seeds 1 to 3, every learning setting) have the same outcome, decisions and
actions as with library v2.51 and its agents.

Regenerated and compared with the stored outputs:
- Rosie, English and classic-AI `gen.py` (search-control variants included): every rule file identical.
- WorldSpec, 15 tasks: `rosiegen json` equals the stored JSON; paths A and B identical apart from the header line. `rosiegen
  check` on all 34 example states: no maintained-relation error. `rosiegen replay` accepts all 68 successful plans.
- familygen: 67 variants, stored as `Tasks/Families/families-world-lean-2026-12-30.zip`.
- `check_goal_values.py`: ok for every agent. Both convention specifications equal `gen_spec.py`'s output except the date.
- Not done: the PDDL agents (not on this branch; the Soar-Rust project regenerates them).

Results with library v2.79: `Tasks/Results on library v2.79 (2026-12-30).xlsx`.

## Candidate of 29 December 2026 (b) (for library v2.73; its zip is replaced by the candidate of 30 December)

Contains candidate (a) below. The generators and worldcheck follow the conventions decided on 28 and 29 December. Every
generated agent stays runnable.

Generators (paths A and B together, through the shared Python pass):
- **Every goal mark is true or false** (L8-032, L3-110, L6-020). New last step `worldgen/goal_pass.py`: from the rule that gives
  `^goal-met` (or a per-object mark) true, it writes the rules that give it false, each from something that is true in the
  world. Where the unmet case is that a relation is absent, it uses the opposite relation the operators keep (`clear` for
  `below`) or adds `^no-<relation>`, kept by the operators (L11-003). It stops with an error when it finds no such rule. Agents of
  several files (families) are not covered: eight-puzzle has its own two new rules.
- **The library marks desireds achieved and unachieved** (L8-018, L8-034). `wg.py` declares them on the problem space, as path A
  and B already did. The Rosie and English agents no longer have rules of their own that test for a missing property.
- **Values from the start** (L3-052): the records of the Hanoi search-control rules start as `none`; the zebra and wizards
  properties start as `false`.
- **Run mode** (L8-031, L3-093): tic-tac-toe uses `environment-end` in place of its own halting operator.
- **Seven arguments** (L10-018): the default output form lists argument1 to argument7.
- **Reward** (L11-006): mac-rl sets `^flags.rl true` and leaves the rewards for success and failure to the library.
- **Goal limit** (L16-051): the artists generator sets it for more than five pairs.

worldcheck:
- accepts operators with 0 to 7 arguments (it refused more than 3; L9-010) and 10 desireds (it said 6; L8-004);
- its reserved names (L6-004, L6-005) are made from the library by `agentgen/tools/reserved_names.py` (`World/Reserved.lean`).
  The operator list now has output-wait, ground-init, ground-wme and ground-finish;
- new checks: an operator has no state attribute of the libraries (L6-004); no rule tests that a flag is absent (L6-020); a
  goal mark that a rule gives true has a rule that gives it false (L8-032);
- reports current convention IDs. The old W- IDs could name a different row.

Checked with Lean 4.35.0 (148 jobs) and Soar 9.6.5:
- worldcheck, one run per agent: 0 violations in the generated task rules (103 files) and in familygen's 67 variants.
- Paths A and B are identical apart from the header line for all 15 WorldSpec tasks; `rosiegen json` equals the stored JSON.
- `check_goal_values.py`: in 99 of the 100 agents that changed (three-wizards has no derived goal mark), every goal mark had exactly one value at every decision, in the real
  world and in look-ahead (60 decisions without learning; up to 250 with learning, 100 for suko, kakuro and survo).
- Before and after with library v2.73, 99 of those agents, seeds 1 and 2, learning on and off, up to 3,000 decisions or 25 s: 393 of 396
  pairs have the same outcome, decisions and actions. In the other 3 (artists, survo) the old agent ran out of time and the new
  one reached 3,000 decisions. 18 pairs in all had a run that hit the time limit. Tic-tac-toe, seeds 1-10: the same results,
  2 or 3 decisions more for the library's ending.
- familygen: the variants differ from before in comments, the two new eight-puzzle rules and mac-rl's rewards. mac-rl
  (seeds 1-3) gets the same rewards at the same decisions.
Not done (part of the full release evaluation): the PDDL agents, whose tasks are not in the repository, the Thor tasks, and
longer runs. The agents in the `soar-conv` folders follow the other conventions and are not regenerated.

## Candidate of 29 December 2026 (a) (for library v2.69; its zip is replaced by candidate (b))

The release of 8 December with one change, World-Conventions L16-051 (JL, 29 Dec 2026): a WorldSpec task whose flags set
`max-evaluation-depth` above 20 also gets `soar max-goal-depth`, twice the depth plus 10, because the library's limit of 50
states is enough for a depth of 20 only. Paths A (`agentgen/WorldSpec/Compile.lean`) and B (`worldgen/spec_backend.py`)
write the same command.

Checked with Lean 4.35.0: `lake build agentgen worldcheck rosiegen familygen` succeeds (146 jobs). Path B writes the same
rules as before for the stored JSON of all 26 WorldSpec tasks (none sets a depth above 20). With a depth of 24 given to
Tower of London, paths A and B are identical apart from the header line. Not done: the other checks of a release
(familygen's outputs, worldcheck on the generated rules, runs).

## Release of 8 December 2026 (`SoarLean-2026-12-08-release.zip`, for library v2.51)

The candidate of 7 December (b) (below) released for library v2.51, with no source change. Built with Lean 4.35.0
(`lake build agentgen worldcheck rosiegen familygen`, 146 jobs).

Regenerated and compared with the stored outputs (sweep r54, 8 Dec 2026; `Tasks/` sources from the PC):
- familygen: 67 variants identical to `Tasks/Families/*/world-lean` (the W-TOP-021 and W-TOP-013 fixes of the 7 Dec (b)
  candidate were committed on 7 Dec); worldcheck on the families' 473 world-lean files: 0 violations.
- Rosie `gen.py`: every rule file identical, including the 6 Lean-path files and the 19 search-control variants
  (`gen.py --control`).
- English world agents (artists, mc, wizards, zebra), English families and worldgen: identical.
- Paths A and B identical for all 12 WorldSpec tasks; `rosiegen json` equals the stored JSON for all 12.
- PDDL agents (`Tasks/PDDL/tools/pddl2ws.py`, path B): the 10 stored rule files identical.
- worldcheck on the generated task rules (125 files, PDDL agents included): 0 violations in every stored file. The 18
  violations listed below for the 7 Dec release were fixed on 7 Dec (zebra, Rosie record-path, artists, tic-tac-toe). The
  sweep's artists-2p variant (not stored; built from its own `gen.py`) has 2 W-TOP-022 (the cross proposals), the
  pattern fixed in artists-world on 7 Dec.

Results with library v2.51: `Tasks/Results on library v2.51 (2026-12-08).xlsx`.

## Candidate of 7 December 2026 (b) (`SoarLean-2026-12-07b-candidate.zip`)

The release of 7 December with one change:
- **worldcheck W-TOP-022** (`agentgen/World/RulePred.lean`, `superDesiredTied`; World-Conventions L9-029, proposed
  7 Dec 2026): a means-ends proposal that records `^super-desired <d>` must tie the operator to `<d>`, that is `<d>` appears
  in some condition other than `(<ds> ^desired <d>)` and `(<ds> ^unachieved <d>)`. Otherwise `<d>` is any unachieved desired
  and the operator is proposed once per unachieved desired (artists with one desired per person: 126 candidates in
  place of 21; Soar – To-do row 40). Built with Lean 4.35.0 (`lake build worldcheck`, 41 jobs).

Run over the generated task rules (114 files) and the families' world-lean programs (473 files), 7 Dec 2026:
- W-TOP-022 in two English world agents, both with one desired, so no operator is duplicated today:
  zebra-world (the 11 eliminate proposals and assign) and mc-world (the 5 crossing proposals). artists-world was
  fixed the same day (proposals on `^unachieved-desireds true`).
- The families' world-lean programs, which the release did not check, have no W-TOP-022 but 23 W-TOP-021 (a task-operator
  proposal that also makes another preference: arithmetic 9, blocks-world 10, pyramid 2, count-add-smem 1,
  count-in-substate 1) and 1 W-TOP-013 (towers-of-hanoi move-disc: ^argument-count 3 but 2 arguments); not yet examined.

## Release of 7 December 2026 (`SoarLean-2026-12-07-release.zip`, for library v2.50)

The candidate of 4 December (below, as last updated on 5 December) released for library v2.50, with no source change.
Built with Lean 4.35.0 (146 jobs: agentgen, worldcheck, rosiegen, familygen). The shared copies (`wg.py`, `convpass.py`,
`check_derived.py`, `world_backend.py`, `worldspec_py.py`) are byte-identical in every place the release checklist names,
so `Soar-library-dev/tools/worldgen-v27.zip` stays current.

Regenerated and compared with the stored outputs (6 Dec 2026):
- familygen: 67 variants identical to `Tasks/Families/*/world-lean`.
- Rosie `gen.py`: 108 rule files identical; 6 Lean-path files (Hanoi, fox-goose-bean, KenKen, paths A and B) and the
  19 search-control variants (`gen.py --control`, Tower of Hanoi 3, 4 and 5 disks and missionaries-and-cannibals) were
  stale and are committed regenerated. The search-control variants differ only in their `optimize-attribute` hint counts
  (the stored files predate the current `wg.py`).
- Paths A and B identical for all 12 WorldSpec tasks; worldgen 8 outputs identical; agentgen Water Jug 9 variants.
- worldcheck on the generated task rules: 18 violations in 8 files, not fixed in this release (Soar – To-do):
  W-TOP-021 (11 zebra proposals), W-APP-010 (Rosie record-path, 4), W-TOP-001 (artists raise-max-evaluation-depth,
  tic-tac-toe game-over).
- `rosiegen check` on all 34 example states: no maintained-relation error. `rosiegen replay` of every WorldSpec run:
  as in the previous sweep; the bridge-and-torch plans are refused at their first action (`cross-two [ann, bob] is not
  legal`) although Soar's runs succeed, as before this release (Soar – To-do).

Results with library v2.50: `Tasks/Results on library v2.50 (2026-12-07).xlsx`.

## Candidate of 4 December 2026 (`SoarLean-2026-12-04-candidate.zip`, for library v2.50; not a release)

The 1 December release with the changes library v2.50 needs, and the WorldSpec extensions of the LeanBuild line merged in.
Built with Lean 4.35.0 (146 jobs). Not released: it is for running the existing regression tests against v2.50.

- **Many proposals, cutoff-search.** Library v2.50 moved the cutoff-search comparison from agent-world to
  selection-world, so the replacement rules carry the library's new names in both paths
  (`agentgen/WorldSpec/ManyProposals.lean`, `worldgen/spec_backend.py`):
  - `selection-world*elaborate*cutoff-search-candidate` (was `agent-world*elaborate*cutoff-search-candidate`);
  - `selection-world*compare*evaluate-operator*cutoff-search` (was `agent-world*compare*evaluate-operator*cutoff-search`).

  Preferences unchanged. Of the stored generated agents, only instant-insanity and bridge-and-torch change (two lines each).
- **worldcheck reserved operator names** (`agentgen/World/Check.lean`, `reservedOps`): the library v2.50 operator
  names added (`stuck-wait`, `declare-stuck`, `fail-task`, `fail-subgoal`, `implementation-completed`, `smem-query`,
  `smem-retrieve`, `smem-store`); the `count-*` operators, no longer in the library, removed (World-Conventions L6-005).
- **WorldSpec extensions merged from the LeanBuild line** (base: the 30 November release): rewards and rl, an
  opponent, indifferent and priority (`WorldSpec/Json.lean`, `Sem.lean`, `Types.lean`, `Compile.lean`, `WorldSpec.lean`,
  `RosieGen.lean`, `worldgen/worldspec_py.py`, `worldgen/spec_backend.py`), with the tasks `LeftRightEnglish`,
  `TictactoeEnglish` and `KnightsEnglish`. The release line had many proposals but not these extensions; the LeanBuild
  line had these extensions but not many proposals. Consequence: the English family agents whose proposal bound is 20 or
  more (arithmetic 120, eight-puzzle, kenken, knights) now gain the many-proposals block (4 comment lines and 8 `:default`
  rules); their stored rules, generated on the LeanBuild line, lack it. The other 10 English agents regenerate identically.
- **familygen, blocks-world-operator-subgoaling-relevant** (`Family/Families/BlocksWorld.lean`,
  `blocks-world*propose*move-block*clearing`, JL 4 Dec 2026): the clearing move no longer puts a block onto an object
  that a desired of the state needs clear. On library v2.50 the variant otherwise loops with chunk always (two
  preconditions of one operator undo each other; see Tasks/Families/README.md, 4 December 2026). The other blocks-world
  variants regenerate unchanged.
- **familygen, knights-8** (`Family/Families/Knights.lean`, JL 4 Dec 2026): stops after 20 closed tours, as the stored
  variant has since the hand edit of 28 Nov 2026 (To-do rows 22 and 47); knights-6 keeps 100. familygen now regenerates
  both knights variants identical to the stored ones, so regenerating no longer undoes the edit.
- **Library goal checking (5 Dec 2026, JL; World-Conventions L8-034), on by default.** The two rules that create the
  problem space declare `^desired-property-achieved <a> ^desired-property-unachieved <a>` for each attribute the task's
  desireds test (`goal-met`, `goal-part`, the phase and termination `-met` attributes), and the task's own pair of
  achievement rules is left out; agent-world's general rules mark the desireds, as for Thor-Soar. Each agent has two
  rules fewer. `WS_LIBRARY_ACHIEVEMENT=0` in the environment (rosiegen compile, `Task.libraryAchievement`; spec_backend,
  `library_achievement`) gives the rules of before, byte for byte. Path A equals path B either way. Runs on library v2.50
  with it on, against the same agents with it off: classic-AI WorldSpec 27 of 27 identical (outcome, decisions,
  actions; chunk only), English families 99 of 99 seed runs identical (results, decisions, chunks), tic-tac-toe 60 of 60
  games identical. The stored classic-AI and English family agents (23) are regenerated with it. familygen has the same
  change as an option, off by default for now (below). The Rosie path (World/Compile.lean) is not changed.
- **familygen, library goal checking (5 Dec 2026, JL; L8-034), on by default (JL, 14:24).** `Task.libraryAchievement`
  (Family/Task.lean): the state achievement kinds `.objectState` and `.relationState` give no rules; `declareDesireds`
  puts `^desired-property-achieved` / `^desired-property-unachieved` for each property and `^desired-relation` for each
  relation that the variant's desireds use (read from the actions that make desireds) on every rule that creates one of
  the task's problem spaces (its name or `achieveSpaces`). The operator kinds (`.objectOperator`, `.relationOperator`)
  are kept. Each variant has two rules fewer, four where it had both state kinds. **On by default** since
  14:24 (`WS_LIBRARY_ACHIEVEMENT=0` turns it off): with it off familygen writes the variants of before, byte for byte. With it
  on, the families batch on library v2.50 (204 jobs) succeeds everywhere, and 520 of 564 seed runs are identical; the
  others are in blocks-world-hierarchical-lookahead (fewer decisions), mac-look-ahead and mac-look-ahead-numeric (more
  or fewer), and water-jug-hierarchy and -chunk (episode 2 longer in 2 of 3 seeds, e.g. 161 -> 1,684 decisions)
  (blocks-world-operator-subgoaling-relevant differs only by its fix of 4 Dec). water-jug-hierarchy: tie order, not
  behavior (episode 1 identical in 100 seeds; episode 2 over 100 seeds not significantly different, Mann-Whitney
  p = 0.36). blocks-world-hierarchical-lookahead: its move-block substate space was the library's, so it got no
  declarations; fixed by the next item (now identical to the option off). mac-look-ahead and -numeric: tie order too (the
  same five tied moves are proposed in a different order from decision 3; over 50 seeds, chunk only, every run succeeds
  with the same plan lengths and Mann-Whitney p = 0.50 and 0.91 for episode 1; mac-look-ahead without chunking, 12 seeds,
  p = 0.34).
- **familygen, problem spaces of operator-implementation substates (5 Dec 2026, JL; World-Conventions L7-008, L9-022;
  library v2.50 no longer creates them).** `substateSpaces` (Family/Task.lean): for every name the variant's rules test
  as `^problem-space.name` that no rule of the variant creates (a look-ahead state's space does not count) and that names
  an operator the variant proposes, a rule `<task>*elaborate*problem-space*<operator>` gives the substate of that
  operator the space of the same name, under the conditions the library rule had (`(state <s> ^name <op>
  ^superstate.operator <so>) (<so> ^name <op> ^pre-conditions-satisfied true)`); it is written after the task's
  problem-space rules and gets the declarations of `declareDesireds` when the space is in `achieveSpaces`. 17 variants
  get 41 rules (arithmetic 8 variants, blocks-world-hierarchical, -hierarchical-lookahead, -hrl, -hrl-3level,
  count-add-smem, count-in-substate, pyramid-hierarchical, water-jug-hierarchy and -chunk); the other variants are
  unchanged. Substates that only wait for an external action, or whose space no task rule tests, get no space.
  WorldSpec (both paths) and the Rosie path write no task rules for operator substates, so they need none. Families
  batch (204 jobs) on the library without the agent-world rule: every run succeeds; decisions, results and chunks
  identical to the 4 Dec baseline except blocks-world-operator-subgoaling-relevant (its own fix); 31 seed runs fire 1 to
  10 rules fewer (the library rule's firings in substates that need no space).
- **WorldSpec, limit dead ends (5 Dec 2026, evening, JL; on by default since 19:48, `WS_LIMIT_DEADEND=0` turns them off
  and gives the rules of before; To-do rows 3 and 63).** Both paths (Compile.lean `limitDeadEndRules`, spec_backend.py `limit_dead_end_rules`). For a losing
  condition "a quantity of one object > L" whose quantity only grows, by at least m per operator (every update adds
  another object's positive integer property), and a per-object goal "every x of a type has rel(x, target)": one failure
  rule per goal object, quantity > L - m and the object's rel is to something other than the target, tested
  positively. Why: bridge-and-torch chunk only seed 1 learned, near decision 270, a rule rejecting "ann and bob cross"
  at 15 minutes that omitted where cy was (the goal was unmet only because cy had not crossed, and nothing tested that
  positively), and later rejected the finishing move. Of the 15 WorldSpec tasks and 14 English agents only
  bridge-and-torch changes (4 rules); paths A and B agree with it on and off. bridge-and-torch, seeds 1-50, chunk only:
  50 of 50 succeed (without: 48; seeds 1 and 27 fail), mean 2,206 decisions (without: 2,303 on the successes), plan
  5 crossings; seeds 1-10 without learning: 10 of 10 both ways. Stored Tasks/webtasks/classic-ai/bridge-and-torch rules
  regenerated with it (19:5x).
- **Checks.** The 15 WorldSpec tasks: path A (rosiegen and convpass) equals path B (spec_backend) apart from the header
  line; rosiegen's JSON equals the stored JSON; the 12 classic tasks' rules are unchanged by the merge. The 14 English
  family descriptions regenerate with identical JSON and Lean. Regression runs on library v2.50: see the status of
  4 December 2026 in the Soar project.

## Release of 1 December 2026 (`SoarLean-2026-12-01-release.zip`, for library v2.49)

The 30 November release plus one piece of generated search control, many proposals, in both WorldSpec paths.

- **Why.** Four default-world comparison rules bind two acceptable operators on the state before testing either:
  - `agent-world*compare*goal-completed*task-operator`
  - `agent-world*compare*task-operator-smem-query`
  - `agent-world*compare*task-operator-non-task-operator`
  - `agent-world*compare*evaluate-operator*cutoff-search`

  With n operators proposed together, each holds n(n-1) partial matches before its selective test removes them. On the
  hand-written Mastermind split agent (96 to 256 guesses proposed together) they doubled the run time, and replacing
  them restored it (`Tasks/webtasks/simon-tatham/mastermind/README.md`).
- **What.** `agentgen/WorldSpec/ManyProposals.lean` (path A) and `worldgen/spec_backend.py` (`proposal_bound`,
  `many_proposals`, `MANY_PROPOSALS_RULES`, path B) compute a bound from the description alone. For each task
  operator they multiply its parameters' domain sizes in the initial world, then sum over the operators:
  - an untyped parameter ranges over every object;
  - the slot parameter of the slot order counts 1.

  At 20 or more, the task rules gain:
  - a comment after the assumption ledger stating the bound;
  - at the end of the rules, before any learning block, eight `:default` rules: four that mark the compared operator
    on the state, and four that replace the library rules of the same names and join the mark with one acceptable
    operator.

  Preferences are unchanged; matching grows with n instead of n squared. Below 20 nothing is emitted, since the
  replacements save nothing there.
- **`convpass.py`** (worldgen and agentgen/tools; the Rosie tools copy updated to match): a rule written with
  `:default` is a library-style rule and is left as written. No stored generated rule uses `:default`, so no other
  output changes.
- **Checks** (Lean 4.35.0, library v2.49, Soar 9.6.50 kernel):
  - `lake build agentgen worldcheck rosiegen familygen`: 140 jobs, warnings only.
  - WorldSpec, 12 tasks: paths A (after convpass) and B give identical rules.
  - Nine tasks' rules are unchanged; their bounds range from 3 to 18.
  - Three gain the note and the eight rules: Tower of Hanoi (bound 21), bridge-and-torch (40) and Instant Insanity
    (72). Their diffs are additions only.
  - Old and new rules make the same actions and decisions on Instant Insanity seeds 1-3 (90, 70 and 242 decisions) and
    on bridge-and-torch seed 1 (cap 20,000), in the same CPU time within noise.
  - The bound overestimates: preconditions keep the actual proposals in these three tasks well below it, so they gain
    nothing.
  - Tower of Hanoi's stored rules come from the direct generator, not path B, so they are unchanged.
- **Not done:**
  - `rosiegen check` and `rosiegen replay` (descriptions unchanged).
  - The copy of `convpass.py` in `Soar-library-dev/tools/worldgen-v26.zip`.

## Release of 30 November 2026 (`SoarLean-2026-11-30-release.zip`, for library v2.49)

This release is the 29 November candidate (the sections below, from 27 to 30 November, developed on git branch
type-attribute) with no further source change. Release checks (RELEASE-CHECKLIST.md):
- The 27 November release and the 28 and 29 November candidates are merged: every file the 28 November candidate changed
  is in this release as changed there or changed further; nothing removed.
- Lean 4.35.0: `lake build agentgen worldcheck rosiegen familygen` succeeds (138 jobs), no `sorry`; every WorldSpec
  `wellFormed` theorem is proved.
- `rosiegen json` equals the stored `*-worldspec.json` of all 12 WorldSpec tasks; path A (`rosiegen compile`, after
  `convpass.py`) and path B (`spec_backend.py`) give identical rules for all 12; path B equals the stored rules of the
  classic-AI tasks.
- Shared copies byte-identical: `wg.py`, `convpass.py`, `check_derived.py`, `type_pass.py`, `static_pass.py`,
  `world_backend.py` (worldgen/, Rosie tools, `Soar-library-dev/tools/worldgen-v26.zip`); `worldspec_py.py` (worldgen/,
  `Tasks/webtasks/tools/`).
- Not done: `rosiegen check` on every example state and `rosiegen replay` on every run (also not done for v2.48).

## Changes of 30 November 2026 (for library v2.49)

Goals over every object of a kind as one desired per object in every generator (World-Conventions L8-032; JL 29 Nov
2026: "apply to all generators - if it isn't correct for them, we need to know").

- WorldSpec and English (paths A and B: `Compile.lean` `perObjectGoal`, `perObjectBlock`, `goalPartRule`;
  `spec_backend.py` `per_object_goal`, `per_object_block`, `goal_part_rule`): a goal "every x of type T: body(x)", without
  phases or a filter, over 2 to 10 initial objects of T, is given as one desired per object, (h ^goal-part true). One
  elaboration per object, with its handle as a constant, sets ^goal-part true on it when it meets its part; the ^goal-met
  rule stays for the state checks. ^goal-part is not copied into look-ahead worlds, objects of type T are not static
  (with static objects the look-ahead wrote ^goal-part onto the real objects: vacuum-world made no move), and ^desired is
  declared above the other hints. Paths A and B give the same rules apart from the convention pass.
- Why one rule per object: with one rule over a variable object, a rule learned from a success left each desired's
  handle a variable, and several desireds could match one object (the inequalities between the desireds are lost, as in
  the kernel defect ebc-lost-constraints). English towers-of-hanoi learned "small to c succeeds" with only the large disk
  on c and, with learning, made no move in 30,000 decisions; goose-fox-beans the same.
- familygen (`Family/Task.lean` `matchHints`): ^desired is declared above every other hint when the initial desireds
  have more than one desired, as in wg.py. eight-puzzle and eight-puzzle-expected-value (`Family/Families/EightPuzzle.lean`)
  have one desired per tile, (tK ^at-home true), in place of (board ^solved true); fifteen-puzzle keeps one (15 > 10).
  Decisions unchanged in all 18 changed variants that were run (seeds 1-3, chunk only and never).
- Results, seeds 1-3, cap 30,000, decisions (before -> after), library v2.49 candidate with the two-step desired counts:
  - instant-insanity: chunk never 19-20k -> 493-777; chunk only 300 s -> 70-242.
  - goose-fox-beans: chunk only 1,826-2,803 -> 1,608-2,721; chunk never 5,355-6,239 -> 5,483-7,394.
  - English towers-of-hanoi: chunk only 6,909-10,291 -> 6,154-9,165; chunk never within noise.
  - bridge-and-torch: chunk only 2,589-2,794 -> seed 1 cap, 2,076, 2,145 (its learned failure rules; the negated
    unachieved test, Soar - To-do row 3); chunk never within noise.
  - vacuum-world, muddy-children: unchanged.

## Changes of 29 November 2026 (for library v2.49)

Repeated-situation control, one convention for family and WorldSpec/English agents (World-Conventions L14-068; JL
29 Nov 2026; Soar - To-do row 43): the generated rule `*elaborate*failure*repeated-situation` compares the look-ahead
world with each ancestor world object by object, one positive condition per object of `types` (its `rel` tuple) and per
listed property, and ends the evaluation as a failure, `(<s> ^failure <ds>)`, as the family agents do. It replaces the
concat signature (`^repeat-signature`, with its `^steps` guard) and the depth-exceeded ending of 28 Nov. With every value
in a positive condition, a learned rule keeps the ancestor test, so the failures no longer become reject rules that
apply off the path (the reason for depth-exceeded on 28 Nov). Paths A (`Compile.lean` `repeatRules`) and B
(`spec_backend.py` `repeat_rules`) give the same repeat rules (checked on bridge-and-torch). Seeds 1-3, against the
28 Nov form: bridge-and-torch chunk only, first run, 0/3 to 3/3 solved (2,589-2,794 decisions), chunk never
5,405-5,512; English blocks-world, eight-puzzle and water jug within noise; English towers-of-hanoi 1.6-2.2 times as
many decisions (held out of routine runs), because L4-004's random continuation no longer picks the rejected repeated
move, which had ended the path at once.

Matching hints (World-Conventions L11-009, revised; JL 29 Nov 2026): every generator (`worldgen/wg.py`,
`worldgen/spec_backend.py` `match_hints`, `agentgen/WorldSpec/Compile.lean` `matchHints`, `agentgen/Family/Task.lean`)
now declares each type set `^T` with the number of objects of that type (at least 2) instead of the number of all
objects; `^object` keeps the object count. In `wg.py` (worldgen, Rosie, English world), a task with more than one desired
also declares `^desired` above every other hint (the largest other size plus the number of desireds), so a learned rule
that tests several desireds follows each to its object first (one desired per object, L8-032: eight-men-raft exhausted
memory in `add_chunk_to_rete` without it). Sweep r15, seeds 1-3: no losses in the test set (all halts unchanged),
Families, worldgen (48/48), English families and English world agents; Rosie 232 to 239 successes; WorldSpec 64 to 63
(bridge-and-torch chunk only seed 1, a row-44 effect).

## Changes of 28 November 2026 (for library v2.49)

Repeated-situation control (WorldSpec `Task.repeatControl`; Soar - To-do row 44; JL 28 Nov 2026):
- The generated rule tested `^versioned-operator` on the look-ahead world, which library v2.47 replaced with
  `^versioned-tag`, so from v2.47 the control never fired (bridge-and-torch and the English blocks-world,
  missionaries-cannibals, towers-of-hanoi and eight-puzzle). It now tests `^local-version` (an operator has been applied
  to the look-ahead world). Bridge-and-torch, chunk never, seeds 1-3: 13,663 / 8,669 / 14,658 decisions before,
  6,169 / 7,362 / 7,241 with the rule firing (failure ending, below: 5,809 / 7,147 / 5,950); 5 crossings in all.
- A repeated situation now ends the evaluation as depth-exceeded, not as a failure (rule
  `*elaborate*depth-exceeded*repeated-situation`, `(<s> ^depth-exceeded <ds>)`). It fails only because of its path,
  and with learning on, failures from it became reject and evaluation rules that applied off the path (bridge-and-torch
  chunk only, seed 1: failure at decision 126 after crossing cy over and back). The library learns no rule from
  depth-exceeded (as for L4-004).
- `RepeatControl.props`, a list of (type, property): for each initial object of a listed type, in handle order, its
  listed properties in name order are combined into one signature per world, `(<w> ^repeat-signature <rs>)`,
  `(<rs> ^steps <n> ^value (concat ...))`, compared with each ancestor world in one equality test. The signature is
  i-supported and lags the effects by one elaboration wave, so it records the look-ahead step it was built at and only a
  signature of the current step is compared (without that check, water jug seed 1 took 202 actions). `rel` may now be
  "" (properties only). spec_backend.well_formed refuses a repeat control with neither, or a listed property that an
  object of the type lacks. Paths A (`Compile.lean` `repeatSignature`, `repeatRules`; `Types.lean`, `Json.lean`) and B
  (`spec_backend.py` `repeat_signature`, `repeat_rules`; `worldspec_py.py` prints `props` in the Lean description) give
  the same rules apart from the convention pass, checked on bridge-and-torch and on water jug compiled by rosiegen.
- `WorldSpec/Tasks/BridgeAndTorch.lean` brought up to the current description (no cost search, A-BT6 of 28 Nov; A-BT7).
- First use: the English water jug (`repeatControl={'props': [('jug', 'amount')]}`, A-WJ5).

## Changes of 27 November 2026 on git branch type-attribute (for library v2.49)

Typed objects also held under their type (World-Conventions L7-029, JL 27 Nov 2026; To-do row 15): the generators write a
world's typed objects in the set of their type, (<objs> ^block <A> <B> ^table <T>), keep each object's ^type, and put an
object with no type under ^object; the library adds every typed object to ^objects.object as well, so ^object holds every
object as in v2.48. A rule finds an object of a known type as ^objects.T <x> without testing (<x> ^type T), and tests
^objects.object where it does not know the type; no generated rule tests an object set through a variable attribute
(Soar cannot index one). Types come from ^type tests, constant handles, operator arguments, WorldSpec parameter types and
universal-goal expansions; an untyped relation argument has no object-set test (L3-104). Matching hints (L11-009): each
type set and ^object sized by the number of objects; a type whose name is also another attribute gets none.
- Python text generators (Rosie gen.py, worldgen gen_*.py, English-world gen.py): `worldgen/type_pass.py`, the last step
  of `wg.Task.text` and `wg.finish` (`Task.type_attribute`, default True). Types are read per scope: the top-level
  conditions, each negated conjunction with its own; a negated single condition gives no type and keeps its ^type test.
  `wg.hint_blocked_attrs` finds the types that get no hint.
- WorldSpec, paths A and B together: `Compile.lean` (`scanTypes`, `tattr`, `objSet`, `hintBlockedAttrs`, `matchHints`)
  and `spec_backend.py` (`CS.scan`, `tattr`, `obj_set`, `HTYPE`, `match_hints`) declare each object variable under the
  type its rule gives it; paths A and B identical on all 12 tasks (path A with agentgen/tools/convpass.py, as before).
- familygen: `Family/Task.lean` `typeAttr` (operator argument types from the proposals; L3-104 for untyped relation
  arguments), applied in `Variant.render` after the static marks and L9-011; `Variant.matchHints` per type.
- Library v2.49 candidate (Soar/soar-library on the branch): selection-world*elaborate*world*objects*object; look-ahead
  copies through ^object as in v2.48, each copy joining its type set as its attributes are copied; each copy writes its
  own copy-map entry; relations are copied through the copy map as in v2.48 (static objects map to themselves).
  Variants tried and measured on 27 Nov (type sets only with variable-attribute, type-specific or $-marked copy rules, a
  ^typed-object index) are in the library's CHANGES.md.

## Release of 27 November 2026 (`SoarLean-2026-11-27-release.zip`, for library v2.48)

Joins `SoarLean-2026-11-26-release.zip` with the generator changes of 26-27 November (the `^fixed` candidate of
26 November, `Soar-library-dev/candidates/SoarLean-fixed-candidate`, is merged and superseded). Paths A (Lean) and B
(Python) changed together.
- **Static objects and shared relations** (World-Conventions L7-028). An object of the initial world that no rule other
  than the initialize rule changes gets `^static true`; a relation no rule changes whose arguments are all static is
  declared with `^share-relation` in place of `^copy-relation`. WorldSpec: `spec_backend.static_info`,
  `Compile.lean Task.staticInfo`. Families: `Family/Task.lean staticInfo`, `markStatic`. Generators that write Soar
  directly (Rosie, worldgen, English-world agents): new `worldgen/static_pass.py` (`mark_static`), called by `wg`.
- **`^fixed` substructure** (L7-017 to L7-024; criteria in L7-022). With look-ahead, a type that some rule changes and
  that has at least 3 constant properties no rule writes keeps them under `^fixed`, which look-ahead copies share; rules
  read them as `^fixed.<p>`. A property name is fixed on every type that has it or on none; properties a desired tests
  stay flat; no `^fixed` when a rule tests the type's properties through a variable or disjunctive attribute
  (`^<a>`, `^<< a b >>`; added 27 Nov after the regenerated three-wizards agent failed, `static_pass._varattr_types`,
  `Family/Task.lean varAttrTypes`). Look-ahead detection: `static_pass.has_lookahead`, Lean `hasLookahead`.
- **Operators without preconditions** (L9-011). Proposed with `^pre-conditions-satisfied true` in place of an empty
  `^desireds` structure (`convpass.no_precondition_form`, Lean `noPreconditionForm`), unless a rule tests the operator's
  `^desireds` (`tests_operator_desireds`). `agentgen/tools/convpass.py` is the worldgen copy.

Checked 27 November 2026 (Lean 4.35.0, `cmcsoar-release-2026-11-14` beside `agentgen`, Soar 9.6.6, library v2.48):
- `lake build agentgen worldcheck rosiegen familygen`: 138 jobs, warnings only.
- WorldSpec, 12 tasks: paths A and B write the same rules apart from the header; `rosiegen json` equals the Python JSON
  and the stored JSON. The nine classic-AI rule files change by static marks, shared relations and L9-011 only (none meets the `^fixed` criteria; of the WorldSpec tasks only the KenKen Lean path has `^fixed`).
- familygen: 67 variants; 306 files unchanged, 167 change by L7-028 and L9-011 only (no family meets the `^fixed`
  criteria). `Tasks/Families/families-world-lean-2026-11-27.zip`.
- Rosie (51 folders, with the search-control variants and the Lean paths lean-a and lean-b): 74 of 76 rule files change,
  by static marks, shared relations, `^fixed` (13 tasks) and L9-011 only. English-world agents: C1 only (artists, mc,
  wizards, zebra). English family agents (9): static marks and L9-011 only. worldgen gen_*.py: static marks and L9-011
  (`Soar-library-dev/tools/worldgen-v25.zip`). Shared copies (`wg.py`, `convpass.py`, `static_pass.py`) identical in
  `SoarLean/worldgen`, `Tasks/From-English/rosie-teaching/tools`, `agentgen/tools` (convpass) and worldgen-v25.
- Water Jug: `agentgen water-jug-desc`, `world_backend.py`: 33 rules; `check_derived.py` passes; `worldcheck --task`:
  0 violations. `worldcheck --task` on every regenerated agent: the same violations as the stored agents, none new.
- Results (`Tasks/Results on library v2.48 (27 Nov 2026).xlsx`): Rosie 124 of 150 runs succeed (v2.47: 121; gained
  8-men-on-a-raft, lost none); classic AI 21 of 27, tic-tac-toe 10 of 10 and English-world agents 12 of 12, as in v2.47;
  the regenerated agents give the same results as the stored ones on v2.48. Test set v1.42: no decision changes.
- Defect found and fixed in this release: the regenerated three-wizards agent eliminated every possible world, because
  its rules read the colors through variable attributes that did not see them under `^fixed`; the generators now apply
  L7-022 criterion (4) (no `^fixed` for such a type), and the agent behaves as the stored one.
- Not done: `rosiegen check` and `rosiegen replay` (WorldSpec descriptions unchanged); the learning on/off comparison.

## Release of 26 November 2026 (`SoarLean-2026-11-26-release.zip`)

WorldSpec only (agentgen/WorldSpec and worldgen/worldspec_py.py, spec_backend.py); learned from the English-derived
family agents (Tasks/Families/<family>/english/, 25 Nov 2026).
- **Arithmetic** (JL): right sides `minus`, `times`, `quot` and `rem` beside `plus` (Lean `Rhs`, semantics, JSON,
  compiler; Python constructors `minus(a, b)`, `times(a, b)`, `quot(a, b)`, `rem(a, b)`). Soar `(- a b)`, `(* a b)`,
  `(div a b)`, `(mod a b)`; quotient and remainder truncate toward zero, as Soar and Lean `Int.tdiv`/`Int.tmod` do, and
  have no value when dividing by 0. As before, arithmetic is allowed in effects only.
- **Path B checks** (`spec_backend.well_formed`, called by `spec_backend.py` and by `worldspec_py.py json`): the checks
  of Lean `Task.wellFormed` (path A), which path B did not make: negation in compiled conditions (W-CHK-009), effects or
  reports using a variable not bound by parameters or `bind`, arithmetic in conditions, each-effects, derived relations
  changed by an operator, evaluation marks, open assumptions, and objects sharing a handle. Found on the English-derived
  agents: an effect using a precondition-only variable made a new identifier on every firing (the agent looped);
  negations in losing conditions were dropped from learned rules, which then rejected every operator.
- **Sense numbers** (Lean `WorldFile.stripSense`, Python `strip_sense`): a trailing `1` is a Rosie sense only after a
  word of two or more letters (red1, on1, destination1, diagonal-with1); `d1`, `t1`, `c11` keep it. Both paths also
  reject a world whose objects share a handle (before, `d1` silently became `d`).
- Regenerated and compared, byte for byte: the 12 WorldSpec tasks (paths A and B), 51 Rosie task folders, 4
  English-world agents, 67 family variants (familygen), the worldgen gen_*.py task programs against test set v1.41:
  all identical. The 9 English-derived family agents were rewritten to the checks (Tower of Hanoi and blocks world
  test derived relations top, can-take and clear; Hello World tests a property's value; water jug uses minus).

## Revision d of 25 November 2026 (`SoarLean-2026-11-25d-release.zip`)

`agentgen/Family/Families/Arithmetic.lean` only (JL: at most 100 arithmetic problems): arithmetic, arithmetic-v5 and
arithmetic-smem-chunk solve 100 problems instead of 10,000, arithmetic-smem 100 instead of 1,000, arithmetic-smem-learn
100 instead of 2,000 (the problem object's ^count). The original programs were changed the same way. Both versions now
solve every seed under chunk never, only and always in at most about 4,300 decisions (caps.json: 10,000).
Generated variants: Tasks/Families/families-world-lean-2026-11-25c.zip.

## Revision c of 25 November 2026 (`SoarLean-2026-11-25c-release.zip`)

Every generator now writes the matching hints (World-Conventions L11-009) and leaves out redundant object tests (L3-104):
- `worldgen/wg.py`: `drop_redundant_object_tests` and `match_hints` in `Task.text()` (worldgen and the Rosie generators,
  which share wg.py); `wg.finish` for generators that write rules without `Task` (the English-world gen.py files).
- `agentgen/WorldSpec/Compile.lean` and `worldgen/spec_backend.py`: the group-sum rules bind the group through the
  relation only (paths A and B identical); only color-ken-ken changes (three rules).
- `agentgen/Family/Task.lean`: relation conditions with several values on one attribute (`^at <rt> <rk>`) now count,
  as in wg.py; 87 rule files of the 67 variants change (families-world-lean-2026-11-25b.zip).
- Checked: wg.py's pass applied to the 25 November family variants gives exactly familygen's output (406 files).
  Regenerated: 71 Rosie rule files (20 object tests left out, in 8 logic puzzles), 4 English-world agents (an `object`
  hint only), 12 WorldSpec tasks; every changed file differs from the stored one only by these two changes.
- Not regenerated here: the worldgen gen_*.py task programs and test set copies (LeanBuild/SoarLean/worldgen is not
  connected to this session); they change by the same two edits when next generated, with the test set re-baselined.

## Revision b of 25 November 2026 (`SoarLean-2026-11-25b-release.zip`)

familygen only (agentgen/Family/Task.lean, FamilyGen.lean); WorldSpec unchanged from the morning release.
- `Prod.dropRedundantObjectTests` (World-Conventions L3-104): a rule that binds an object as an argument of a relation
  it tests on the world no longer also tests `(<w> ^objects.object <x>)`. 82 rule files of the 67 variants change.
- `Variant.matchHints` (World-Conventions L11-009): `_firstload.soar` ends with `production optimize-attribute` for
  `object` and for every attribute a rule adds to `<w>`, sized from the initialize rule (values on that one identifier,
  at least 2).
- Families, seeds 1-3, cap 3,000 (knights 40,000): seeds solved unchanged under chunk never, only and always (171, 174,
  168). Leaving the tests out alone changes no decision. With both, 47 of 67 variants are identical under each setting;
  the 20 that change are eight-puzzle (2), kenken (16) and knights (2), the same under all three settings (firing order,
  not learning). kenken-6-2 takes more decisions (1,343 / 1,485 / 975 vs 735 / 862 / 1,096; 46 s vs 27 s CPU),
  knights-6 22 s vs 10 s CPU with the same decisions, knights-8 58 s vs 76 s. The declarations without L3-104 made the
  6x6 KenKen variants 15-70 times slower (the in-tuple declaration moved the drop-tuple join onto ^objects.object).
- wg.py (worldgen, Rosie, English-world) is unchanged: held for a decision on how to choose the declarations.
- Generated variants: Tasks/Families/families-world-lean-2026-11-25.zip.

## Release of 25 November 2026 (`SoarLean-2026-11-25-release.zip`, for library v2.47)

Joins `SoarLean-2026-11-24b-release.zip` with one change: matching hints for learned rules (World-Conventions L11-009,
accepted by JL on 25 Nov 2026; To-do row 44).
- `agentgen/WorldSpec/Compile.lean` (`matchHints`) and `worldgen/spec_backend.py` (`match_hints`) open the task rules,
  after the header, with `production optimize-attribute` for `object` (the number of objects) and for every relation
  of the task (declared, maintained or added by an operator; its number of tuples in the initial world, at least 2).
  Paths A and B write the same lines. Only these lines change in the 12 WorldSpec tasks.
- Cause: in Instant Insanity, chunks of 70-80 conditions learned in look-ahead test five `^orient` tuples and 13
  `^object` links; without hints the reorderer joins those many-valued conditions before the handle tests, and one
  run passes 5.5 GB. With the hints, `chunk only` (the library default): 3/3 seeds solve (5,170 / 5,367 / 5,358
  decisions, about 225 MB); `chunk never` unchanged (18,874 / 18,692 / 19,208).
- Not yet in wg.py (worldgen, Rosie, English-world) or the family generators.

## Revision b of the release of 24 November 2026 (`SoarLean-2026-11-24b-release.zip`, for library v2.47)

Joins `SoarLean-2026-11-24-release.zip` with one change: generated search control for slot-filling tasks
(World-Conventions L21-001, accepted by JL on 24 Nov 2026).
- `agentgen/WorldSpec/SlotOrder.lean` (new): `Task.slots?` recognizes, from the description alone, a set of slots each
  filled once with commuting fills: a maintained "unfilled" relation; fill operators whose only effects are the fill
  and its removal and whose other preconditions read no slot; existential losing conditions; a universal goal over the
  slots. `Task.withSlotOrder` adds a static chain `<M>-next`, a relation `<M>-first`, a test of it in each fill
  proposal and effects that move it, so only the first unfilled slot (in the order of the initial world) is
  proposed. The file header gives the argument that no solution is lost (not yet a Lean theorem).
- `Compile.lean` (path A) applies it and writes a comment after the assumption ledger; `worldgen/spec_backend.py`
  (path B: `slots`, `with_slot_order`) does the same, so both paths still write the same rules.
- `Types.lean`: `Task.slotOrder` (default true; `false` turns the order off, to compare runs). `Json.lean` exports
  `slotOrder: false` only when it is off; `worldgen/worldspec_py.py` reads `slot_order=False` and prints
  `slotOrder := false`. The JSON of every existing task is unchanged.
- `Proofs.lean`: `kenken_slots` and `instantInsanity_slots` (recognized) and the `_noSlots` theorems for the other ten
  tasks, all by `decide`.
- `WorldSpec/Tasks/InstantInsanity.lean`: the cube order (assumption A-II2) removed from the description; the order
  now comes from the generators.

Checked 24 November 2026 (Lean 4.35.0, `cmcsoar-release-2026-11-14` beside `agentgen`, Soar 9.6.6 / kernel 9.6.50,
library v2.47):
- `lake build agentgen worldcheck rosiegen familygen`: 138 jobs, warnings only; every theorem in `Proofs.lean` proved.
  Agent, World and Family import nothing from WorldSpec, so `agentgen`, `worldcheck` and `familygen` are unchanged.
- WorldSpec, all 12 tasks: paths A and B write the same rules apart from the header (bridge-and-torch also differs by
  its one comment line, as before). Rules unchanged byte for byte for the ten tasks without slots. JSON unchanged for
  every task except Instant Insanity, whose description changed; there `rosiegen json` equals the Python JSON.
- KenKen (Lean paths A and B, regenerated): 73 / 73 / 81 decisions on seeds 1-3 (459 / 473 / 459 before); same plan
  on every seed; `rosiegen replay` accepts all three; the semantics and Soar agree on the four example states.
- Instant Insanity (regenerated, learning off): 18,874 / 18,692 / 19,208 decisions (old rules 19,608 / 19,588 /
  20,093); `rosiegen replay` and `worldspec_py.py replay` accept all three runs; the semantics and Soar agree on the
  three example states. With learning on, the old and the new rules both exceed the workspace's 8 GB on v2.47.
- Not rerun: familygen output and the Water Jug commands (their sources are unchanged); the Python generators that do
  not use WorldSpec.

## Release of 24 November 2026 (`SoarLean-2026-11-24-release.zip`, for library v2.47)

Joins `SoarLean-2026-11-23-release.zip` with the changes since:
- WorldSpec phases and loops (World-Conventions L8-026 to L8-030): `Phase` and the `Task` fields `phases`, `loopStart`,
  `termination`, `repeatCount` (`WorldSpec/Types.lean`); `Compile.lean` (path A) and `worldgen/spec_backend.py` (path B)
  write the ^next-desireds chain, ^loop-start, ^termination-desireds and ^repeat-count; `Json.lean` and
  `worldgen/worldspec_py.py` carry them. New tasks `WorldSpec/Tasks/GuardTour.lean` and `GuardPatrol.lean`
  (Tasks/webtasks/classic-ai). The Lean semantics (check, explore, replay) test only `goal`.
- Declared output form (L10-018): `WorldSpec.OutputForm`, `Task.output`; `worldgen/wg.py` `Task.output` / `WG_OUTPUT`;
  `world_backend.py` reads an `output` field.
- `worldgen/wg.py`: phases and loops (`Task.phases`, `loop_start`, `termination`, `repeat_count`) and `Task.flags_comment`.
  Byte-identical with `Tasks/From-English/rosie-teaching/tools/wg.py` and with Soar-library-dev `tools/worldgen-v23.zip`.
- KenKen family and Cheryl's birthday / muddy children: monotonic operators (L15-027), as committed on 23 November.

Checked 24 November 2026 (Lean 4.35.0, `cmcsoar-release-2026-11-14` beside `agentgen`):
- `lake build agentgen worldcheck rosiegen familygen`: 136 jobs, warnings only; every `wellFormed` theorem proved.
- `familygen` writes the 67 family variants identically to `Tasks/Families/families-world-lean-2026-11-23.zip`.
- Water Jug: `agentgen water-jug-desc`, `world_backend.py`: 33 rules; `check_derived.py` passes; `worldcheck --task`: 0 violations.
- Classic AI (9 tasks): `rosiegen json` equals the Python JSON; paths A and B write the same rules apart from the header
  (bridge-and-torch also differs by one comment line, as before); path B reproduces every stored rules file.
  `rosiegen replay` accepts every stored run.
- Rosie Lean paths (Tower of Hanoi, fox-goose-bean, KenKen): `rosiegen compile` and `spec_backend.py` reproduce the stored
  agents; JSON unchanged.
- Every Python generator reproduces its stored outputs: 51 Rosie gen.py (with their search-control variants), the
  worldgen gen_*.py tasks (flat and static), the five English world agents.

## Release of 23 November 2026 (`SoarLean-2026-11-23-release.zip`, for library v2.46)

Joins `SoarLean-2026-11-21b-release.zip` (which already holds `SoarLean-family-2026-11-21.zip`: its `tools/` files are in
`agentgen/tools/`, its lakefile lines in `agentgen/lakefile.lean`) with the changes since:
- `agentgen/Family/Families/TowersOfHanoi.lean`: 3 disks (original and world versions; JL, 22 Nov 2026).
- `agentgen/Family/Families/Knights.lean`: an enumeration task; the run stops after 100 closed tours or 30,000 moves
  (knight moves and backups), or when the search is exhausted (JL, 22 Nov 2026).
- WorldSpec learning setting (World-Conventions L5-021; library v2.46 learns from look-ahead by default with chunk only):
  `Task.learning` (default true) and `Task.learningReason` in `WorldSpec/Types.lean`; `Compile.lean` (path A) and
  `worldgen/spec_backend.py` (path B) append `chunk never` with the reason when it is false; `Json.lean` exports it.
  `worldgen/worldspec_py.py` sets it from a line 'Learning: do not learn from look-ahead. <reason>' in the task's
  `english-input.txt`, and writes it into the Lean description. `WorldSpec/Tasks/CherylsBirthday.lean` and
  `MuddyChildren.lean` now carry `learning := false` (their English statements say so: with learning on they do not finish).

Checked 23 November 2026 (Lean 4.35.0, `cmcsoar-release-2026-11-14` beside `agentgen`):
- `lake build agentgen worldcheck rosiegen familygen`: 132 jobs, warnings only; every `wellFormed` theorem proved.
- `familygen` writes the 67 family variants identically to `Tasks/Families/*/world-lean` (families-world-lean-2026-11-22).
- Water Jug: `agentgen water-jug-desc`, `world_backend.py`: 33 rules; `check_derived.py` passes; `worldcheck --task`: 0 violations.
- Classic AI (7 tasks): `rosiegen json` equals the Python JSON; paths A and B write the same rules apart from the header
  (bridge-and-torch also differs by one comment line, as before); the stored rules are reproduced, with the four-line
  learning block added for cheryls-birthday and muddy-children. `rosiegen check` agrees on every example state;
  `rosiegen replay` accepts every stored run.
- Rosie Lean paths (Tower of Hanoi, fox-goose-bean, KenKen): `rosiegen compile` and `spec_backend.py` reproduce the stored
  agents; JSON unchanged.


## Revision b of the release, 21 November 2026 (`SoarLean-2026-11-21b-release.zip`)

The release of 21 November was built from the 18 November line (`soarlean-agentgen-2026-11-18b.zip`), which
branched before the WorldSpec work for the classic-AI web tasks (`soarlean-agentgen-2026-11-16-classicai.zip`,
`-extensions.zip`, `-knowledge.zip`). Those additions were missing from it, so `spec_backend.py` could not regenerate
bridge-and-torch, Cheryl's birthday or muddy children. Revision b merges them (three-way merge, base the package each
line branched from):

- WorldSpec: `plus` right sides, `update` and `each` effects, `stepCost`, `repeatControl`, `derived` relations
  (Types, Sem, Json, Check, Compile, Proofs); `Var.badName` refuses reserved variable names.
- `WorldSpec/Tasks/`: MonkeyBananas, VacuumWorld, TowerOfLondon, InstantInsanity, BridgeAndTorch, CherylsBirthday,
  MuddyChildren; their `wellFormed` theorems are proved by `decide`; `rosiegen` knows all ten tasks.
- `worldgen/spec_backend.py`: the same extensions, with the 18 November convention pass (`convpass.apply`) kept
  last; `worldgen/worldspec_py.py` added (the Python port, also in `Tasks/webtasks/tools`).
- `WorldSpec/Compile.lean` (path A): the `each` apply rules and the derived-relation rules now test
  `^problem-space.name` (World-Conventions L3-005), as path B does through `convpass.py`. Without this, paths A and B
  differed on Cheryl's birthday and muddy children.
- `World/Check.lean`, `World/Compile.lean` keep their 16 November (revision b) versions.
- `worldgen/spec_backend.py` now refuses description variables whose names the back ends reserve or generate
  (`s`, `w`, `objs`, `ds`, `op`, `pre`, `pa`, `task`, `any-unachieved`, `dr`, any name with `-`, `r<digits>`,
  `e<digits>`), the same check as `Var.badName` in `WorldSpec/Check.lean`, so path B no longer writes broken
  rules silently (the Tower of London `<s>` finding of 16 November).
- `rosiegen replay` drops the `null`s that `run_agent.py --json` writes for a missing argument, so runs of
  one-argument actions replay without editing (the fix proposed on 16 November).

Checked 21 November 2026 (Lean 4.35.0): `lake build rosiegen familygen` succeeds; for the seven classic-AI tasks
`rosiegen json` equals the Python JSON and paths A and B write identical rules (apart from the header);
`rosiegen check` agrees with Soar on all 22 example states; `rosiegen replay` accepts every run as written by
`run_agent.py`; `spec_backend.py` writes the same rules as before for all ten WorldSpec tasks and refuses a description
with a variable named `s`.
Full build checked 21 November 2026 with `cmcsoar-release-2026-11-14` beside `agentgen` (Linux, Lean 4.35.0):
`lake build agentgen worldcheck rosiegen familygen` completes (132 jobs, warnings only). The Water Jug commands under
Use give 33 rules, `check_derived.py` passes and `worldcheck --task` reports 0 violations, as on 16 November;
`familygen` writes the 67 family variants identically to the build used for the release check. Unchanged outputs:
`rosiegen compile` on Tower of Hanoi, fox-goose-bean and KenKen (every world file), and `spec_backend.py` on their
JSON, give the same rules as the release.

## Release of 21 November 2026 (`SoarLean-2026-11-21-release.zip`)

One package for every Lean and Python generator of the English-to-Soar pipeline, for library v2.45 and the conventions of
21 November 2026 (World-Conventions-v6.xlsx, World-Conventions-Spec-v8.md; Soar-Conventions.xlsx, Soar-Conventions-Spec.md).
It joins `soarlean-agentgen-2026-11-18b.zip` (Agent, World, WorldSpec, worldgen) and `SoarLean-family-2026-11-21.zip`
(Family, familygen), which had separate lakefiles: the agentgen lakefile now declares all four libraries and all four
executables (`agentgen`, `worldcheck`, `rosiegen`, `familygen`).

- `agentgen/Family/` (new here): the 14 task families as typed Lean descriptions; `lake build familygen`, then
  `familygen OUT` writes `OUT/<family>/world-lean/<variant>/` (67 variants). README: `agentgen/Family/README.md`.
  Since 19 November: blocks-world state evaluation tests where every block is (`allOnConds`, World-Conventions L3-103).
- `agentgen/tools/`: `vsproject.py`, `convpass.py` as before; `soar2lean.py`, `v6tolean.py`, `compare.py` (family migration tools).
- Unchanged since 18 November: Agent, World, WorldSpec, worldgen (`wg.py`, `convpass.py`, `world_backend.py`,
  `spec_backend.py`, `check_derived.py`).

Checked 21 November 2026 (Lean 4.35.0, library v2.45, Soar 9.6.6 / PyPI bindings):
- `familygen` reproduces the 67 world-lean family agents in `Tasks/Families/*/world-lean` byte for byte.
- `rosiegen compile` (path A) and `spec_backend.py` (path B) reproduce the Lean-path agents of Tower of Hanoi,
  fox-goose-bean and KenKen in `Tasks/From-English/rosie-teaching` (apart from the header line).
- The shared Rosie generators (`tools/wg.py` = `worldgen/wg.py`, `convpass.py`) and the four English world agents'
  `gen.py` reproduce every checked agent file unchanged.
- `agentgen` and `worldcheck` were not built for the release itself; revision b builds them (see above).
- Known: convention IDs cited in the Lean sources and in checker messages are partly pre-renumbering IDs;
  `Conventions/id-renumbering-map-2026-11-18.csv` maps them. The ID history has two renumberings, so an automatic
  rewrite is ambiguous for a few IDs and was not done.

## Earlier history

One Lean package that holds the Lean tools of the English-to-Soar pipeline, plus the Python
back end that writes world-convention rules. It replaces `agentgen-bundle.zip` and
`agentgen-world.zip`, which did not build separately.

## Contents

- `agentgen/` (Lean package)
  - `Agent/`, `Agent.lean`: the task-design language (DSL), compiler, English renderer and
    semantics; the Water Jug family (`Families/WaterJug.lean`) and its round-trip proofs.
  - `AgentGen.lean`: the `agentgen` executable.
  - `World/`, `World.lean`: world-convention task descriptions, the convention check
    (`Conventional`, proved for Blocks World in `World/Tasks/BlocksWorld.lean`), rule predicates,
    and an older compiler from descriptions to rules (`World/Compile.lean`; superseded by `WorldSpec/Compile.lean`,
    not built; see Revision b of 16 November below).
  - `WorldCheck.lean`: the `worldcheck` executable.
  - `tools/vsproject.py`: writes Visual Soar projects.
- `worldgen/` (Python): `world_backend.py` (Lean description to world-convention rules),
  `check_derived.py` (derived attributes are declared not to be copied), `wg.py` (shared generator).
  Declared output form (24 Nov 2026, World-Conventions L10-018): `wg.Task.output` (or the environment variable
  `WG_OUTPUT`, JSON with WorldSpec's OutputForm fields: command, nameAttribute, arguments, done, success, error,
  applied; `"command": null` = the command is the action handle) rewrites the environment-effect rules to read that
  command and adds `<task>*elaborate*environment-output-map`; `world_backend.py` takes it from an `output` field of
  the description. Without it every generator writes exactly what it wrote before (all worldgen gen_*.py tasks and
  world_backend water-jug variants compared byte for byte). Checked: water-jug (gen_waterjug.py) and
  water-jug-look-ahead (world_backend.py) with `do ^action ^object ^target` and with the action-handle form give the
  same actions at the same decisions as the default, seeds 1-3. The Rosie generators share `wg.py`.
  Phases and loops (24 Nov 2026, World-Conventions L8-026 to L8-030, library v2.47): `wg.Task.phases` (ordered
  list of named goal conditions), `loop_start`, `termination` and `repeat_count` write a ^next-desireds chain,
  ^loop-start, ^termination-desireds and ^repeat-count. WorldSpec has the same fields (`phases`, `loopStart`,
  `termination`, `repeatCount` in `agentgen/WorldSpec/Types.lean`; `Compile.lean` and `spec_backend.py` write the same
  rules, checked by the new tasks guard-tour and guard-patrol in Tasks/webtasks/classic-ai). Tasks without these
  fields are written exactly as before. The Lean semantics (check, explore, replay) test only the goal field.
  `wg.Task.flags_comment` (24 Nov 2026): a comment written above the task's flags rule (gen_blocks.py records how its
  search setting was measured); without it the convention pass writes the group comment, as before. With it the
  test set's blocks-world rules are reproduced byte for byte (they had carried the comment, added by hand).

## Revision b

`agentgen/tools/vsproject.py` takes `--settings FILE` (Soar commands, one per line) and a per-variant `settings` list in the JSON; the commands are appended to `_firstload.soar` before any rule or library loads (for example `srand 42`, `soar wait-snc on`, `multi-attributes turn 20`). Output is unchanged without them. This is the near-term part of issue 10; the Lean `Settings` field is not done.

## Build

1. Install Lean through elan (the `lean-toolchain` file selects Lean 4.35.0). In a Claude cloud workspace,
   where elan's toolchain download is blocked, run `bash install-lean-sandbox.sh` (in this folder) instead.
2. Unzip the Lean release, `CMC/cmcsoar-release-2026-11-14.zip`, so that its `cmcsoar` folder sits
   beside `agentgen` (or change the `require cmcsoar` path in `agentgen/lakefile.lean`).
3. `cd agentgen && lake build agentgen worldcheck`. The first build also builds soar-lean, which
   takes a long time.

## Use

    agentgen/.lake/build/bin/agentgen water-jug-desc wj.json
    OUT=wj-rules.soar python3 worldgen/world_backend.py wj.json water-jug-look-ahead flat
    python3 worldgen/check_derived.py wj-rules.soar
    agentgen/.lake/build/bin/worldcheck --task wj-rules.soar

- `agentgen water-jug-desc OUT.json` writes the descriptions of the nine Water Jug variants.
- `world_backend.py DESC.json VARIANT [flat|static]` writes world-convention rules for one
  variant (`OUT=` names the file; `DUP=0` leaves out repeated-state avoidance).
- `worldcheck --task F.soar` reports convention violations in task rules; `--lib F.soar` checks
  library rules; `--wm F` checks a working-memory dump.

## Checked on 15 November 2026

Built against release-2026-11-14 (it uses only `Soar.Parse` and `Soar.Syntax`). The four commands
above ran; the generated Water Jug rules (33 rules) pass `check_derived.py` and `worldcheck`
(0 violations) and load in Soar 9.6.6 with library v2.26 without error (see the updates below).

## Updated 15 November 2026 (afternoon)

`worldgen/wg.py` is the worldgen v18 version (`Soar-library-dev/tools/worldgen-v18.zip`): object-handle
tests in generated rules carry `$` (World-Conventions-Spec-v6, L11-005). `world_backend.py` and
`check_derived.py` are unchanged. Checked: the Water Jug description generates 33 rules, 3 of them with
`$` handle tests; they pass `check_derived.py` and load without error after Soar library v2.30
(`Soar/soar-library`) in Soar 9.6.6.

## Updated 16 November 2026

This package combines `soarlean-agentgen-2026-11-15.zip` and `soarlean-agentgen-2026-11-15b.zip`, which
had diverged: revision b added the `vsproject.py` settings (above) but carried the older `wg.py`, without
the v18 literal handles. Here `vsproject.py` is revision b's and `wg.py` is the v18 one (the same file as in
`Soar-library-dev/tools/worldgen-v19.zip`). Library: v2.34 (`Soar/soar-library`). Library defaults are
`^iterative-step operator`, `^cost-metric none`, `^optimize false`; a task that does better with other
search settings sets them in `^flag-override`, chosen with `probe_settings.py`
(`Soar-library-dev/docs/Search-Settings-Intake-Checklist-v1.md`). agentgen does not yet choose these settings.

## Limits

- Under the world conventions, generation works for the Water Jug family only. The 14 step 6
  families (`Tasks/STEP6`) are not here and generate agents under the older conventions.
- `world_backend.py` supports integer attributes, one object type, atomic operators, a goal on one
  object, and look-ahead with complete avoid patterns.
- `worldcheck` encodes the conventions as of 10 and 11 November. It does not know later decisions
  (`^flag-override`, relation objects for one-argument relations, rule names, `$` on object-handle
  tests).
- The `World` compiler (`World/Compile.lean`) is superseded and not built; use `WorldSpec/Compile.lean` or
  `worldgen/world_backend.py`.
- `worldcheck --lib` on library v2.41 reports 56 violations, mostly L9-001 (library operators have no
  `^task-operator`); library rules need exemptions that the 10 to 11 November checks do not have.

## Provenance

`agentgen/Agent*`, `AgentGen.lean`, `tools/` and `worldgen/` are from `agentgen-bundle.zip`
(15 November); `World*` and `WorldCheck.lean` are from `agentgen-world.zip` (files of 10 and 11
November). The lakefile is new: it declares both libraries and both executables and points at the
Lean release instead of a bundled copy of soar-lean.

## Updated 16 November 2026 (afternoon): WorldSpec and rosiegen

`soarlean-agentgen-2026-11-16-worldspec.zip` adds `agentgen/WorldSpec/` (a typed description language for tasks
stated as in the Rosie teaching dialogs: legal-action conditions, goal and losing conditions, maintained relations,
sums), the `rosiegen` executable (`agentgen/RosieGen.lean`; lakefile: `lean_lib WorldSpec`, `lean_exe rosiegen`)
and `worldgen/spec_backend.py`. Nothing else changed. Build: `lake build rosiegen`. Three Rosie tasks (Tower of
Hanoi, fox-goose-bean, KenKen) are described; Lean writes their rules (path A) or exports the description for
`spec_backend.py` (path B). Both give the same rules, and the agents behave exactly as the direct ones
(`Tasks/From-English/rosie-teaching/LEAN-PATHS.md`). Details: `agentgen/WorldSpec/README.md`.

## Revision b, 16 November 2026 (evening): `soarlean-agentgen-2026-11-16b.zip`

Brought up to date with Soar library v2.41 (`Soar/soar-library`) after a cross-consistency check of the
repository. Supersedes `soarlean-agentgen-2026-11-16.zip` and `soarlean-agentgen-2026-11-16-worldspec.zip`
(both moved to `OLD/`).

- Library changes since v2.34 that bear on generated tasks: with `^iterative-step cost` the cost metric
  defaults to unit (v2.37); the depth limit is the `max-evaluation-depth` flag, default 12 (v2.37); a failed
  operator gets a reject preference instead of worst (v2.39); `^optimize true` guarantees the cheapest plan
  (positive step costs, admissible estimates) under operator depth as well as tie-impasse depth (v2.40); v2.41 changed
  comments only. Library defaults are still `^iterative-step operator`, `^cost-metric none`, `^optimize false`.
- `World/Check.lean`: the reserved operator names (L6-005) now match the library: `remove-object` and
  `force-conflict` (removed from the library) and `copy-task-state`, `apply-task-operator`,
  `evaluate-task-state` (never in it) dropped; selection-world's failure-evaluation operators
  (`initialize-failure-evaluation`, `count-object`, `count-relation`, `count-desired-object`,
  `count-desired-relation`, `count-name-finish`) added.
- `World/Compile.lean`: marked superseded (header comment only). It is not imported by `World.lean`, and what
  it emits predates P-006 and P-007 (`^agent-world true`, `default-*-copy`, direct `^flags`, `simple.soar`).
- `install-lean-sandbox.sh` (beside this README in the repository) installs Lean 4.35.0 in a Claude cloud
  workspace from GitHub releases.

Checked 16 November 2026 with Lean 4.35.0 and `cmcsoar-release-2026-11-14`: `lake build agentgen worldcheck`
and `lake build rosiegen` succeed; the Water Jug commands under Use give the same 33 rules as before, which pass
`check_derived.py` and `worldcheck --task` (0 violations); `worldcheck --lib` on library v2.41 gives the same
report as before the change; a probe confirms `remove-object` is no longer flagged and `count-object` is.
Not checked here: loading the generated rules with library v2.41 in Soar (the workspace has only Soar 9.6.5,
which lacks `$`).

## Updated 18 November 2026: conventions of the 18 Nov workbook review

Package: `soarlean-agentgen-2026-11-18.zip` (superseded by revision b, below). The generators follow the conventions decided on 18 Nov 2026 (World-Conventions-v6 / Soar-Conventions, level-based IDs):
- `worldgen/convpass.py` (also in worldgen v21): a final pass over generated rules. L3-005: every rule tests, in its first condition, the name of its state or of its problem space (world and desired elaborations, internal applications and environment-effect rules now test `^problem-space.name`); exceptions are initialization, the problem-space elaborations and rules that only pass superstate structure into substates. L3-012: a rule group without an English comment gets one. `wg.py` (worldgen v21) and `spec_backend.py` (path B) call it.
- `agentgen/World/Compile.lean` and `agentgen/WorldSpec/Compile.lean` (rosiegen path A) write the same `^problem-space.name` tests; `World/Compile.lean` puts a comment line before every rule.
- `agentgen/Agent/Compile.lean` (tie-heuristic agents): ^last-operator is now a structure with the operator's name and parameters, written by one application rule per operator that also removes the previous record (L3-021, L4-005); initialization creates `(^last-operator.name none)`; the heuristics test `^last-operator.name`.
- `agentgen/tools/vsproject.py` passes every written file through `tools/convpass.py`, which adds a comment per rule group (agentgen rules already test the state name).
Checked: `lake build agentgen worldcheck rosiegen` succeeds; the nine Water Jug agentgen variants run with the same decision counts as before (srand 1); rosiegen path A for tower-of-hanoi differs only in the five `^problem-space.name` tests (it reaches the 20,000-decision cap without a move on library v2.42 before and after the change).
- Convention IDs cited in the Lean sources and in checker messages are still the IDs from before the 18 Nov renumbering; `Conventions/id-renumbering-map-2026-11-18.csv` maps them.

## Revision b, 18 November 2026 (evening): `soarlean-agentgen-2026-11-18b.zip`

`agentgen/WorldSpec/Compile.lean` (rosiegen path A) now writes the three rule-group comments that `convpass.py` adds on path B (the initialization proposal, the problem-space elaborations and the flags elaboration), worded as `convpass.describe` words them. Paths A and B again write identical rules apart from the first header line; checked on Tower of Hanoi, fox-goose-bean and KenKen (initial worlds, and the fail and final KenKen worlds). Nothing else changed from the 18 November package.
