# Mastermind guesser: four hand-written Soar agents (30 November 2026)

*Written by Claude, supervised by John E. Laird.*

**Runnable.** All four agents run on library v2.49 (on v2.87 the two consistent agents and the world split agent were run again on 2 or 3 seeds: all solved) with `mmenv.py` and solve every game they were given (results below).

The agent is the guesser. The environment holds the hidden code. There are 4 pegs and 6 colours, repeats are allowed, and the game is lost after 10 guesses. Each guess is scored with black (right colour, right place) and white (right colour, wrong place) counts.

The agents were written by hand, not generated. WorldSpec has no hidden state or percepts (option 1a of `../../WORLDSPEC-EXTENSIONS.md`, skipped 16 Nov 2026), and it does not allow counting in conditions, which the feedback tests need (JL chose hand-writing, 30 Nov 2026).

| Folder | Conventions | Guess policy |
|---|---|---|
| `standard/mastermind-consistent` | Soar-Conventions (VisualSoar layout, like `Families/<family>/original`) | consistent guessing |
| `standard/mastermind-split` | Soar-Conventions | split scoring |
| `world/mastermind-consistent` | World-Conventions spec v8, default-world library v2.49 (Direct-World, like `Families/<family>/world`) | consistent guessing |
| `world/mastermind-split` | World-Conventions spec v8, library v2.49 | split scoring |

## Formulation: no search over guesses or feedback

The large spaces come from treating "guess" as one operator with four colour parameters, which ties 1,296 operators at once. They also come from evaluating a guess by look-ahead over feedback the agent cannot predict. None of the agents does either.

- **The outer loop has no look-ahead.** A guess is an action sent to the environment, and the feedback comes back as an observation on the input-link. The agent never simulates feedback, so the hidden code never enters its search.
- **Consistent guessing.** The next guess is the lexicographically first code consistent with all the feedback so far. This guess is found by an explicit depth-first search over a draft code on the state, using three operators:
  - `set-peg` fills the first empty slot with the next colour to try there.
  - `backtrack` empties the last filled slot.
  - `start-search` clears the draft after the opening guess is scored.

  Slots are filled in a fixed order (the slot order of World-Conventions L21-001) and colours tried in a fixed order. A partial draft fails a record (a scored guess) on any of four bounds, where mb is black matches among the filled slots, mt is colours shared with the record, and free is the number of empty slots:
  - mb > black
  - mb + free < black
  - mt > black + white
  - mt + free < black + white

  The search resumes where it stopped after each guess, since the consistent set only shrinks. Over a whole game it never revisits a code, and no operator is ever tied.
- **Split scoring.** All 1,296 codes are kept as candidates on the state. Each candidate is scored against each record by elaboration and ruled out on a mismatch.
  - From the third guess on, each consistent candidate gets `^parts`: the number of distinct feedback results it would get against the consistent candidates (the "most parts" criterion).
  - The candidates with the most parts get a best preference. All consistent candidates are indifferent, so there is no tie impasse and no look-ahead.
  - Scoring is gated by two non-task operators, `start-scoring` and `count-parts`. Elaborations alone would pair every candidate with every other while a new record's eliminations were still arriving.

### Changes from the formulation discussed in chat

- **Most parts instead of the smallest largest group.** Soar rules can count distinct results, since each is one element and there are at most 14. They cannot count how many candidates share a result without an operator loop.
- **The second guess is not scored.** After the opening, up to 256 candidates remain. Scoring them (up to 33,000 pairs) took 2 minutes for one decision with 208 candidates. By the third guess at most about 110 remain.

Python reference over all 1,296 secrets (`strategies.py`):

| Strategy | Mean guesses | Worst |
|---|---|---|
| consistent (first consistent code) | 5.022 | 8 |
| split, as built (guess 2 random consistent, then most parts) | 4.509 | 7 |
| split, scoring guess 2 too | 4.469 | 6 |
| Knuth minimax over all codes (published) | 4.476 | 5 |

## Assumption ledger

