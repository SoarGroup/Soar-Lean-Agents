# Release checklist: library, conventions and generators (21 November 2026; updated 9 December 2026)

A release brings **everything that generates or checks agents** up to date with the newest library and conventions, and
shows that every stored generated file is what the current generators produce. Work through the steps in order; record
each result in the release notes. A step that cannot be done is recorded as not done, with the reason.

Written after the release of 21 November 2026, which missed the classic-AI WorldSpec line (merged in
`SoarLean-2026-11-21b-release.zip`) and did not build `agentgen` or `worldcheck`.

## 1. Inventory (before changing anything)

1. **SoarLean packages.** List every zip in `SoarLean/` and `SoarLean/OLD/`. For each, check that the new release
   contains it: three-way merge it into the new package against the package it branched from; the merge must add
   nothing. A package that adds something is a missed line: merge it.
2. **Generators and their outputs.** Confirm the table below is complete (look for new `gen*.py`, `*-spec.py`, Lean
   task files and generator zips since the last release) and update it.
3. **Shared copies.** These files exist in several places and must be byte-identical:
   - `wg.py`, `convpass.py`, `goal_pass.py`, `check_derived.py`, `static_pass.py`, `type_pass.py`, `world_backend.py`:
     `SoarLean/worldgen/`, `Tasks/From-English/rosie-teaching/tools/` (all but `world_backend.py`),
     `SoarLean/agentgen/tools/` (`convpass.py`, `goal_pass.py`), `Soar-library-dev/tools/worldgen-vNN.zip`.
   - `worldspec_py.py`: `SoarLean/worldgen/`, `Tasks/webtasks/tools/`.

| Generator | Inputs | Outputs it must reproduce |
|---|---|---|
| `familygen` (`SoarLean/agentgen/Family/`) | Family Lean descriptions | `Tasks/Families/*/world-lean/*` (67 variants) |
| `rosiegen compile` (path A) and `worldgen/spec_backend.py` (path B) | `WorldSpec/Tasks/*.lean`, `*-worldspec.json` | Lean-path Rosie agents (Hanoi, fox-goose-bean, KenKen); `Tasks/webtasks/classic-ai/*/*-rules.soar` |
| Webtasks `*-spec.py` + `tools/worldspec_py.py` | `english-input.txt` statements | `*-worldspec.json`, `<Name>.lean` (must equal `rosiegen json`) |
| Rosie `gen.py` (per task) + `tools/rosie_*.py`, `wg.py` | `script.txt` | `Tasks/From-English/rosie-teaching/*/*` rule files: `gen.py` for `<task>-rules.soar`, and `gen.py --control SC-n[,SC-m]` for every stored search-control variant `<task>-scN[-scM]-rules.soar` (Tower of Hanoi 3, 4 and 5 disks, missionaries-and-cannibals) |
| English world agents `gen.py` | artists, mc, wizards, zebra worlds | their rule files |
| `Tasks/PDDL/tools/pddl2ws.py` → `worldspec_py.py json` → `worldgen/spec_backend.py` (path B; `run_pddl.py` does all three) | `Tasks/PDDL/<domain>/domain.pddl`, `problems/<problem>.pddl` | `Tasks/PDDL/<domain>/soar/<problem>/` (10 agents: `*-spec.py`, `*-worldspec.json`, `*-rules.soar`, the world file); runs with `run_pddl.py`, plans checked by the unified-planning validator |
| `agentgen`, `world_backend.py` | Water Jug descriptions | Water Jug variants (33 rules for water-jug-look-ahead flat) |
| `worldcheck` | generated rules, library | 0 violations on task rules; one run per agent, with all of the agent's files, since some checks look at the whole agent |
| `Tasks/From-English/rosie-teaching/tools/check_goal_values.py` | the loader files of generated agents | `ok` for every agent: each goal mark is true or false at every decision (L8-032) |
| `Conventions/gen_spec.py` | `World-Conventions-vN.xlsx`, `Soar-Conventions.xlsx` | `World-Conventions-Spec-vN.md`, `Soar-Conventions-Spec.md` |
| `Soar-library-dev/tools/worldgen-vNN.zip` | (generator copies) | the shared copies above |

