# Knight's tour, counting closed tours (families, from English)

*Generated 30 November 2026 by Claude, supervised by John E. Laird.*

A world-convention Soar agent written from `../../human-description.md` (instance knights-6: 6 x 6 board, start b3, stop after 100 closed tours or 30,000 moves) through a WorldSpec description, without reading the Soar rules of the family's agents. It uses the WorldSpec extension of 30 November 2026 for search without look-ahead: `indifferent` (task operators indifferent, ties broken at random) and `priority` (finish, then record a tour, then back up, then move). The depth-first search runs on the board itself: the path is the knight's at relation and prev relations, and untried relations hold the moves not yet tried from each square on the path.

Files: `english-input.txt`, `knights-spec.py` (with the assumption ledger), `mkworld.py`, `init-knights.world`, `knights-worldspec.json` and `.lean`, `knights-rules.soar` (path B; path A gives the same rules), `knights.soar`. Rebuild: `WG=<SoarLean/worldgen> bash ../../english-tools/build.sh .`

## Results (library v2.50 candidate, seeds 1-3, every setting)

Every run stops after 30,000 moves (90,008 decisions, about 55 s) with 0 tours: the English gives no move order, so the moves from a square are tried at random, and a random-order search on 6 x 6 from b3 finds no tour in 2,000,000 moves (an independent Python search, seeds 1-2). The family's agents order moves by fewest onward moves (Warnsdorff) and find 100 closed tours. Check of the search itself on a 4 x 3 board from a corner: the search is exhausted with 2 tours, 0 closed, 132 moves, as an independent Python search gives.

Making the agent find tours needs a move order the English does not give: Soar - To-do row 50 (strategy conventions).
