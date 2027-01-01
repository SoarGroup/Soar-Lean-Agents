# Soar Library Guide

1 January 2027, for library v2.87. A short guide: when to use each library, what it does, its flags, and its weaknesses.

**NEW** marks what was added since v2.50 (December 2026).

## Which one to use

1. **Any task with goals and operators:** `soar-base` and `agent-world`.
2. **Operators tie, and the task gives their effects:** `selection-world` plans by look-ahead.
3. **The agent must find objects in an environment:** `object-world`.
4. **The kitchen agent in AI2-THOR:** `thor-soar`.
5. **The agent should learn the effects of its own actions:** not in this library. Soar-Rust has a separate learning library for that; do not load both.

## Loading

It runs on Soar 9.6.6 and on Soar-Rust. Soar up to 9.6.5 rejects some of its conditions (`$`).

Load with `source soar-library.soar`, from its own folder and before your task. The order is fixed: `soar-base`, `agent-world`,
`selection-world`, `object-world`, then the task. Every flag has a default. To change one:

```
sp {my-task*elaborate*flags
   (state <s> ^superstate nil)
-->
   (<s> ^flag-override <f>)
   (<f> ^cost-metric unit ^optimize true)}
```

## 1. soar-base

1. **Use it** always; the others need it.
2. **It does** the default rules: names for substates, `^top-state`, waiting, and operators to query, retrieve and store in semantic memory.
3. **Settings** (commands, not flags): `chunk only`, `chunk add-osk on`, epsilon-greedy selection, `max-goal-depth 50`, `max-elaborations 100`, `max-nil-output-cycles 100`, `srand 1`.
4. **Weaknesses:**
   1. It changes settings of the whole agent when it loads. Put your own settings after it.
   2. `srand 1` makes every run the same until you set another seed.

## 2. agent-world

1. **Use it** for any task that states its goal as `^desireds` and its situation as `^world`.
2. **It does** the bookkeeping of goals (achieved, unachieved, phases, loops), applies operators internally or sends them to the environment, keeps costs and future events, and ends the task in success or failure.
3. **NEW:** output errors reject the failed operator, or fail the task; stuck states are detected; goals to maintain (`^standing true`); a run can end on the environment's signal; output commands with up to 7 arguments; goals that name a relation.
4. **Flags:**

| Flag | Default | Use |
|---|---|---|
| `run-mode` | `single-task` | `ongoing`: go on to the next task. **NEW** `environment-end`: stop on the environment's signal |
| `output-error` **NEW** | `reject` | `fail`: fail the task. `interrupt`: stop, for debugging |
| `failed-operator-retries` **NEW** | 2 | Tries of a failed operator after the world has changed |
| `stuck-wait-limit` **NEW** | 10 | Waits before a state counts as stuck |
| `output-wait-limit` **NEW** | none | Decisions to wait for an answer to a command |
| `cost-metric` | `none` | `unit`: cost per operator (`^step-cost`). `time`: elapsed time |
| `min-step-cost` | 0.01 | Least cost of an operator, with `unit` |
| `cost-weight` | 1 | Weight of path cost against state value |
| `heuristic-weight` | 1 | Above 1: faster search, plan not always the cheapest |
| `desired-preferences` | `true` | Use the preferences marked on goals (preferred, avoid) |
| `gps-desired-ordering` | `true` | Use the task's order of goals |
| `rl` | `false` | Reward 1 for success and -1 for failure |
| `agent-mode` | none | `testing`: report the result to the environment |
| `desireds-source` | none | `elaboration`: goals come from rules, and the run halts after them. `language`: goals come from instructions |

5. **Weaknesses:**
   1. At most 10 goals in one `^desireds`.
   2. Goals cannot be negated, counted, or have relations of three arguments; the task needs its own rule for those.
   3. RL support is only the two rewards.
   4. A command that the environment never answers makes the agent wait for ever, unless `output-wait-limit` is set.

## 3. selection-world

1. **Use it** when operators tie and the task has rules that apply its operators internally.
2. **It does** look-ahead: it tries each operator in a copy of the world, with iterative deepening, and turns the results into preferences and chunks. By default it finds a plan with the fewest steps.
3. **NEW:** nothing is learned from a result that rests on a random pick (except among plain indifferent operators); goals to maintain are compared by a number; it holds all look-ahead rules now.
4. **Flags.** Start with none set.

