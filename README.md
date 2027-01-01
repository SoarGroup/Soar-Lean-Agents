# Soar-Lean-Agents

Soar agents created from English -> Lean -> Soar, with the shared Soar library they run on and the Lean 4 specifications of the Common Model of Cognition (CMC), Soar, ACT-R and Sigma that support the work.

Start here:
- `RESUME.md`: current status and next steps of the English-to-Soar and library work.
- `Soar/docs/Soar-Lean-Agents-Manual-draft-v2.docx`: the manual, which includes how to set up Claude, Soar and a session to generate a Soar agent from English (Chapter 6), how to interface to an external environment (Chapter 7) and a worked Water Jug example (Appendices I to K).
- `Soar/soar-library/`: the Soar library every project loads (v2.87, 31 December 2026).
- `CMC/cmcsoar-release-2026-11-14.zip`: the Lean specifications of the CMC and of Soar (see `RELEASE.md` inside it); `STATUS.md` here is a copy of its status file.
- `Slides/From-English-to-Soar-CIC.pptx`: the main deck.

## Loading the Soar library

All projects load one copy of the library, `Soar/soar-library`. `VERSION.txt` and `CHANGES.md` inside it give the version and every change.

    pushd <repository>/Soar/soar-library
    source soar-library.soar      # soar-base, selection-world, agent-world, object-world
    source thor.soar              # only for Thor-Soar agents
    popd

The library needs Soar 9.6.6 (the SoarSuite 9.6.6 bug-fix release, used for all current tests) or a 9.6.50 build; releases up to 9.6.5 reject `$` in conditions.

Soar 9.6.6 download (the zip is not kept in this repository): <https://github.com/SoarGroup/Soar/releases/download/untagged-d618888db86c4a9e18ee/SoarSuite_9.6.6-bigbugfixrelease-Multiplatform.zip>

Each library release is a numbered zip in `Soar-library-dev/releases` (`soar-library-restructured-v2.NN.zip`) with an entry in `CHANGES.md`. To install a release, delete `Soar/soar-library` and unzip the release in `Soar/`: from v2.35 on, each release zip's top folder is `soar-library/`. (Up to v2.34 the top folder is `soar-library-restructured/`; copy its contents into `Soar/soar-library` instead.) `VERSION.txt` names the installed version. The load lines above do not change.

## Layout

