# CMC, Soar and ACT-R in Lean — combined package (2026-12-11)

This archive puts the Lean formalizations of the Common Model of Cognition, Soar and ACT-R in one
Lake package, `cmcsoar/`. Nothing in the Lean sources was changed; the package was assembled from:

| Part | Source in Soar-Lean-Agents | Date |
|---|---|---|
| CMC (2017, metacognition, emotion) and Soar 9.6.6 (with SVS, incremental layer), docs, tests, tools | `CMC/cmcsoar-release-2026-11-14.zip` (the locked reference release) | 2026-11-14 |
| ACT-R 7 (`ACTR/`, `ActrMain.lean`, `tools/actr/`) and the lakefile with the `ACTR` library and `actr-lean` executable | `CMC/Architectures/ACT-R/actr-lean.tar.gz` (supersedes the smaller 2026-11-11 `actr-lean.zip`) | 2026-11-12 |

The ACT-R archive was made as an overlay on the cmcsoar package; its only change to existing
files is the lakefile, which adds `lean_lib ACTR` and `lean_exe «actr-lean»`.

## Build

Lean 4.35.0 (pinned in `cmcsoar/lean-toolchain`), core library only.

```
cd cmcsoar
lake build                 # CMC, Soar and ACT-R: every definition and proof
lake build soar-lean       # the Soar program
lake build actr-lean       # the ACT-R program
```

Checked 2026-12-11 on Linux: `lake build` and `lake build ACTR actr-lean` complete without errors,
and no `sorry` appears in `CMC/`, `Soar/` or `ACTR/`.

## Not included

- Sigma: the Lean Sigma spec is not in this package (`CMC/Architectures/Sigma/SigmaArch.zip`).
- The 2026-11-19 forgetting-wording patch to `CMC/Base.lean` (`CMC/cmc-docs-2026-11-19.patch`),
  which is waiting for the next release, is not applied.
- Build outputs (`.lake/`) are left out.

Assembled by Claude, supervised by John E. Laird, 2026-12-11.
