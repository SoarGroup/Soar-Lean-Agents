# Rosie teaching data: games and puzzles

Teaching dialogs in which an instructor taught Rosie (the Soar interactive task learning agent) 54 games and puzzles in restricted English, together with the world states the instructor set up during each dialog. This is the data published with the IJCAI 2019 work on interactive task learning of games and puzzles (Kirk & Laird, 2019); the original page, with links adjusted to this layout, is `index.html` (video example: https://youtu.be/RZUWEG-yHsI).

These differ from the other projects in `From-English` in two ways: the English is a dialog in Rosie's restricted language rather than a free description, and it is grounded in world states (`.world` files) that the instructor loads during the dialog. Twenty-seven of them have Soar agents generated from the instructor statements (16 November 2026, library v2.39): the pilot (`river-crossing-puzzles/fox-goose-bean`, `block-puzzles/tower-of-hanoi`, `board-games/tic-tac-toe`), all nine block puzzles (`block-puzzles/`; the 4- and 5-block Tower of Hanoi run but do not solve, because of the look-ahead depth limit), the four other river crossings (`river-crossing-puzzles/`; all solve their two-couple or smaller worlds with the shortest plan; the three-couple and three-pair worlds do not within 300,000 decisions) and all twelve logic puzzles (`logic-puzzles/`; 34 of 36 runs correct with library v2.39, against 14 of 36 with v2.37). Three of them (Tower of Hanoi, fox-goose-bean, KenKen) were also generated through Lean, two ways; `LEAN-PATHS.md` compares them. On 18 November 2026 agents were generated for 22 more: all side-swapping puzzles (`side-swapping-puzzles/`), all grid puzzles (`grid-puzzles/`), all chess problems (`chess-problems/`) and all solitaires (`solitaires/`); on library v2.42, 15 of them solve on every seed, 3 on some seeds, and the two knight swaps, sokoban and n-knights on none within 60,000 decisions (`PILOT.md`). 49 of the 54 dialogs now have agents; the five board games other than tic-tac-toe do not. `PILOT.md` reports the results; `tools/` holds the shared generator and checks, and `tools/rosie-language.md` how each kind of statement is read.

## Regenerated 18 November 2026

The 27 generated agents (and the Lean path A and B agents of Tower of Hanoi, fox-goose-bean and KenKen) were regenerated with the 18 Nov generators: `tools/wg.py` and `tools/convpass.py` are worldgen v22's, so every rule tests its state's or problem space's name (L3-005) and every rule group has an English comment (L3-012). See `../README.md` for the check runs.

## Files in each task folder

| File | Contents |
|---|---|
| `english-input.txt` | The instructor's statements, numbered and verbatim, with each `Load` linked to its world file; the world vocabulary (object categories, attributes, relations) extracted from the loaded world files; any world files in the folder that the dialog does not load. |
| `script.txt` | The instructor's statements as published (identical to the TEACHER lines of `dialog.txt` in all 54 tasks). |
| `dialog.txt` | The whole dialog, instructor and Rosie. |
| `dialog.html` | The dialog page, with links to the world files and pictures of the world states. |
| `init-*.world`, `fail-*.world`, `final-*.world`, `second-*.world` | World states: an initial state, examples of failure conditions, the goal state, and intermediate states. |
| `*.png` | Pictures of the world states (not available for every task). |

## World file format

Blocks separated by blank lines. An object block starts `objid N` and lists attributes one per line (`category block`, `color red1`, `shape boat1`, `row 2`, `volume 3.0`). A `predicate R` block lists pairs `a b` meaning R(a, b) (relations used: on1, below1, near1, diagonal-with1, above1, under1, left-of1, right-of1, alongside1). A `predicate-set S` block lists groups of objects, one group per line (used for `linear`: the rows, columns and diagonals of a board).

## Tasks

Statements: number of instructor statements in the script. Worlds: number of world files loaded in the dialog.

| Category | Task | Folder | Statements | Worlds |
|---|---|---|---|---|
| Grid puzzles | Sokoban | `grid-puzzles/sokoban` | 16 | 2 |
| Grid puzzles | Traveling Salesman | `grid-puzzles/traveling-salesman` | 15 | 2 |
| Grid puzzles | Simple Maze | `grid-puzzles/simple-maze` | 13 | 2 |
| Grid puzzles | Pushing Maze | `grid-puzzles/pushing-maze` | 16 | 2 |
| Grid puzzles | Eight Puzzle | `grid-puzzles/eight-puzzle` | 13 | 2 |
| Grid puzzles | Eight Puzzle v2 | `grid-puzzles/eight-puzzle2` | 13 | 2 |
| Grid puzzles | Five Puzzle | `grid-puzzles/five-puzzle` | 13 | 2 |
| Grid puzzles | Fifteen Puzzle | `grid-puzzles/fifteen-puzzle` | 13 | 2 |
| Side-swapping puzzles | Frogs and Toads | `side-swapping-puzzles/frogs-and-toads` | 17 | 3 |
| Side-swapping puzzles | 8 Men on a Raft | `side-swapping-puzzles/8-men-on-a-raft` | 17 | 3 |
| Side-swapping puzzles | Knight Swapping | `side-swapping-puzzles/knight-swapping` | 13 | 2 |
| Side-swapping puzzles | Knight Corner Swapping | `side-swapping-puzzles/4-corner-knights` | 13 | 2 |
| Chess problems | Knight's Tour | `chess-problems/knights-tour` | 15 | 2 |
| Chess problems | N Queens | `chess-problems/n-queens` | 26 | 3 |
| Chess problems | N Rooks | `chess-problems/n-rooks` | 22 | 3 |
| Chess problems | N Kings | `chess-problems/n-kings` | 18 | 3 |
| Chess problems | N Knights | `chess-problems/n-knights` | 19 | 3 |
| River-crossing puzzles | Missionaries and Cannibals | `river-crossing-puzzles/missionaries-and-cannibals` | 19 | 3 |
| River-crossing puzzles | Fox, Goose, Bean | `river-crossing-puzzles/fox-goose-bean` | 20 | 4 |
| River-crossing puzzles | Family Crossing | `river-crossing-puzzles/family-crossing` | 15 | 2 |
| River-crossing puzzles | Jealous Husbands | `river-crossing-puzzles/jealous-husbands` | 20 | 3 |
| River-crossing puzzles | Jealous Wives | `river-crossing-puzzles/jealous-wives` | 20 | 3 |
| Board games | Small Othello | `board-games/mini-othello` | 17 | 3 |
| Board games | Breakthrough | `board-games/breakthrough` | 17 | 4 |
| Board games | Tic-Tac-Toe | `board-games/tic-tac-toe` | 19 | 3 |
| Board games | Three Men's Morris | `board-games/three-mens-morris` | 21 | 3 |
| Board games | Picaria | `board-games/picaria` | 20 | 3 |
| Board games | Nine Holes | `board-games/nine-holes` | 20 | 3 |
| Marking and logic puzzles | KenKen | `logic-puzzles/kenken` | 26 | 4 |
| Marking and logic puzzles | KenKen v2 | `logic-puzzles/kenken2` | 26 | 4 |
| Marking and logic puzzles | Survo | `logic-puzzles/survo` | 26 | 3 |
| Marking and logic puzzles | Small Sudoku | `logic-puzzles/sudoku` | 24 | 3 |
| Marking and logic puzzles | Jigsawdoku | `logic-puzzles/jigsawdoku` | 24 | 3 |
| Marking and logic puzzles | Killer Sudoku | `logic-puzzles/killer-sudoku` | 29 | 4 |
| Marking and logic puzzles | Shuffle | `logic-puzzles/shuffle` | 25 | 3 |
| Marking and logic puzzles | 4 Map Coloring | `logic-puzzles/four-map-coloring` | 17 | 3 |
| Marking and logic puzzles | Kakuro | `logic-puzzles/kakuro` | 28 | 3 |
| Marking and logic puzzles | Logi-5 | `logic-puzzles/logi-five` | 24 | 3 |
| Marking and logic puzzles | Sujiko | `logic-puzzles/sujiko` | 20 | 3 |
| Marking and logic puzzles | Suko | `logic-puzzles/suko` | 26 | 3 |
| Block puzzles | Tower of Hanoi | `block-puzzles/tower-of-hanoi` | 11 | 2 |
| Block puzzles | Tower of Hanoi (4 blocks) | `block-puzzles/tower-of-hanoi-4` | 11 | 2 |
| Block puzzles | Tower of Hanoi (5 blocks) | `block-puzzles/tower-of-hanoi-5` | 11 | 2 |
| Block puzzles | Stacking Frogs | `block-puzzles/stacking-frogs` | 14 | 2 |
| Block puzzles | King Stacking Frogs | `block-puzzles/king-stacking-frogs` | 11 | 2 |
| Block puzzles | Lazy Stacking Frogs | `block-puzzles/lazy-stacking-frogs` | 14 | 2 |
| Block puzzles | Blocks World | `block-puzzles/blocks-world` | 10 | 2 |
| Block puzzles | Blocks World v2 | `block-puzzles/blocks-world2` | 10 | 2 |
| Block puzzles | Sorting | `block-puzzles/sorting` | 9 | 2 |
| Solitaires | Peg Solitaire | `solitaires/peg-solitaire` | 14 | 2 |
| Solitaires | Peg Solitaire v2 | `solitaires/peg-solitaire2` | 14 | 2 |
| Solitaires | Mahjong | `solitaires/mahjong` | 11 | 2 |
| Solitaires | Tri Peaks Card Solitaire | `solitaires/tri-peaks-solitaire` | 18 | 3 |
| Solitaires | Golf Card Solitaire | `solitaires/golf-solitaire` | 18 | 3 |

Three Men's Morris and Missionaries and Cannibals also appear in `From-English` as free-English projects (`three-mens-morris`, `mc-world`); the Rosie versions are separate inputs for the same tasks.

## What was left out of the uploaded archive

- **Empty task folders**, with no dialog or world files: `board-games/simple-risk`, `grid-puzzles/five-puzzle2`, `logic-puzzles/age-of-3-children`, `river-crossing-puzzles/manager-actor`, `solitaires/pyramid-solitaire`. They are not on the index page either.
- **Copies of another task's world files** found in six folders and not used by their dialogs. The `.world` files are byte-identical to the ones in the task they belong to, except the three frog files in fifteen-puzzle, which are earlier versions of the frogs-and-toads states without row and column attributes:
  - `grid-puzzles/sokoban`: fail-color-ken.png, fail-color-ken.world, fail-color-ken2.png, fail-color-ken2.world, final-color-ken.png, final-color-ken.world, init-color-ken.png, init-color-ken.world
  - `grid-puzzles/fifteen-puzzle`: final-frog.world, init-frog.world, second-frog.world
  - `river-crossing-puzzles/missionaries-and-cannibals`: fail-color-ken.png, fail-color-ken.world, fail-color-ken2.png, fail-color-ken2.world, final-color-ken.png, final-color-ken.world, init-color-ken.png, init-color-ken.world
  - `board-games/mini-othello`: fail-mini-sudoku.png, fail-mini-sudoku.world, final-mini-sudoku.png, final-mini-sudoku.world, init-mini-sudoku2.png, init-mini-sudoku2.world
  - `logic-puzzles/killer-sudoku`: fail-mini-sudoku.png, fail-mini-sudoku.world
  - `solitaires/peg-solitaire`: fail-tictactoerc.png, fail-tictactoerc.world, final-tictactoe2rc.png, final-tictactoe2rc.world, init-tictactoerc.png, init-tictactoerc.world
- **Editor backups** (`dialog.html~`), an older copy of the whole set (`data/teaching-data.zip`, which has earlier `dialog.html` files), and the draft files at the top of `data/` (frog and tic-tac-toe drafts, figures, `test.html`, `testCopy.html`).

## Learning setting (library v2.46, 23 November 2026)

From library v2.46 the library learns by default (`chunk only`, with learning forced in selection and look-ahead states). For each task the setting was chosen from runs with learning on and off (results: `../../Results on library v2.46 (23 Nov 2026).xlsx`, sheet "Learning on vs off").

A task that should not learn says so in its English statement, on a line before any search-control section:

    Learning: do not learn from look-ahead. <reason>

`tools/learning.py` reads that line, and `tools/rosie_gen.py` appends a comment and `chunk never` to the end of the generated rules file, so it overrides the library default (World-Conventions L5-021). Tasks with no such line keep learning on.

Learning is off for 16 tasks: knights-tour, n-kings, n-knights, n-queens, n-rooks, kakuro, survo, sujiko, suko, traveling-salesman, mahjong, jealous-husbands, jealous-wives, missionaries-and-cannibals and tic-tac-toe. For these, learned rules either slowed the agent or carried over-general results from look-ahead into later decisions. The regenerated rules files of these tasks differ from the previous ones only in the four added lines.

Batch tests run every task with learning on and off, overriding this setting, with these exceptions (JL, 28 Nov 2026):

- **Not run with learning; expected to fail with it:** knights-tour and traveling-salesman. The success rules knights-tour learns from look-ahead test the whole board (about 70 conditions, five interchangeable blue blocks and their relations), and adding one to the Rete exhausts memory within seconds (library v2.46 to v2.49 candidate). Traveling-salesman shows the same symptom: about 14,500 decisions in 19 s with two rules learned, then one decision that does not finish while memory grows. Without learning both solve. The knights family (`Tasks/Families/knights`, real-state search with a backup operator, no look-ahead) learns nothing and is unaffected.
- **Not run with learning in routine batches until their learning is understood (Soar - To-do):** jealous-wives and jealous-husbands. With learning they learn too many rules (about 190 by decision 1,000, 1.5 GB by decision 2,000). In a 30-minute run on library v2.49 (30 Nov 2026), jealous-husbands seed 1 ran out of memory (5 GB cap) and seeds 2-3 reached the 20,000-decision cap in 22-29 min; jealous-wives was stopped during seed 1.
- **Back in routine batches with learning (JL, 30 Nov 2026):** survo and kakuro. They learn many rules (570-710 in the first 200 decisions) but solve: in 30-minute runs on library v2.49, kakuro solved seeds 1-3 in 874-961 decisions (10-24 min) and survo in 638-713 decisions (5-10 min). Under the 300 s limit of routine runs they still time out.
- **Decision cap 60,000 instead of 20,000:** tower-of-hanoi through the WorldSpec path (`tower-of-hanoi-lean-b-rules.soar`, no search control) without learning. It needs 34,062 and 47,186 decisions on seeds 1 and 2 (library v2.49 candidate, 28 Nov 2026); with learning seeds 1 and 3 solve within 20,000. The search-control variants (`-sc1` and others) keep 20,000.

## Lines added after the teaching script (library v2.47, 24 November 2026)

Besides the Learning line, a task's English file may carry `Goal`, `Phases` and `Repeat` lines (goals in order and loops, `tools/sequence.py`, World-Conventions L8-026 to L8-030) and an `Output` line (the environment's command form, `tools/output_form.py`, L10-018). A statement "The solution has N steps." sets the look-ahead depth limit to max(12, N) (`tools/solution_length.py`, L16-045), and interchangeable objects are kept as counts (`tools/aggregate.py`, L7-027; river crossings). The forms are listed in `tools/rosie-language.md` section 8 and in the user's guide `../../ENGLISH-TASK-GUIDE.md`. Examples: `block-puzzles/sorting-phases` (phases and a loop) and `block-puzzles/sorting-output` (output form). Tasks without these lines are generated as before.