- **A-MM1:** 4 pegs, 6 colours (red, orange, yellow, green, blue, purple, in that order), repeats allowed; Tatham's Guess defaults.
- **A-MM2:** the agent guesses. The environment (`mmenv.py`) holds the secret, scores each guess, and ends the game when a guess scores 4 black or after 10 guesses (lost).
- **A-MM3:** the opening guess is red red orange orange (Knuth's 1122) in all four agents.
- **A-MM4 (consistent):** codes are taken in lexicographic order by the colour order of A-MM1, filling pegs 1 to 4.
- **A-MM5 (split):**
  - The second guess is any consistent code, chosen at random.
  - From the third guess on, the guess is a consistent code with the most parts, ties at random.

## Gaps and departures from the conventions (named, not assumed)

- **WorldSpec cannot state this task.** It has no hidden state or percepts, and no counts in conditions. The agents are hand-written.
- **The guess is one argument.** Written when the library sent at most 3 arguments (up to 7 since v2.51; World-Conventions L9-005, L9-010). The world agents send the 4-peg code as one non-object argument, the colour handles joined by `-` (`red-red-orange-orange`, L10-004). The environment reads that form.
- **No internal application for `guess`** (L9-012). Its effect is the feedback, which depends on the hidden code. No look-ahead is used. The effect is applied by environment-effect rules (`environment.soar`, `:o-support`), as the opponent's moves are in `Families/tictactoe/english`.
- **The draft and the candidates are on the state, not the world.** They are the agent's hypotheses, not the task situation (L7-005). Derived counts for each record go on a `^check` copy on the state, never on the world's record objects (L7-015).
- **Standard agents write the guess command in the operator's own application rule**, not through a generic copy of `^actions` (Soar-Conventions L3-028, L3-091). The guess proposal retracts in the cycle it is applied (`^guesses-sent` changes), and the command's parameters, made by the proposal, went with it (observed: an empty `^guess` command).
- **Counting.** Counts use RHS arithmetic in elaborations, 0/1 indicators summed. The split agents use pattern families generated by `gen_scoring.py` (16 rules for a colour count, 16 for black, 64 for shared colours), so each pair costs one working-memory element per value. Every count is at most 4 or 14, within the enumerated range of L8-004, but by sums rather than enumerated counting rules.
- **Soar version:** runs here used Soar 9.6.50 (the pip soar-sml kernel); the project's runs use SoarSuite 9.6.6. Rerun locally to confirm.

## Optional library overrides

`many-proposals-compare.soar` replaces four default-world comparison rules. Their partial matches grow with the square of the number of proposed operators, which doubled the world split agent's time. Load it after the library only in tasks that propose many operators at once. With few proposals it gives no benefit. It uses the rule names of library v2.50 and later (corrected 2 January 2027: two rules had their v2.49 names, so the library's cutoff-search rule was not replaced). Library v2.87, Soar 9.6.5, seeds 1 and 2: the same guesses and decisions, 20 s against 42 s.

## Running

```
python3 mmenv.py standard/mastermind-consistent/mastermind-consistent.soar --all --reference consistent
python3 mmenv.py world/mastermind-split/mastermind-split.soar --seeds 1-100 --reference split --json out.jsonl
python3 strategies.py          # Python reference numbers
python3 gen_scoring.py OUT     # regenerates scoring.soar for the split agents
```

- `--reference consistent`: checks that every game's guesses are the same as the Python strategy's, guess for guess.
- `--reference split`: checks that every guess after the second is consistent and has the most parts.
- `results/` holds the JSON lines of the runs below.

## Results (library v2.49, Soar 9.6.50, chunk never, one agent per run with init-soar between games)

Seed k draws the secret with `random.Random(k)`. All counts are per game; working-memory size is Soar's mean over the game's cycles.

| Agent | Rules (task + library) | Games | Solved and halted | Mean guesses | Worst | Decisions per game (max) | Firings per game | WM changes per game | Mean WM size (max) | Wall time per game | Reference check |
|---|---|---|---|---|---|---|---|---|---|---|---|
| standard consistent | 48 | all 1,296 | 1,296 | 5.022 | 8 | 199 (879) | 9,739 | 48,979 | 634 (1,544) | 0.8 s | 1,296 agree guess for guess |
| world consistent | 51 + 736 | all 1,296 | 1,296 | 5.022 | 8 | 207 (888) | 9,930 | 50,308 | 800 (1,842) | 0.9 s | 1,296 agree guess for guess |
| standard split | 211 (35 + 176 generated) | seeds 1-100 | 100 | 4.42 | 6 | 16.7 (23) | 41,423 | 71,069 | 32,810 (66,348) | 8.7 s | 100 agree |
| world split | 214 (38 + 176 generated) + 736 | seeds 1-100 | 100 | 4.42 | 6 | 24.1 (32) | 43,064 | 85,496 | 34,351 (66,600) | 17.3 s | 100 agree |

Guess distributions (number of games solved in 1 / 2 / 3 / 4 / 5 / 6 / 7 / 8 guesses):

- **Consistent agents (both):** 1 / 12 / 71 / 253 / 588 / 286 / 78 / 7.
- **Standard split:** 0 / 2 / 5 / 45 / 45 / 3.
- **World split:** 0 / 1 / 10 / 40 / 44 / 5. Ties among top candidates are broken at random, so the two split agents' games differ, but their means are the same.

Notes:

- On seeds 1-100 the Python split strategy averages 4.45, 4.57 and 4.48 guesses (three random tie-breaking seeds, worst 6). The consistent strategy averages 4.97 (worst 7).
- **Consistent agents:** they make the same guesses as the Python reference in every game. They spend about 200 decisions a game on set-peg and backtrack, with no tie and no look-ahead.
- **Split agents:** they make one decision per guess, plus enumerate-codes, start-scoring and count-parts. Almost all their firings and working memory are elaboration: the 1,296 candidate scores for each record, and the pairs of each scoring round.
- **World agents' extra decisions:** about 8 a game, from library operators (initialize-agent-world, goal-completed, waits for output).
- **World split's doubled wall time:** firings are about the same as the standard split's. The extra time is the library's 736 rules matching the scoring round's working-memory changes (86,000 against 71,000 per game).
- Lost games (`--max-guesses 3`) end through `stop` (standard) or goal-completed with ^result failure (world), with the game reported lost.

## Files

- `mmenv.py`: the environment.
- `strategies.py`: the Python reference.
- `gen_scoring.py`: writes the split agents' `scoring.soar`.
- `english-input.txt`: the task's English input.
- `standard/<variant>/<variant>.soar`: loader for a standard agent; the rules are in the folder of the same name (`elaborations/`, one file per operator).
- `world/<variant>/<variant>.soar`: loader for a world agent; it loads `Soar/soar-library` through `../../../../../../Soar/soar-library`, then the flat rule files.
- No VisualSoar `.vsa.json` project files were made.