## 2. Library and conventions

1. Library release zip in `Soar-library-dev/releases/` with `VERSION.txt` and a `CHANGES.md` entry.
2. Convention workbooks updated; every library or generator change that implements a convention cites its ID, and every
   new decision is recorded as a convention (fixes go into conventions and generators, never into generated agents).
3. `gen_spec.py` run; the spec `.md` files regenerated and committed; READMEs point to the current spec version.
4. The list of reserved state attributes (World-Conventions L6-004) made again: `python3 tools/state_attributes.py .` in
   `Soar/soar-library` writes `state-attributes.md`; with `--check` it only says whether the file is up to date.
   Then the names that worldcheck refuses (L6-004, L6-005): `python3 tools/reserved_names.py <repo>/Soar/soar-library` in
   `SoarLean/agentgen` writes `World/Reserved.lean`; it also takes `--check`. A name that is new there goes into L6-005 too.

## 3. Generators

1. Every generator updated for the new conventions; the Lean path (A) and the Python path (B) changed together.
2. One SoarLean package with every line merged (step 1.1); `README.md` section for the release.
3. Build every Lean program with `cmcsoar-release-…` beside `agentgen`:
   `lake build agentgen worldcheck rosiegen familygen`. Record the Lean version and the job count.
4. WorldSpec: every `wellFormed` theorem proved; `rosiegen json` equals the Python JSON for every task.

## 4. Regenerate and compare

Work on a fresh copy of `Tasks/` taken from the PC, not an older snapshot (a snapshot can lack files, as the
missionaries-and-cannibals `-sc1.soar` loader was missing on 6 Dec 2026). Before regenerating, list every stored
generated file (`*-rules.soar`, `*-worldspec.json`, `world-lean/*`) and match each to an inventory row and invocation;
a stored file that no invocation produces is a gap in the table (on 6 Dec 2026 the 19 search-control variants were
stale because no step regenerated them).

For every row of the inventory table: regenerate, then diff against the stored output.
- Paths A and B identical (apart from the header line) for every WorldSpec task.
- Every difference from the stored file is explained by a change in this release (name the convention or library
  change); anything unexplained is a defect to fix before release.
- Commit the regenerated files.

## 5. Evaluate

1. Test set: `python3 run_tests.py --libs <library>`; rebaseline with `--update` only for explained changes; second
   identical pass; new test set zip.
   - Reference Soar build (decided 9 Dec 2026, To-do row 10): the PyPI `soar-sml` 9.6.5 package. Until the first
     release after that date, the 125 control tests carry baselines from SoarSuite 9.6.6-bigbugfixrelease (v1.28) and
     the 396 library tests from `soar-sml` 9.6.5, and each build reproduces only its own set (9.6.5: 36 controls
     differ; 9.6.6: 15 library tests differ). At that release, re-baseline the 36 controls on `soar-sml` 9.6.5 (an
     explained change: the Soar build, not the library), say so in the test set README, and shorten this item to its
     first sentence. Record the build (`version` command, build date) with every baseline run.
2. Families: own settings and chunk-only, all variants.
3. Rosie tasks, seeds 1-3; English world agents; webtasks (classic AI, seeds 1-3), with the semantic checks
   (`rosiegen check` on every example state, `rosiegen replay` on every run).
4. Compare with the previous release's results; every regression gets a To-do row.
5. Results spreadsheet `Tasks/Results on library vN (date).xlsx`; failing variants with an orange background.

## 6. Publish

1. Release zips in place (library, test set, SoarLean); superseded zips to `OLD/`.
2. READMEs updated: Soar-library-dev, Soar, SoarLean, Tasks folders touched.
3. Release notes list: what changed, what was regenerated, results compared with the previous release, steps not done.
4. To-do sheet updated (fixed items to Completed, new regressions added).