## 27 November 2026: regenerated for library v2.48

Every `gen.py` rerun with `tools/wg.py`, `tools/convpass.py` and the new `tools/static_pass.py` (SoarLean-2026-11-27,
worldgen v25), search-control variants included; the Lean-path files (`*-lean-a-rules.soar`, `*-lean-b-rules.soar`)
regenerated by `rosiegen compile` and `spec_backend.py`. 74 of the 76 rule files change, only by static marks and shared
relations (World-Conventions L7-028), `^fixed` (L7-017 to L7-024; 13 tasks: kakuro, both KenKens, logi-five,
mini-sudoku, suko, survo, shuffle, killer-sudoku, jigsawdoku, golf-solitaire, tri-peaks, king-stacking-frogs) and
operators without preconditions (L9-011). Library v2.48, seeds 1-3, cap 20,000, 300 s: 124 of 150 runs succeed (v2.47:
121); gained 8-men-on-a-raft 3/3; lost none; every run that finished gives the same result with the regenerated rules
as with the previous ones (`Tasks/Results on library v2.48 (27 Nov 2026).xlsx`).

## 29 November 2026: per-object goal desireds and type-sized hints (library v2.49 candidate)

All 57 rules files were regenerated with two generator changes; the loaders are unchanged.

- **One desired per object (World-Conventions L8-032).** When a goal asks that every object of a kind satisfy a condition and there are at most 10 such objects (L8-004), and the task does not keep the objects as counts, the goal is written as one desired per object instead of one `goal-met` desired on the task object. An elaboration sets a derived attribute on each object that satisfies the condition: `sorted` (sorting, sorting-output, sorting-phases), `gathered` (sorting-phases), `placed` (n-kings, n-knights, n-queens, n-rooks), `matched` (4-corner-knights, 8-men-on-a-raft, frogs-and-toads), `on-red` (king-stacking-frogs) and `crossed` (jealous-husbands, jealous-wives). 13 tasks change. Tools: `rosie_gen.py` (`per_object_goal`, `MAX_DESIREDS`), `rosie_tasks.py`, `rosie_chess.py`, `rosie_swap.py`, `rosie_river.py` and `sequence.py` (phases and termination use the per-object desireds).
- **Matching hints sized by each type's own count.** `production optimize-attribute <type> N` now gives each type set its own number of objects (at least 2) instead of the total object count (JL, 29 Nov 2026). When there are several desireds, `desired` gets a hint above all the others, which keeps learned rules with several desireds from building k^k partial matches in the Rete (the 8-men-on-a-raft memory blowup). Tool: `wg.py`.

