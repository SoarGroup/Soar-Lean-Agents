# EBC defect: learned rules explain a WME by a retracted support (29 Nov 2026)

Write-up: https://claude.ai/artifact/WTAbN2c22DqbAjqiGjinAx

- `ebc-stale-support.soar`: learns the over-general rule (source, `run 10`, print the chunk).
- `check-one-object.soar`: the same task with only object a red, learning off, the learned rule pasted in; with the rule
  `^done true` appears (wrong), without it no `^done`.
- `ebc-stale-support-fix.diff`: proposed change to `trace_locals` in `ebc_backtrace.cpp` (not built or tested).

Checked on Soar 9.6.50 (Python SML). Found through Rosie/WorldSpec bridge-and-torch with one desired per person
(Soar - To-do row 10).
