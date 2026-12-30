# Task families: originals and world versions (15 November 2026)

68 task agents in 14 families (the blind round trip set of step 6). For each: `<family>/original/<variant>` (the original Soar program) and `<family>/world/<variant>` (the same task rewritten to the world conventions, ported to the shared library v2.32). Unpack this zip in `Tasks/`; the world versions load `Soar/soar-library` through `../../../../../Soar/soar-library`, so it must be v2.32.

`Families-Results.xlsx`: per variant, seeds solved, task rules, decisions, production firings, chunks, WM changes, original and world (sheet Comparison); per-seed rows (sheet Per seed). `run.py` and `list.txt` are the harness (python3 run.py DIR FILE.soar --seeds 1-3 --episodes 1 --cap 3000; needs the Soar 9.6.6 Python bindings on PYTHONPATH).

## Method
World versions: the Direct-World rewrites of the blind round trip (original Soar rewritten to the conventions; no English intermediary), loaded from the shared library instead of the early-November library copy, with object handles tested with `$` (1623 tests) and `^flags` changed to `^flag-override`. One stale `excise` of a removed library rule was deleted (blocks-world-epmem). Seeds 1-3, one episode, cap 3000 decisions (80000 count-in-substate). Means are over seeds that solved.

## Results (Soar 9.6.6, library v2.32)
- 49 variants solved on all seeds by both; 10 solved by neither (the originals also fail: arithmetic x5 and fifteen-puzzle, knights-6/8, mac, mac-rl, which are incomplete or need an environment); 3 where the world version solves more (blocks-world-look-ahead 3/3 vs 2/3, water-jug-look-ahead 3/3 vs 2/3, mac-look-ahead 3/3 vs 0/3); 6 where it solves fewer (kenken-4-5, 6-1, 6-2, 6-3, eight-puzzle-expected-value, water-jug-look-ahead-rl).
- On the 49: task rules +10% median (world 1.10 x original; more rules, since objects, relations and desireds are explicit); decisions about equal (median 1.02 x; blocks-world-epmem, eight-puzzle and water-jug-tie-chunk take 2.6-2.7x more, blocks-world-rl 0.3x); production firings 2.7x median (the library rules); chunks 370 vs 234 in total.

## Findings
1. **Library defect, fixed in v2.32.** `selection-world*apply*world*applied-count` (and `*first`) also fired in operator no-change substates that share the real world. The top state and the substate each rewrote the one `^counted-operator` on the world, without end (max-elaborations on every decision, with chunking off too). Six world variants looped on v2.30. v2.32 keeps the count local to the state: the top state keeps it on the world, each substate keeps its own on the substate (from zero, never shared, even in the same problem space). Test set v1.27: 296 pass, results unchanged. (An intermediate v2.31, counting in the top state only, undercounted operators applied in substates and was replaced.) The substate count is not part of any stamp yet.
   Cost: the nine hierarchical variants take more decisions on v2.32 than on v2.31 and the originals (blocks-world-hierarchical 63 vs 43/42, hrl-3level 115-141 vs 79, hanoi-mea 59 vs 48, water-jug-hierarchy +30%); cause not identified.
2. **Kenken (open).** The world versions of kenken-4-5 and 6-1..6-3 reach "task has failed" on some seeds (constraint propagation commits before elimination finishes; the failure is the same with chunking off and with v2.30), where the originals solve all seeds. Not yet diagnosed.
3. Original programs that fail are unchanged by the port; the 10 variants above were not repaired.

## Search settings (16 Nov 2026, library v2.34)
Every world variant was run under four search settings (operator or tie-impasse depth, each with and without `cost-metric unit` plus `optimize true`), seeds 1 to 3, cap 3000, and the setting that solves every seed with the best plan and the fewest decisions was kept (probe_settings.py; Soar-library-dev/docs/Search-Settings-Intake-Checklist-v1.md). Five variants now set `^iterative-step tie-impasse` in their `^flag-override` (a comment on the line gives the numbers): kenken-4-5 (3/3 seeds solved, against 2/3), kenken-6-1 (3/3 against 1/3), kenken-6-2 (3/3 against 1/3), kenken-6-3 (3/3 against 2/3), blocks-world-look-ahead (189 decisions against 409, same 3 moves). All other variants are best or equal on the library defaults. water-jug-look-ahead keeps operator depth: under tie-impasse its look-ahead runs past the depth bound (Soar-library-dev/findings/FINDING-tie-impasse-unbounded-continuation.md).