### Root
- `README.md`, `RESUME.md`, `STATUS.md` (copy of the Lean release's status), `LICENSE`.
- `OLD/` folders (here and in any subfolder) hold superseded files and are ignored by git (`.gitignore`).

### `Soar/`
Using Soar and the shared library. `Soar/README.md` lists the contents.
- `soar-library/`: the shared library (v2.50). Projects: soar-base, selection-world (with iterative deepening), agent-world, object-world, thor-soar and thor-tasks, each a VisualSoar project with its datamap; `tools/` holds the build scripts (parser, datamaps, chunker).
- `docs/`: `Soar-Lean-Agents-Manual-draft-v2.docx` (draft manual; it supersedes the former setup guide `English-to-Soar-Setup.docx`), `Visual Soar User's Manual.html`.
- `bugs/`: `Soar-9.6.5-Kernel-Defects.docx` (defects found in the Soar 9.6.5 kernel, with their status in 9.6.6), `soar-dollar-bugs/` (two defects with `$`: repro programs, code locations, proposed fixes), `ebc-lost-constraints/`, `ebc-stale-support/`, `rl-template/` (chunking and RL-template defects, each with a repro) and `row5-kernel-crash-repro.zip` (segmentation fault with look-ahead and means-ends operator substates, worked around in the library).
- `Proposals/`: proposals for new library competences and architecture changes, one Word document each.
- `lean-spec/`: `Soar-on-CMC-Lean.docx` (and `.pdf`), `Soar-Lean-map.xlsx` (copies of those in the Lean release's `doc/`), `SOAR-LEAN-CONTEXT.md` (the release's `CLAUDE.md`; rename to `CLAUDE.md` to have it loaded), `Value of Lean Soar.docx`.

### `Soar-library-dev/`
Development of the shared library (formerly `Default-conversion`, the conversion of the Soar default libraries). `Soar-library-dev/README.md` lists the contents and the release policy.
- `releases/`: numbered library releases; current `soar-library-restructured-v2.50.zip` (same content as `Soar/soar-library`; v2.50: output errors and stuck states end in rejection or task failure, the task gives an operator-implementation substate its problem space, Thor-Soar grounding fallbacks and release defaults). `RELEASE-CHECKLIST.md` is the release procedure; `candidates/` holds release candidates.
- `testset/`: numbered regression test sets; current `soar-library-testset-v1.55.zip` (521 tests, for v2.79 to v2.87). Each zip's `README.md` records the baseline changes of every version.
- `docs/`: `Soar-Library-Refactoring-Proposal-v3.docx`, `Restructure-Build-Report-v1.md`, `Cost-Aware-Evaluation-Plan-v2.docx`, `Option-Selection-Guide-v1.md`, `Search-Settings-Intake-Checklist-v1.md` (choosing a task's search settings), `History-verify-guardrails-force-conflict.md` (removed in v2.38, kept for reintroduction).
- The former `findings/` folder is in `OLD/findings/` (7 Dec 2026); library defects and limitations are now rows of the Soar – To-do list.
- `tools/`: `worldgen-v30.zip` (generators for the generated test tasks, the shared copies of the SoarLean releases), `restructure-tools-v2.22.zip`, `option-selection/` (option-selection tools, unpacked, including `probe_settings.py`), `soar-lint/` (the linter with its step-0 report and baseline), `staticize/`.

### `SoarLean/`
- `SoarLean-2026-12-31-release.zip`: one Lean package with agentgen (task-design language and generator), the World library and worldcheck, WorldSpec and rosiegen, familygen, plus the Python world-rule back end; release of 31 December 2026, for library v2.79 and later. `README.md` says how to build and use it and records every release.
- `install-lean-sandbox.sh`: installs Lean 4.35.0 in a Claude cloud workspace (where elan cannot download toolchains).

### `Conventions/`
Both workbooks were reorganized on 18 Nov 2026: rows sorted by level and then by topic (in the order a Soar system is developed), and renumbered with level-based IDs (L0-001 ..., L3S for Soar-only guidance, L6P for project conventions, L20 for Thor), numbered jointly across the two workbooks.
- `World-Conventions-v6.xlsx`: the world conventions workbook.
- `Soar-Conventions.xlsx`: conventions for Soar programs in general; its World-Conventions column marks rows shared with, or moved to, the world conventions.
- `World-Conventions-Spec-v8.md`, `Soar-Conventions-Spec.md`: reference specifications generated from the workbooks by `gen_spec.py` (rebuild after every workbook change).
- `id-renumbering-map-2026-11-18.csv` (old ID to new ID, 18 Nov) and `id-renumbering-map.csv` (17 Nov): IDs in older documents and in zips go through these maps.
- `VisualSoar-Project-Conventions.docx`: conventions for laying out an agent as a VisualSoar project.
- `Conventions-Guide.md`: short summary of each level of the conventions, with what is new and what may be missing.

### `Tasks/`
Task agents that load `Soar/soar-library`.
- `From-English/`: agents written directly from English under the world conventions: `artists-world/`, `zebra-world/`, `mc-world/`, `wizards-world/`, `Three-mens-morris/`, `UWM/`, `gen3-experiment/`, and `rosie-teaching/` (games and puzzles from English, with their generated rules). `From-English/README.md` lists them.
- `webtasks/`: tasks from the web with WorldSpec agents: `classic-ai/` (bridge-and-torch, Cheryl's birthday, guard patrol and tour, instant insanity, monkey and bananas, muddy children, tower of London, vacuum world, with English inputs for others), `csplib/`, `simon-tatham/` (including the mastermind agents); `WORLDSPEC-EXTENSIONS.md`.
- `Families/`: the step 6 task agents in 14 families, each as the original program, the world-convention version and the version generated from English (`english/`), with the harness (`run.py`, `list.txt`, `caps.json`, `english-tools/`); see `Families/README.md`. `families-world-lean-2026-12-05.zip` holds the current familygen output; `families-soar-conv.zip` the originals brought into line with Soar-Conventions.
- `STEP6/`: the blind round trip of 68 tasks (`Blind-Round-Trip-68.xlsx`, `blind-round-trip-68.zip`) and the step 6 package (`step6-consolidated-2026-11-08.zip`); these use the libraries of early November.
- `PDDL/`: 14 classic planning domains with 308 problems, and the tools that turn PDDL into WorldSpec and Soar agents (`tools/run_pddl.py`). The generated agents are not stored.
- `hps-tasks.zip`: PDDL task sets derived for replicating Langley, Barley and Meadows (2018): blocks world, five puzzle, kinship and logistics, 52 problems.
- `io-reference-and-conventions.zip`: an input/output reference agent (`io-guess`) and `IO-Conventions-Proposed.md`.
- `Issues-Priority-2026-11-15.xlsx`: open issues by priority (15 Nov; the live list is now the Soar – To-do sheet).
- `Results on library v2.NN (date).xlsx`: the release evaluation of each library release; current `Results on library v2.87 (2026-12-31).xlsx`.
- `soar-agents-default-libraries.zip`, `soar-agents-working.zip`, `soar-agents-other-issues.zip`: agent library test results (early November).

### `CMC/`
- `cmcsoar-release-2026-11-14.zip`: the reference release of the Lean 4 specifications (Lean 4.35.0): the CMC in three versions (2017, metacognition, emotion) with the proofs that each contains the one before, and Soar on the CMC with the executable model `soar-lean`.
- `cmcsoar-work-2026-11-14-theorems.zip`: a working copy of 14 November (theorems).
- `CMC-Lean papers and proposals/`: `CMC Metacognition Guide to the Lean Specification v2.docx`, `CMC-Lean-Summary-v3.docx`, `CMC-Three-Way-Comparison-v9.docx`, `Lean-CMC-commentary.docx`, `Formal, Executable Theories of Cognition.docx`; `CMC Extensions/CMC-Emotion-Open-Questions.docx`.

### `CMC/Architectures/`
- `ACT-R/`: `ACT-R-on-CMC-Analysis-v8.docx` (latest), `-v7.docx`, `-v6 CL.docx` (with Christian Lebiere's comments); `actr-lean.zip`, `actr-lean.tar.gz` (the ACT-R Lean specification).
- `Sigma/`: `Sigma-on-CMC-Analysis-v8.docx`, `Sigma-CMC-Mapping-for-Review-v7.docx` (latest, with v5 and v6), `Sigma38-Findings-for-Review-v4.docx`, `Sigma-Survey-v2.docx`, `Sigma-CMC-Status-2026-11-17.docx`, `SigmaArch.zip` (the Lean specification of Sigma), `From-Rosenbloom-2026-11-16/`, `Run-2026-11-24/`.

### `Slides/`
Decks, including `From-English-to-Soar-CIC.pptx` (main), the English-to-Soar setup, roles and without-Lean decks, world-convention decks, Development-Process, Finding-Library-Defects, Soar-Lean-Spec, the data-flow deck and the step 6 summary. The decks predate the shared library (15 November).

### `Papers/`
- Wray, Schmidt and Jones, *Cognitive Systems Engineering with Coding Models* (10 Jul 2026).
- Thor-Soar agent documentation (exported 8 Nov 2026).

### Other folders
- `Documents/`: working documents (CIC agenda, task specification in English, task families, Polya search control, Mastermind agents, Thor-Soar view frustum, clean-room regeneration of Thor-Soar).
- `Research Ideas/`: new library competences; strategy and control knowledge.
- `ARC/`: converting the ARC Soar agent.
- `Diagrams/`: the agentgen pipeline diagrams (`render.sh`; rendered by `.github/workflows/render-diagrams.yml`).
