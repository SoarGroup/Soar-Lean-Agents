# Tic-tac-toe (families, from English)

*Generated 30 November 2026 by Claude, supervised by John E. Laird.*

A world-convention Soar agent written from `../../human-description.md` through a WorldSpec description, without reading the Soar rules of the family's agents. It uses the WorldSpec opponent extension of 30 November 2026: an operator with `player='opponent'` (mark-o) is never proposed; the environment plays it and reports each move on the input-link (`^turn`, `^opponent-moves`, `^opponent-move` with `^name`, `^argument1`, `^number`), and the agent applies it to its world. The agent proposes its own move (mark-x) only on its turn, after the opponent's last move is applied; look-ahead covers its own moves only (as the Rosie tic-tac-toe, JL 16 Nov 2026).

Files: `english-input.txt`, `tictactoe-spec.py` (with the assumption ledger), `mkworld.py`, `init-tictactoe.world`, `tictactoe-worldspec.json` and `.lean`, `tictactoe-rules.soar` (path B; path A gives the same rules), `tictactoe.soar`. Rebuild: `WG=<SoarLean/worldgen> bash ../../english-tools/build.sh .`

Run: `python3 ../../english-tools/wsgame.py . tictactoe.soar tictactoe-spec.py init-tictactoe.world --games 10 --chunk only` (the environment plays O at random from the WorldSpec semantics).

## Assumption ledger (short)

- A-TT1: nine squares (row, column, mark empty / x / o) and eight lines with in-line relations.
- A-TT2: the agent plays X and moves first; the environment plays O.
- A-TT3: the goal is three X in a line; three O in a line is a losing state.
- A-TT4: a draw ends the game in the environment (no move left).
- A-TT5: no generated slot order.

## Results (library v2.50 candidate, seeds 1-3, 10 games each, random opponent)

| chunk | seed 1 | seed 2 | seed 3 | decisions per game |
|---|---|---|---|---|
| never | 9 wins, 1 draw | 8 wins, 2 losses | 10 wins | 108-175 |
| only | 8 wins, 2 draws | 9 wins, 1 draw | 8 wins, 1 loss, 1 draw | 64-175 (13-33 rules learned) |
| always | as only | as only | as only | as only |

No illegal move. The agent does not block the opponent's lines (its look-ahead covers its own moves), so a random opponent sometimes wins.