## 25 November 2026: redundant object tests removed, matching hints added (families-world-lean-2026-11-25.zip)

familygen (SoarLean-2026-11-25b-release.zip) makes two changes to every variant; nothing else in the rules changes.
- **World-Conventions L3-104.** A rule that binds an object as an argument of a relation it tests on the world no longer
  also tests `(<w> ^objects.object <x>)` (82 rule files). The library copies relations into look-ahead worlds through
  the copy map, so the arguments are always objects of that world. Example, kenken drop-tuple:
  `(<w> ^objects.object <t> <x> ^in-tuple <it>)` becomes `(<w> ^in-tuple <it>)`.
- **World-Conventions L11-009.** `_firstload.soar` ends with `production optimize-attribute` lines: `object` (the
  objects of the initialize rule) and every attribute a rule adds to `<w>` (its values on `<w>` in the initialize rule,
  at least 2), e.g. kenken-6-1: object 392, in-tuple 411, has-cand 216.

Runs, library v2.47, seeds 1-3, one episode, cap 3,000 (knights 40,000), 300 s, against the 23 November variants:

| Setting | Seeds solved (before -> now) | CPU, all variants | Variants with identical decisions |
|---|---|---|---|
| chunk never | 171 -> 171 | 157 -> 162 s | 47 / 67 |
| chunk only | 174 -> 174 | 146 -> 161 s | 47 / 67 |
| chunk always | 168 -> 168 | 369 -> 411 s | 47 / 67 |

The 20 that change are the same under all three settings (eight-puzzle and eight-puzzle-expected-value, the 16 kenken
variants, knights-6 and knights-8), so the hints change firing order, not what is learned. L3-104 alone changes no
decision. kenken-6-2 takes more decisions (1,343 / 1,485 / 975 vs 735 / 862 / 1,096; 46 s vs 27 s CPU); knights-6 the
same decisions in 22 s instead of 10 s; knights-8 58 s instead of 76 s. The hints without L3-104 made the 6x6 KenKen
variants 15-70 times slower (kenken-6-4 did not finish in 300 s): the in-tuple declaration made the reorderer join
`^objects.object <t> <x>` before `^in-tuple` in drop-tuple.

KenKen: 12 of the 16 variants are solved by the monotonic operators alone (2 decisions outside the top state);
kenken-4-5, 6-1, 6-2 and 6-3 get stuck, choose a cell with two candidates and resolve the guess tie by look-ahead.

## 25 November 2026 (evening): families-world-lean-2026-11-25b.zip and the standard-Soar comparison

familygen (SoarLean-2026-11-25c-release.zip) now also counts relation conditions with several values on one attribute
(`^at <rt> <rk>`) when leaving out redundant object tests (L3-104): 87 rule files differ from the unconverted rules
(82 in the 25 November zip; the 5 more are eight-puzzle move-tile rules). wg.py's version of the pass gives the same
files.

`Tasks/Families standard Soar vs World (25 Nov 2026).xlsx` compares the original programs with these World variants:
library v2.47, seeds 1-3, chunk never (1 run), chunk only and chunk always (2 runs), caps from caps.json. A pair is a
variant under one setting and run; it is compared when both versions solve all 3 seeds and neither takes more than
1.5 times the decisions of the other (238 pairs from 58 variants; 102 excluded). Over the compared pairs, World /
standard (ratio of means): decisions 0.99, production firings 3.4, WM changes 2.2, chunks 2.0, kernel CPU time 10.5
(medians per pair: decisions +1%, firings +139%, WM changes +114%). 238 of 238 pairs differ by more than 20% on at
least one measure, mostly firings (226) and WM changes (235). World runs of arithmetic (never, only),
arithmetic-v5 and arithmetic-smem-chunk (never, only) were not made: the standard programs do not solve them.

## 25 November 2026 (late evening): arithmetic cut back to 100 problems (families-world-lean-2026-11-25c.zip)

JL: at most 100 problems per arithmetic variant. arithmetic, arithmetic-v5 and arithmetic-smem-chunk (10,000 before),
arithmetic-smem (1,000) and arithmetic-smem-learn (2,000) now solve 100 problems, in the original programs
(`original/<variant>/<variant>/initialize-arithmetic.soar`, `^count 100`) and in the World variants (Arithmetic.lean,
SoarLean-2026-11-25d-release.zip). Library v2.47, seeds 1-3, every learning setting: all five solve every seed in both
versions (before, the originals of arithmetic, arithmetic-v5 and arithmetic-smem-chunk failed with chunk never and only
at 150,000 decisions); decisions 2,665-4,276 with chunk never or only, 1,101-3,399 with chunk always; World CPU
1.3-2.5 s per run for arithmetic and arithmetic-v5, at most 0.5 s for the others. caps.json: 10,000 for the five.
The comparison workbook of 25 November used the old counts; these variants enter it when it is next rebuilt.


