# State attributes that the library uses

Written by `tools/state_attributes.py` from the rules of this library; do not edit it by hand. World-Conventions L6-004: every
attribute of an operator is copied onto the operator's substate, so an operator must not have an attribute with one of
these names. Run the script again for each release.

## Names an operator must not use (130)

| State attribute | Projects whose rules use it |
|---|---|
| `^applied-lookahead` | selection-world, thor-soar |
| `^aspiration-level` | selection-world |
| `^attends` | object-world, thor-soar |
| `^boolean-flag` | agent-world, object-world, selection-world, thor-soar |
| `^boolean-flag-warned` | agent-world |
| `^bound-check` | selection-world |
| `^choices` | agent-world, selection-world, soar-base |
| `^chosen-by-knowledge` | selection-world |
| `^constants` | agent-world, thor-soar |
| `^constraint-failure` | selection-world, thor-soar |
| `^cost-bound` | selection-world |
| `^cost-bound-path` | selection-world |
| `^cost-exceeded` | selection-world |
| `^cost-within-cap` | selection-world |
| `^counted` | selection-world |
| `^counted-id` | selection-world |
| `^counter-item` | thor-soar |
| `^deep-copy-world` | selection-world, thor-soar |
| `^default-state-copy` | selection-world |
| `^depth-exceeded` | agent-world, selection-world |
| `^desired-handle` | agent-world |
| `^duplicate-look-ahead-operator` | object-world, selection-world, thor-soar |
| `^duplicate-of` | selection-world |
| `^environment` | agent-world |
| `^environment-ended` | agent-world |
| `^environment-output-map` | agent-world, thor-soar |
| `^epmem` | thor-soar |
| `^epmem-anchor-cue` | thor-soar |
| `^events` | agent-world |
| `^exhaustion-failure` | selection-world |
| `^expected-value` | selection-world |
| `^explore-structure` | thor-soar |
| `^external-top-state` | agent-world, object-world, selection-world, thor-soar |
| `^failed-check` | agent-world |
| `^failed-operators` | agent-world |
| `^failed-subgoal` | agent-world, selection-world |
| `^failed-subgoal-operator` | selection-world |
| `^failure` | agent-world, selection-world |
| `^failure-string` | selection-world, thor-soar |
| `^feature-count` | selection-world |
| `^flag-override` | agent-world, object-world, selection-world, thor-soar |
| `^flags` | agent-world, object-world, selection-world, thor-soar, thor-tasks |
| `^found-value` | selection-world |
| `^ground-count` | selection-world |
| `^ground-scope-declared` | selection-world |
| `^ground-world-object` | selection-world |
| `^ground-world-objects` | selection-world |
| `^grounding` | selection-world |
| `^grounding-paired-class` | object-world, thor-soar |
| `^grounding-task-placeholder-class` | object-world, thor-soar |
| `^impasse` | agent-world, object-world, selection-world, soar-base, thor-soar |
| `^indifferent` | selection-world |
| `^interaction-stack` | agent-world, thor-soar |
| `^internal-actions` | agent-world, selection-world, thor-soar |
| `^io` | agent-world, selection-world, soar-base, thor-soar |
| `^item` | selection-world, soar-base |
| `^item-count` | selection-world |
| `^item-no-evaluation` | selection-world |
| `^look-ahead-operator` | object-world, selection-world, thor-soar |
| `^look-ahead-selected` | selection-world |
| `^lose` | selection-world |
| `^max-evaluation-depth` | selection-world |
| `^memory-exhausted` | thor-soar |
| `^memory-query-issued` | thor-soar |
| `^minimum-numeric-value` | selection-world |
| `^monotonic-candidate` | agent-world |
| `^no-desireds` | agent-world |
| `^no-evaluation` | object-world, selection-world |
| `^not-all-operators-evaluated` | selection-world |
| `^numeric-indifferent-operator` | selection-world, thor-soar |
| `^numeric-value` | selection-world |
| `^operator` | agent-world, object-world, selection-world, soar-base, thor-soar |
| `^operator-progress` | agent-world |
| `^operator-selection` | selection-world |
| `^output-map` | agent-world |
| `^output-wait` | agent-world |
| `^partial-failure` | selection-world |
| `^partial-success` | selection-world |
| `^passed-down-minimum` | selection-world |
| `^perception-monitor` | thor-soar |
| `^problem-space` | agent-world, object-world, selection-world, thor-soar |
| `^progress-cut` | selection-world |
| `^progress-rate` | selection-world |
| `^progress-score` | selection-world |
| `^prohibit-failure` | selection-world |
| `^quiescence` | agent-world, selection-world, soar-base, thor-soar |
| `^random-continuation` | selection-world |
| `^random-path` | selection-world |
| `^random-pick` | selection-world |
| `^random-tie-candidate` | selection-world |
| `^real` | agent-world, object-world, selection-world, soar-base, thor-soar |
| `^reid` | thor-soar |
| `^remembered-counter-range` | thor-soar |
| `^remembered-object-range` | thor-soar |
| `^remembered-reachable` | thor-soar |
| `^required-success` | agent-world, selection-world, thor-soar |
| `^restore-held` | thor-soar |
| `^restore-held-put-down` | thor-soar |
| `^retrieved-in` | thor-soar |
| `^retrieved-object` | thor-soar |
| `^reward-link` | agent-world |
| `^scene` | object-world, thor-soar |
| `^scene-smem` | thor-soar |
| `^searches-cleared-class` | thor-soar |
| `^selection-superstate` | object-world, selection-world |
| `^smem` | object-world, soar-base |
| `^smem-query` | soar-base, thor-soar |
| `^smem-retrieval-failed` | thor-soar |
| `^smem-retrieve` | soar-base |
| `^smem-storage-structure` | object-world |
| `^smem-store` | soar-base |
| `^standing-output` | agent-world, thor-soar |
| `^state-grounded` | selection-world |
| `^state-value` | selection-world |
| `^stuck` | agent-world |
| `^stuck-candidate` | agent-world |
| `^stuck-count` | agent-world |
| `^success` | agent-world, selection-world, thor-soar |
| `^super-desireds` | agent-world, object-world, thor-soar |
| `^svs` | thor-soar |
| `^thor-soar-classes` | thor-soar |
| `^top-selection` | selection-world |
| `^top-state` | agent-world, selection-world, soar-base, thor-soar |
| `^transformed-source-known` | thor-soar |
| `^tried-tied-operator` | selection-world |
| `^type` | agent-world, thor-soar |
| `^unary-success-best` | selection-world |
| `^untried-tied-operator` | selection-world |
| `^waiting-command` | agent-world |
| `^world` | agent-world, object-world, selection-world, thor-soar |

## Names the library also uses on operators (18)

An operator may have these, with the meaning the library gives them.

| Attribute | Projects whose rules use it on a state |
|---|---|
| `^argument1` | thor-soar |
| `^attribute` | agent-world, object-world, selection-world, soar-base, thor-soar |
| `^completed-operator` | agent-world |
| `^cost-cap` | selection-world |
| `^current-evaluation-depth` | selection-world |
| `^desireds` | agent-world, object-world, selection-world, thor-soar, thor-tasks |
| `^effect-desireds` | object-world |
| `^evaluation` | object-world, selection-world, thor-soar |
| `^name` | agent-world, object-world, selection-world, soar-base, thor-soar, thor-tasks |
| `^remaining-operators` | selection-world |
| `^repeat-count` | agent-world |
| `^root-progress-score` | selection-world |
| `^scan-record` | thor-soar |
| `^start-depth` | selection-world |
| `^super-desired` | thor-soar |
| `^superstate` | agent-world, object-world, selection-world, soar-base, thor-soar, thor-tasks |
| `^termination-desireds` | agent-world, object-world |
| `^unseen-food` | thor-soar |
