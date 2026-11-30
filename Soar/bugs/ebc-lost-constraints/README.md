# EBC defect: a rule learned through a just-learned rule loses its inequality tests (29 Nov 2026)

Write-up: https://claude.ai/artifact/RcUuWfNoLQT1WwFwZFkF2X

- `ebc-lost-constraints.soar`: learns rule 1 (keeps the inequalities) and rule 2 (loses them). Source, `run 10`, print both chunks.
- `check-two-objects.soar`: only p and q at the bank, learning off, rule 2 pasted in; with rule 2 `cross` is rejected,
  without it not.
- `control-rule1-loaded.soar`: rule 1 loaded as an ordinary rule, learning on; rule 2 then keeps the inequalities.

No fix proposed: the kernel could not be built or debugged here; the write-up narrows the search (constraints attached
from local conditions, the reinstantiated instantiation of a new rule, `variablize_tests_by_lookup`).
Checked on Soar 9.6.50 (Python SML). Found in WorldSpec bridge-and-torch with learning (Soar - To-do row 10).