## 25 November 2026: agents from the English descriptions (`<family>/english/<task>/`)

A third version of nine families, written from each family's `human-description.md` through a WorldSpec description (path B, SoarLean release 2026-11-25d), without reading the Soar rules of the original or world versions. The original initialize rules were read only for initial states the English leaves open (hanoi target peg C; eight-puzzle start and target). One agent per family. Each folder has `english-input.txt`, `<task>-spec.py` (with the assumption ledger), the `.world` file, `-worldspec.json` and `.lean`, the generated rules, the loader and a README with results. Tools: `english-tools/` (run2.py, the family runner with the world-convention end test, merged from run3.py on 7 Dec 2026; batch_settings3.py; build.sh).

Results (library v2.47, seeds 1-3, chunk never / only / always): hello-world, counting (0 to 100), pyramid (base 5, height 10, sum 0), towers-of-hanoi (7 moves with learning, 8-9 without), blocks-world (3 moves), eight-puzzle (5 moves), water-jug (4 steps) and wizards (C states white at the third turn) solve every seed in every setting. missionaries-cannibals did not finish in 80 minutes (iterative deepening to depth 11).

Not built: arithmetic (random problems, many in a row), kenken (products and quotients), left-right (reinforcement learning), knights (enumerating and counting all tours), tictactoe (an opponent). WorldSpec could not state these directly; now To-do row 45 (arithmetic and kenken can use the new arithmetic).

Findings, all addressed in SoarLean-2026-11-26-release.zip (JL): (1) WorldSpec had no subtraction (water-jug kept negated copies of its amounts); it now has minus, times, quot and rem, and water-jug uses minus. (2) A first missionaries-cannibals with six person objects stated losing banks with negated conditions; its learned rules dropped the negations and rejected every crossing at the start. (3) The world-file reader dropped a trailing `1` from values (taken as a Rosie sense number), so `d1` silently became `d`; now only after a word of two or more letters, and objects sharing a handle are rejected. (4) An effect using a variable bound only in an operator's preconditions made a new identifier on every firing (the agent looped). Path A (Lean `Task.wellFormed`) already rejected (2) and (4); path B now makes the same checks, so Tower of Hanoi and blocks world were rewritten to test derived relations (top, can-take, clear) and Hello World a property's value; results as before (Tower of Hanoi now 20,700-35,400 decisions with learning, 43,000-55,000 without, 7-8 moves).

## 27 November 2026: families-world-lean-2026-11-27.zip (library v2.48)

familygen of SoarLean-2026-11-27-release.zip. 167 of the 473 files change, by World-Conventions L7-028 (static objects
get `^static true`; relations no rule changes are declared with `^share-relation`) and L9-011 (operators with no
preconditions are proposed with `^pre-conditions-satisfied true`); no family meets the `^fixed` criteria (L7-022).
The English-derived agents (`<family>/english/`) were regenerated the same way (static marks and L9-011 only).
Runs, library v2.48, seeds 1-3, caps from caps.json, 300 s per variant and setting (`Tasks/Results on library v2.48
(27 Nov 2026).xlsx`): own settings and chunk only (2 episodes) 378 successful episodes each; chunk never, only and always
identical in results and decisions to the same variants on v2.48 before its row 12 fix. English-derived agents: eight
of nine solve every seed in every setting; missionaries-cannibals does not finish in 300 s. Superseded:
families-world-lean-2026-11-25c.zip.

## 29 November 2026: families-world-lean-2026-11-29-candidate.zip (library v2.49 candidate)

The matching hints in every `_firstload.soar` now size each type set by its own number of objects instead of by all the
objects (World-Conventions L11-009, JL 29 Nov 2026; kenken-6-1: cell 36, cand 216, tuple 139, puzzle 2 instead of 392
for each). Only the hint lines differ from the 28 November candidate. The English agents (`<family>/english/<task>/`)
were updated the same way. Sweep r15, seeds 1-3, with the families' caps: no losses; knights-8 now solves;
blocks-world-rl 4,460 to 2,424 decisions, water-jug-rl 925 to 576, water-jug-look-ahead-rl 30 of 30. English
agents: towers-of-hanoi (chunk never) 125,624 to 28,930 decisions, eight-puzzle 13,817 to 6,438, blocks-world 1,356
to 1,052, water-jug 2,695 to 1,816.


