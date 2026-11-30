# RL template defect: template instances after init-soar never match (28 Nov 2026)

- `template-bug.soar`: test case (see its header for how to run it).
- `rl-template-fix.diff`: proposed one-line fix in `reinforcement_learning.cpp` (clear the EBC variablization map in
  `rl_build_template_instantiation`, after `clear_symbol_identity_map()`); not built or tested.

The shareable write-up was made on 28 Nov 2026 (Claude, supervised by John E. Laird). Found in the families mac-rl
agent (original and world versions), which is held out until the fix is built (Tasks/Families/caps.json).
World-Conventions L11-010.