Results on seeds 1-3, cap 20,000 (sweep r15 against r11): 232 to 239 successes, no losses; n-knights now solves with and without learning. An ablation with the per-object desireds off and the same hints showed no task worse with L8-032: n-kings, n-rooks, n-queens and n-knights need 30 to 100 times fewer decisions, frogs-and-toads and 8-men-on-a-raft gain modestly, sorting, sorting-output and king-stacking-frogs are unchanged, and 4-corner-knights, jealous-husbands, jealous-wives and sorting-phases fail with and without it. See `Tasks/L8-032 per-object desireds analysis (29 Nov 2026).xlsx`.

4-corner-knights: the English says "The solution has four steps", but from `init-kswap2.world` (blocks in the corners) the shortest solution is 16 moves (Guarini's problem), above the default look-ahead depth of 12. In the original Rosie problem the puzzle starts in the state where four steps is the shortest solution (JL): that is `third-kswap2.world` (red blocks on locations 2 and 6, blue on 4 and 8; breadth-first search: 4 moves, one knight's move per block). `gen.py` now generates the agent from `third-kswap2.world` (row and column added to it as in the other two world files), and `english-input.txt` says so in an added section. Seeds 1-3 with and without learning: all solve in 4 actions (577-6,342 decisions), checked with `tools/check_moves.py`.