## 30 November 2026: one desired per tile in the eight puzzles; ^desired hint (families-world-lean-2026-11-29-candidate.zip, updated)

World-Conventions L8-032 (JL, 29-30 Nov 2026). eight-puzzle and eight-puzzle-expected-value now give the goal as one
desired per tile, (tK ^at-home true), K = 1..8, in place of (board ^solved true); fifteen-puzzle keeps one desired
(15 tiles, more than the library's 10). familygen declares ^desired above every other hint when a variant starts with more
than one desired (as wg.py does): 23 files in 21 variants change. The knights-8 edit of 28 Nov (20 tours) is kept: only the
23 changed files were replaced in the zip; Family/Families/Knights.lean still says 100 and would undo it if the zip were
regenerated whole. Results (18 changed variants run; mac, mac-rl and blocks-world-hrl-3level are skipped in routine runs;
seeds 1-3, chunk never 1 episode, chunk only 2 episodes, cap 3,000, mac-look-ahead 80,000): decisions identical in every run.

## 30 November 2026: the remaining families from English (Soar - To-do row 35)

Five more English agents under `<family>/english/<task>/`, written from `human-description.md` through WorldSpec (READMEs in each folder):
arithmetic (one addition and one subtraction problem; solves every seed in every setting), left-right (WorldSpec rl; learns to go
right), tictactoe (WorldSpec opponent; run with `english-tools/wsgame.py`), knights (WorldSpec indifferent and priority: depth-first
search with backup on the board; runs to the 30,000-move stop with 0 tours, since the English gives no move order) and kenken (a test
case that does not solve: To-do row 50, strategy conventions). `english-tools/list-english.txt` adds arithmetic, left-right and knights;
`caps-english.json` gives knights 120,000 decisions and left-right 10 episodes. With these, all 14 families have an English agent;
missionaries-cannibals (English) solves with chunk never (about 110 s) and not within 30 min with learning.

## 4 December 2026: blocks-world-operator-subgoaling-relevant, clearing move (families-world-lean-2026-12-04.zip, library v2.50)

On library v2.50 this variant failed with chunk always in 4 of 10 seeds (seeds 3-12; second episode at the 3,000 cap).
The preconditions of move-block B to C are "B clear" and "C clear"; the clearing move put A on C, which clears B and
covers C. Until v2.50 the achieved marks of operator desireds were o-supported, so "C clear" stayed achieved and B was
put on C with A still on it (A and B both on C): the r17 success rested on an illegal state. On v2.50 the marks are
i-supported, so the substate goes on moving A until both are clear, and with chunk always the undoing moves are learned
as top-state apply chunks that fire alternately (A to B, A to C) without end. A goal interaction of the Sussman kind,
between the two preconditions of one operator.

Fix (JL, 4 Dec 2026): blocks-world*propose*move-block*clearing does not move a block onto an object that a desired of
the state needs clear (Family/Families/BlocksWorld.lean, SoarLean candidate of 4 Dec 2026; familygen regenerates the
other twelve blocks-world variants unchanged). Only move-block.soar of this variant differs from
families-world-lean-2026-11-30.zip. Results on v2.50, seeds 1-12: chunk never 8 decisions, chunk only 8 and 8, chunk
always 8 and 6 (2 chunks), every seed; the r17 figures.


## 5 December 2026: families-world-lean-2026-12-05.zip (problem spaces of operator-implementation substates)

Library v2.50 no longer creates the problem space of an operator-implementation substate
(agent-world*elaborate*operator-implementation-substate*super-operator-problem-space removed; World-Conventions L7-008,
L9-022): the task does. familygen (SoarLean candidate of 4 Dec 2026, `substateSpaces` in Family/Task.lean) writes a
rule `<task>*elaborate*problem-space*<operator>` for each operator whose space the variant's rules test, under the
conditions of the removed library rule. 17 variants get 41 rules, in their elaborations.soar: the 8 arithmetic
variants, blocks-world-hierarchical, -hierarchical-lookahead, -hrl, -hrl-3level, count-add-smem, count-in-substate,
pyramid-hierarchical, water-jug-hierarchy and -chunk; every other file equals families-world-lean-2026-12-04.zip.
Families batch (204 jobs, chunk never, only and always, seeds 1-3) on the library without the rule: every run
succeeds, with the results, decisions and chunks of the 4 Dec baseline (blocks-world-operator-subgoaling-relevant
differs only by its own fix of 4 Dec); 31 seed runs fire 1 to 10 rules fewer. The variants of
families-world-lean-2026-12-04.zip and earlier need the library rule: they do not halt on the new library where a
substate's operators test its space.

With library goal checking turned on (WS_LIBRARY_ACHIEVEMENT=1; off by default), blocks-world-hierarchical-lookahead
now declares its goals on the move-block space and runs as with the option off. The remaining differences with the
option on: water-jug-hierarchy and -chunk (episode 2 only; tie order, not behavior: over seeds 1-100 not significantly
different, Mann-Whitney p = 0.36), mac-look-ahead and mac-look-ahead-numeric (also tie order: the same five tied
moves are proposed in a different order; over 50 seeds, chunk only, every run succeeds with the same plan lengths,
p = 0.50 and 0.91 for episode 1; mac-look-ahead without chunking, 12 seeds, p = 0.34).

Later on 5 December (JL, 14:24): familygen's library goal checking is on by default, and
families-world-lean-2026-12-05.zip is regenerated with it (WS_LIBRARY_ACHIEVEMENT=0 gives the variants without it).
Each variant has two rules fewer (four where it had both state kinds); its problem-space rules declare the property and
relation names its desireds use. These are the variants of the families batch run with the option on (204 jobs, every
run succeeds; the differences from the option off are the tie-order cases above).

## 7 December 2026: task-operator proposals make only `+` (families-world-lean-2026-12-07.zip)

worldcheck, run over the world-lean programs for the first time, found 23 task-operator proposals that also make the
indifferent preference (`+ =`; W-TOP-021, L9-004). familygen (SoarLean candidate of 7 Dec 2026 (b), `splitTaskPref` in
Family/Task.lean) now writes such a proposal with `+` only, followed by `<task>*prefer*<operator>`, which gives
`(<s> ^operator <o> =)` for the operator of that name in the proposal's problem space. 15 files in 12 variants change:
the 8 arithmetic variants (write-result; arithmetic-v5 also write-borrow), blocks-world-hierarchical (10 operators),
count-add-smem and count-in-substate (done), pyramid-hierarchical (expand-next-term, final-sum); every other file equals
families-world-lean-2026-12-05.zip. Families batch on the 12 variants (36 jobs, chunk never, only and always, seeds
1-3), old and new rules run the same day on library v2.50 with run2.py: results, plans, decisions and chunks identical.
The one remaining finding, W-TOP-013 in towers-of-hanoi-mea, was a false positive of the per-rule check (^argument2 is
added by an elaboration); worldcheck now counts such arguments, and every variant, checked with all its files in one
call, has no violations (see SoarLean/README.md).

## Fifteen puzzle: a start that can reach the goal (28 December 2026)

The fifteen puzzle's old start (2 1 7 8 / 6 15 3 4 / 5 9 10 11 / 12 13 14 blank) is an odd permutation with the blank in its place, so
no moves lead from it to the goal; every version failed. The new start (blank 1 2 3 / 5 7 8 4 / 9 6 10 12 / 13 14 11 15) is 10 moves
from the goal, each of which moves a tile home, which suits the agents' one-move evaluation as the eight puzzle's start does.
Changed in original, world, world-lean (zip of 7 December), soar-conv (zip) and gen/eight.py (families-v6-tools.zip); caps.json no longer
skips it. All four solve it on seeds 1-3 with chunk never, only and always, in 23 to 118 decisions (Soar-Rust). Not changed: older
archives, and `EightPuzzle.lean` in the SoarLean release zip, from which world-lean is generated.

## 30 December 2026: goals that name fixed objects (families-world-lean-2026-12-30.zip)

Regenerated with the SoarLean candidate of 30 December 2026, for library v2.79 (not for an older library). Differences from
families-world-lean-2026-12-07.zip: the blocks-world and Towers of Hanoi variants declare `^desired-named-relation on` in place of
`^desired-relation on` (World-Conventions L8-034); eight-puzzle and its expected-value variant have the rules for goal marks of
29 December (L8-032); mac-rl leaves the rewards to the library (L11-006). `EightPuzzle.lean` now has the fifteen puzzle's
new start, so the generator and the stored agent agree.
