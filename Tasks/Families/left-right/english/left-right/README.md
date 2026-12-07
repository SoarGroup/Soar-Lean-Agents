# Left or right (families, from English)

*Generated 30 November 2026 by Claude, supervised by John E. Laird.*

A world-convention Soar agent written from `../../human-description.md` through a WorldSpec description, without reading the Soar rules of the family's agents. It uses the WorldSpec reinforcement-learning extension of 30 November 2026: `rewards` (a value on the reward link while a condition holds) and `rl` (RL on, task operators indifferent, one RL rule per operator and argument choice).

Files: `english-input.txt`, `left-right-spec.py` (with the assumption ledger), `mkworld.py`, `init-left-right.world`, `left-right-worldspec.json` and `.lean`, `left-right-rules.soar` (path B; path A gives the same rules, `rosiegen compile left-right`), `left-right.soar`. Rebuild: `WG=<SoarLean/worldgen> bash ../../english-tools/build.sh .`

## Assumption ledger (short)

- A-LR1: an agent (location 0, moved 0) and two direction objects (offset -1, 1); one move sets the location to the offset; the goal is having moved.
- A-LR2: reward +1 at location 1, -1 at location -1.
- A-LR3: reinforcement learning: the moves are indifferent (no look-ahead), chosen epsilon-greedily by the learned values over repeated episodes.

## Results (library v2.50 candidate, seeds 1-3, 10 episodes in every setting)

Direction chosen per episode (l, r); every episode succeeds:

| chunk | seed 1 | seed 2 | seed 3 |
|---|---|---|---|
| never, only, always | l r r l r r r r l r | l r r r r r r r r r | r r r r r r r r r r |

After the first episodes the agent goes right except when epsilon-greedy explores (about 1 in 10).

## Defects found on the way (30 Nov 2026)

1. RL rules written as `:template` never got a value in this Soar build: each episode added a new template instance and none was updated (the RL template defect behind mac-rl, Soar - To-do). The generators write one RL rule per operator and argument choice instead.
2. The library never credited the last move's reward: Soar updates the RL value of the last operator when the next operator is selected only if that operator has RL rules, and goal-completed had none, so the update waited for the halt, which dropped the reward. Library v2.50 candidate: `agent-world*rl*goal-completed` gives goal-completed a numeric preference of 0 (no choice changes; test set: firings and elaboration cycles only). With library v2.49 every value stays 0. `english-tools/run3.py` now runs agents with RL rules on to their halt.

The family's own left-right agent (world-lean, RL template) still learns nothing with v2.50: its template instances hit defect 1.