## 30 November 2026: one desired per object in every generator; one goal-part rule per object (library v2.49 candidate)

World-Conventions L8-032 (JL, 29 Nov 2026: apply to all generators). Added to the generators that still gave a goal over
every object of a kind as one ^goal-met desired: eight-puzzle and iso-eight-puzzle and five-puzzle (rosie_grid.py,
^matched on each block), the logic puzzles whose goal is every location filled (rosie_logic.py, ^filled; four-map-coloring,
sujiko and suko have 10 or fewer locations, the others keep one desired), golf-solitaire and tri-peaks (rosie_solitaire.py,
^trashed), mahjong (^on-garbage) and fox-goose-beans (gen.py, ^crossed, the boat included). knights-tour, fifteen-puzzle,
the larger logic puzzles and traveling-salesman (its goal adds a red-block condition) keep one desired.

rosie_gen.per_object_goal now writes the elaboration once per object, with the object's handle as a constant
(per_object_rules). With one rule over a variable object, a rule learned from a success left each desired's handle a
variable, and several desireds could then match one object (English towers-of-hanoi learned "small to c succeeds" with only
the large disk on c). In the Rosie tasks this changed no decision: 23 tasks, seeds 1-3, chunk only, identical decisions with
the one-rule and the per-object form.

Results of the newly converted tasks (seeds 1-3, cap 20,000, decisions, one ^goal-met desired -> one desired per object):
eight-puzzle chunk never 366/275/375 -> 217/150/302, chunk only 333/247/299 -> 117/112/260 (iso-eight-puzzle the same);
five-puzzle 85-250 -> 41-178; four-map-coloring about 270 -> 98-152 (chunk never), about 140 -> 43-70 (chunk only);
golf and tri-peaks 4-7 times fewer; mahjong about 1,300 -> 105 (never), 1,130 -> 42 (only); fox-goose-beans chunk only
1,826-2,803 -> 1,608-2,721, chunk never 5,355-6,239 -> 5,483-7,394; sujiko and suko chunk only 1.4-3k -> 82-744. Without
learning sujiko and suko first reached 300 s: the library's desired counts grew with the product of the achieved and
unachieved chains (9 desireds); with the two-step counts of the v2.49 candidate (30 Nov) sujiko solves in 367-8,161 and suko
in 425-3,547 (one desired: 10-15k).
