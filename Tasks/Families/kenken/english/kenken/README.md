# KenKen (families, from English): test case, does not yet solve

*Generated 30 November 2026 by Claude, supervised by John E. Laird.*

A world-convention Soar agent written from `../../human-description.md` through a WorldSpec description. Only the cages of kenken-4-1 were read from the original initialize rules (as allowed for initial states); their operations and targets were inferred from the allowed value tuples there (A-KK5). The puzzle has one solution (3 4 2 1 / 2 3 1 4 / 4 1 3 2 / 1 2 4 3).

## Status

The agent is correct (its losing conditions and goal accept exactly the solution) but makes no move: the empty 4 x 4 grid needs 16 writes, so the look-ahead must reach depth 16 before the first move, and iterative deepening re-explores every shallower depth. With max-evaluation-depth 16, no move after 200,000 decisions (7 min, chunk never, seed 1), although the search tree pruned by the losing conditions has only 116 nodes. The family's own agents solve the puzzles with a candidate set per cell reduced by elimination operators, and a guess under look-ahead only when stuck: problem-solving knowledge the English does not state. Soar - To-do row 50 (strategy conventions, JL 30 Nov 2026) keeps this agent as its test case; it is not in `english-tools/list-english.txt`.

## Files

- `english-input.txt`, `kenken-spec.py` (with the assumption ledger), `mkworld.py`, `init-kenken.world`
- `kenken-worldspec.json`, `kenken-worldspec.lean`, `kenken-rules.soar` (path B), `kenken.soar` (loader)

Rebuild: `WG=<SoarLean/worldgen> bash ../../english-tools/build.sh .` in this folder.

## Representation (assumption ledger, in short)

- A-KK1: cells (row, column, value, 0 while empty, and an empty relation), numbers 1-4, cages (kind add, mul, sub or div; size; target), in-cage relations.
- A-KK2: each cage keeps running values the write action updates (filled, sum, product, and for two-cell cages (a+b)^2 - 4ab and ab(1+q)^2 - q(a+b)^2), since arithmetic cannot be compiled in a condition.
- A-KK3, A-KK4: losing conditions: a repeat in a row or column; a full cage off its target; an add cage over its target.
- A-KK6: cells are written in reading order (not from the English); without it, no move in 20,000 decisions.
- A-KK7: max-evaluation-depth 16 (not from the English); with the default 12, no move in 100,000 decisions.
