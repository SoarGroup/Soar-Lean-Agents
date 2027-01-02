# Bridge and torch: English to Soar through Lean (WorldSpec), 16 November 2026

## Regenerated 21 November 2026 (library v2.45, SoarLean release revision b)

Rules regenerated from `bridge-and-torch-spec.py` with `spec_backend.py` of `SoarLean-2026-11-21b-release.zip` (path B); `rosiegen compile` (path A) gives identical rules apart from the header; `rosiegen json` equals the Python JSON. 18 rules, as before. The 24 changed lines are the 18 November conventions: `^problem-space.name` tests on the task rules (World-Conventions L3-005), the three rule-group comments (L3-012), and `^unachieved-desireds true` in place of a binding of every unachieved desired. The semantics and Soar agree on every example state; `rosiegen replay` accepts every new run.

Runs on library v2.45 (Soar 9.6.6, defaults; outcome, decisions / actions):

| Seed | Stored run (rules of 16 Nov, library v2.41) | Rules of 16 Nov, library v2.45 | New rules, library v2.45 | Plan (new rules) |
|---|---|---|---|---|
| 1 | cap 400000 / 0 | not run | cap 400000 / 0 | - |

The earlier sections below describe the generation of 16 November.

**Status, 29 November 2026 (library v2.49 candidate): runnable with and without learning.** Default search (no cost search since 28 Nov, A-BT6) with repeat control. The repeat control did not fire from library v2.47 until 28 Nov (the rule tested ^versioned-operator, which v2.47 replaced); it then tested ^local-version, and since 2 Jan 2027 ^tried-tied-operator (L5-013): chunk only, seeds 1-3, 1,981-2,260 decisions before, 1,356-1,531 after. A repeated situation fails, compared object by object by positive conditions (JL, 29 Nov 2026, World-Conventions L14-068; from 28 to 29 Nov it ended as depth-exceeded). Seeds 1-3: chunk never 5,405-5,512 decisions; chunk only, first run, 3/3 solved in 2,589-2,794 decisions (with depth-exceeded, 28 Nov: 0/3), 5 crossings (17 minutes).

The sections below are the record of 21 November 2026.

Then: **not runnable yet.** The description is complete and checked by Lean, and the rules are generated and agree with it on every example state. The Soar agent does not solve the task: seed 1 makes no move within 400,000 decisions. The cause is in the library's cost search, not in the description (below).

## What it needed from WorldSpec (extensions made for this task)

- `update x p rhs` and `plus a b`: the clock's elapsed minutes grow by each crossing's time (A-BT2).
- `stepCost` on operators: a crossing's minutes are also its look-ahead cost, so the task can use the library's cost search (`iterative-step cost`, A-BT6).
- `repeatControl`: search control, not from the English, as decided by JL for the river crossings (16 Nov 2026). A look-ahead state that returns to where the people and the torch were earlier on its path fails (A-BT7; per-object positive comparison from 29 Nov 2026; depth-exceeded 28-29 Nov 2026).
- "The speed of the slower one" needs no maximum: `cross-two` takes a faster person `a` and a slower person `b` and adds `b`'s minutes (A-BT3).

## Checks

| Check | Result |
|---|---|
| Lean | `bridgeAndTorch_wellFormed : bridgeAndTorch.wellFormed = [] := by decide` proved |
| Path B input | `rosiegen json` identical to the Python JSON |
| Rules | path A (Lean) identical to path B (spec_backend.py) |
| Example states, Lean / Python / Soar | init, mid (Bob across, 3 minutes): not goal, not lost; final (17 minutes): goal; late (19 minutes): goal and lost, all three agree |
| Cheapest plan in the semantics | 17 minutes, 5 crossings: Ann and Bob over, Ann back, Cy and Di over, Bob back, Ann and Bob over |

## Soar runs (seed 1, Soar 9.6.6, library v2.41)

| Settings | Result |
|---|---|
| defaults, no repeat control | no move in 300,000 decisions |
| `iterative-step cost`, no repeat control | no move in 300,000 decisions; probe of 6 settings: none solves in 60,000 |
| `iterative-step cost` + repeat control | no move in 400,000 decisions; the top cost cap reaches 16 at decision 80,000 and 17 is never completed |
| defaults + repeat control | no move in 100,000 decisions |
| `tie-impasse` + repeat control | 6 moves in 100,000 decisions, each person over and back (real moves are not repeat-controlled) |

The search the agent needs is small: iterative deepening by cost with path-repeat checks expands 635 operators at cap 17 (the semantics, `worldspec_py.py`). Two observations point at the library:

1. Nested look-aheads run past the top cap: costs of 19 and 25 appear while the top selection's cap is 16.
2. The look-ahead records a success at path cost 25, where the clock is over 17 and the state is also lost.

## Findings on the way (fixed)

- A derived situation label is i-supported, so it lags the effects by one elaboration wave. A freshly applied look-ahead state matched its parent's label and was failed, which rejected every first move. The repeat check now compares the current world with each ancestor world directly.

## Assumption ledger

See the header of `bridge-and-torch-rules.soar` (A-BT1 to A-BT7). No `gap` or `tooling` assumption is open.