| Flag | Default | Use |
|---|---|---|
| `max-evaluation-depth` | 12 | Set above the longest plan needed. Above 20, raise `max-goal-depth` too |
| `init-evaluation-depth` | `unachieved-desireds` | `one`: when one operator can achieve several goals |
| `iterative-step` | `operator` | `tie-impasse`: long forced chains between choices. `cost`: cheapest plan when costs vary widely |
| `optimize` | `false` | `true`: the cheapest plan, with a cost metric |
| `max-look-ahead-steps` | 1000 | Stops a runaway evaluation |
| `failure-grounding` | `counter` | Keep. `explicit` is slower; `none` can leave outdated failures |
| `aspiration`, `aspiration-step` | none, 1 | Accept any plan this cheap. Not yet measured |
| `termination`, `progress-threshold`, `progress-score` | depth, 0.15, unachieved goals | `progress`: cut branches that make little progress. Not yet measured |
| `cost-quantum` | none | Least increase of the cost limit, with `iterative-step cost` |

5. **Weaknesses:**
   1. Cost grows quickly with depth and with the number of tied operators. Long puzzles (Hanoi with 4 disks, missionaries) did not finish in our 90-second runs.
   2. It needs the right effects of every operator. It does not learn them, and has no model of chance.
   3. It does not notice repeated states; the task needs a rule for that.
   4. With `tie-impasse`, depth counts only ties, so a search can become very long.
   5. Chunks learned in look-ahead can be too general, or costly to match with many tied operators. This is an open problem.

## 4. object-world

1. **Use it** when goals name objects that the agent must first find: a percept, a remembered object, or "a mug".
2. **It does** the scene and attention, the matching of a description to a real object (grounding), assumed objects during look-ahead, and storing objects in semantic memory.
3. **NEW:** it holds all rules about perceived objects, which were partly in `agent-world`; the marks that look-ahead tests always have a value, so chunks keep the test.
4. **Flags:** `smem-store` (`false`; `true` stores the scene when a goal is achieved) and `explore` (`false`; `true` explores for objects).
5. **Weaknesses:**
   1. The task must supply the operators that look for objects and that retrieve them from memory.
   2. A description can have only a class and one other feature.
   3. Finding an object is not itself evaluated by look-ahead.

## 5. thor-soar

1. **Use it** only for the kitchen agent in AI2-THOR. Load `thor.soar` after the library; it needs the THOR-Soar connector.
2. **It does** the kitchen operators (go, pick up, open, cook, clean, slice), exploration, memory of the kitchen, and perception with a limited view. THOR-Soar itself loads this copy, also for its agents that learn tasks from language.
3. **NEW:** limited field of view, re-identification of objects that get new handles, walking up before acting, grounding from semantic memory, and times stated in an instruction ("for 40 seconds").
4. **Flags:**

| Flag | Default | Use |
|---|---|---|
| `view-frustum`, `reidentify-objects` **NEW** | from the connector, else `false` | Limited view; new handles each time an object is seen |
| `smem-retrieve`, `epmem-retrieve` **NEW** | `true`, `false` | Find objects in semantic or episodic memory |
| `initialize-scene-with-smem` | `false` | Start from a remembered scene |
| `close-doors-desired` | `true` | Close what was opened, as part of the goal |
| `clean-up-on-success` | `false` | Tidy up after success. Not tested recently |
| `explore`, `explore-receptacles`, `search-open-surfaces` **NEW** | `false` | Look around the room, in closed containers, on open surfaces |
| `task-search-control` | `true` | Hand-written preferences among the kitchen operators |
| `above-computed` | `false` | Work out `above` relations |

   It also sets `cost-metric time`, `iterative-step tie-impasse` and `run-mode ongoing`. `mea-operator-selection` must stay `true`.

5. **Weaknesses:**
   1. Knowledge of one kitchen is built into its semantic memory.
   2. With re-identification on, the goal "a potato is reachable" loops when the potato is in a closed upper cabinet.
   3. Putting five dirty dishes in the dishwasher runs out of memory with the full view and learning on: one learned rule is too costly to match.
   4. When an object is really gone, look-ahead can run out of memory.
   5. v2.87 was tested on the 84 tasks in the internal simulator, and on only a few in AI2-THOR.
