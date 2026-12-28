# Vision port list: THOR-Soar agent rules the library's thor-soar lacks

28 December 2026. Compares the library in `Soar/soar-library` (v2.51, 8 December 2026) with the THOR-Soar agent on `Center-for-Integrated-Cognition/THOR-Soar` main at `a73d5816` (agent 2.1.8, 27 December 2026). It goes with the Proposed workbook rows L6-020, L10-022, L12-010, L13-030 to L13-032, L15-030, L17-005 and L20-058 to L20-063 in `World-Conventions-v6.xlsx`.

## How the list was made

- Rules were compared by name in THOR-Soar's `agent/thor-soar` and `agent/default-world`, the two folders the library was built from (`build-provenance.csv`). Library names were mapped back through `rule-renames.csv`.
- The baseline is THOR-Soar at `f1fab078` (1 December 2026), before the vision work. "New" means a rule added since then whose name is not in the library. "Edited" means a rule whose body (comments and whitespace ignored) changed since then.
- Nothing was run. A rule can be missing by name but have an equivalent under another name, and an edited rule may also have been changed in the library since 1 December. Each one needs a look before it is ported.

## Port status (28 December 2026)

The list was ported in library v2.53 (`Soar/soar-library/CHANGES.md`), from THOR-Soar main at `e640790` (the agent is still 2.1.8). These rules were left out on purpose, because the library has its own or a newer rule for the same purpose:

| THOR-Soar rules | What the library has |
| --- | --- |
| Achieved and unachieved marks (PR 30) | The marks are i-supported since v2.50. |
| `apply*achieved-max-depth*indifferent`, increment and limit rules (PR 43) | `selection-world` already stops at `^flags.max-evaluation-depth` and picks at random. Its default is 12; THOR-Soar's is 5. The default is unchanged. |
| `*copy-unsliced-class`, `elaborate*state*slicing` (PRs 29, 32) | `anchor-smem-source-retrieve` and `^transformed-source-known` (v2.50). |
| `*opened-by-search`, `*look-inside`, `*searched-after-closed` (PRs 26 to 29) | `search-closed-receptacles` looks in and closes what it opens (v2.50). |
| `apply*break-object*internal*not-egg` (PR 24) | The library's own look-ahead rules for a broken object (v2.51). |
| `apply*slice-object*internal*no-cook*no-temperature` (PR 29) | The library's internal rule needs no temperature or cook state. |
| Attend rules `*contains*reidentify` and the candidates for searching closed receptacles (PRs 18, 38) | The library attends these objects through the scene. |
| Separate `*reidentify` copies of the reachable and scene-update rules (PRs 38, 39) | One rule covers both modes, through `^percept-handle` or `^derived-from-input`. |

## Already in the library

- Achieved and unachieved marks on operator desireds are i-supported (L8-019), so THOR-Soar PR 30 needs no port. The library's `thor-soar/elaborations/achieved-desireds-operators.soar` has 15 `:i-support` rules.
- Grounding falls back to the source class of a transformed object (v2.50). This covers most of THOR-Soar's `copy-unsliced-class` (PR 32). The PR 21 smem-failure records may still be needed.
- A held object is picked up again after closing a container in the way (v2.51, `take-out-needed-object`). The THOR-Soar PR 32 test, which keeps the target's container open, is different and is in the list below.

## Needs the THOR-Soar connector too

These rules read input that only the current THOR-Soar connector writes. They can't be ported without it.

| Rules | Input they need | Connector change |
| --- | --- | --- |
| `approach-before-acting.soar` (L20-063) | `^well-positioned` on input-link objects | PR 27 |
| `go-to.soar` approach retries (L20-063) | `^status error` on approach commands | PR 29 |
| `reidentify-objects.soar` and all `*reidentify` variants (L20-062) | `^reidentify-objects true`, new handles, `^io.output-link.handle-map` | PRs 38, 39 |
| `version.soar` | `^agent-version` read by the connector | PR 17 |

## New rules not in the library (112 rules in 21 files)

| File (THOR-Soar `agent/`) | PRs | Rules |
| --- | --- | --- |
| `default-world/agent-world/find-object/assume-successful-grounding.soar` | 23 | `apply*assume-successful-grounding*sliced*not-in-world`, `apply*assume-successful-grounding*not-sliced*not-in-world` |
| `default-world/selection-iterative-deepening/Impasse__Operator_Tie/achieved-max-depth.soar` | 43 | `apply*achieved-max-depth*indifferent` |
| `default-world/selection-iterative-deepening/Impasse__Operator_Tie/init-current-evaluation-depth.soar` | 43 | `apply*init-current-evaluation-depth*max*flag` |
| `thor-soar/anchor-smem-object-retrieve.soar` | 21, 29, 32 | `apply*anchor-smem-object-retrieve*remove-failed-query`, `apply*anchor-smem-object-retrieve*search*copy-class`, `apply*record*smem-retrieval-failed`, `apply*anchor-smem-object-retrieve*search*copy-unsliced-class`, `elaborate*state*slicing`, `elaborate*state*slicing*inherit` |
| `thor-soar/approach-before-acting.soar` | 27, 29, 38 | `apply*approach-before-acting*approach`, `apply*approach-before-acting*approached`, `apply*approach-before-acting*clear*approach-other`, `apply*approach-before-acting*clear*approach-bbox`, `apply*approach-before-acting*forget-well-positioned`, `apply*approach-before-acting*forget-well-positioned*reidentify` |
| `thor-soar/break-object.soar` | 24, 30, 43 | `apply*break-object*external*egg*on*create-event` |
| `thor-soar/elaborations/attended-objects.soar` | 38 | `thor-soar*elaborate*state*desired*contains*reidentify` |
| `thor-soar/elaborations/reachable.soar` | 27, 32, 34, 38, 39 | `elaborations*elaborate*state*world*reachable*memory*in-open-container`, `elaborations*elaborate*state*world*remembered-object-range`, `elaborations*elaborate*state*world*reachable*memory*on-reachable-surface`, `elaborations*elaborate*state*world*reachable*on-looked-at-surface`, `elaborations*elaborate*state*world*reachable*false*reidentify`, `elaborations*elaborate*state*world*reachable*memory*in-open-container*reidentify`, `elaborations*elaborate*state*world*reachable*memory*on-reachable-surface*reidentify`, `elaborations*elaborate*state*world*reachable*on-looked-at-surface*reidentify`, `elaborations*apply*reachable*memory*pick-up-failed`, `elaborations*apply*reachable*memory*pick-up-failed*clear`, `elaborations*apply*reachable*put-down-refused`, `elaborations*apply*reachable*put-down-refused*clear` |
| `thor-soar/external-operator-application.soar` | 22 | `apply*operator*external*argument1*look-at*support`, `apply*operator*external*argument1*look-at*support*looked-at` |
| `thor-soar/find-object/clear-searched.soar` | 18, 26, 27, 43 | `apply*clear-searched*search-closed-receptacles-marks`, `apply*clear-searched*surface-searched`, `find-object*propose*clear-searched*class`, `apply*clear-searched*class*once` |
| `thor-soar/finish-broken-egg.soar` | 30, 43 | `thor-soar*propose*finish-broken-egg*frustum`, `thor-soar*propose*look-for-broken-egg`, `thor-soar*prefer*broken-egg-operators`, `thor-soar*elaborate*broken-egg*no-container-position`, `apply*look-for-broken-egg*done`, `apply*finish-broken-egg*memory*relation`, `apply*finish-broken-egg*remove-original-from-scene`, `apply*finish-broken-egg*remove-event` |
| `thor-soar/go-to.soar` | 22, 26, 29, 38 | `apply*go-to*external*on-support*no-position`, `apply*go-to*external*in-container*not-perceived`, `apply*go-to*approach-error*retry-with-bbox`, `apply*go-to*approach-bbox-error*retry-with-object`, `apply*go-to*clear*approach-retried` |
| `thor-soar/go-to/Impasse__State_No-Change/look-at.soar` | 22, 43 | `goto*SNC*thor-soar*propose*look-at-in` |
| `thor-soar/reidentify-objects.soar` | 38, 39, 45 | `reidentify*elaborate*flags*reidentify-objects`, `reidentify*elaborate*reid`, `reidentify*elaborate*percept*unbound`, `reidentify*elaborate*percept*max-d2*graspable`, `reidentify*elaborate*percept*max-d2*openable`, `reidentify*elaborate*percept*max-d2*fixed`, `reidentify*elaborate*candidate*location`, `reidentify*elaborate*candidate*location*within`, `reidentify*elaborate*candidate*held`, `reidentify*apply*merge-on-pick-up`, `reidentify*apply*merge-on-pick-up*by-percept-handle`, `reidentify*apply*merge-on-pick-up*remove-relations`, `reidentify*elaborate*candidate*features`, `reidentify*elaborate*candidate*features*size`, `reidentify*elaborate*candidate*features*no-size`, `reidentify*elaborate*candidate*features*within`, `reidentify*elaborate*candidate*best-for-percept`, `reidentify*elaborate*candidate*best-for-object`, `reidentify*apply*bind`, `reidentify*apply*bind*same-percept-handle`, `reidentify*apply*bind*remove-old-percept-handle`, `reidentify*apply*bind*clear`, `reidentify*apply*bind*clear*false`, `reidentify*apply*create`, `reidentify*apply*unbound*not-in-view`, `reidentify*elaborate*output-link*handle-map`, `reidentify*elaborate*output-link*handle-map*entry`, `reidentify*apply*look-at*not-seen-where-expected`, `reidentify*apply*location-unknown*remove-relation`, `reidentify*apply*location-unknown*remove-contains` |
| `thor-soar/remove-destroyed-object.soar` | 39, 45 | `thor-soar*propose*remove-destroyed-object*reidentify`, `apply*slice*success*mark-slice-succeeded`, `thor-soar*propose*assume-unseen-slices`, `thor-soar*prefer*assume-unseen-slices*over*task-operator`, `apply*assume-unseen-slices*create-slice`, `apply*assume-unseen-slices*copy-features`, `apply*assume-unseen-slices*move-relation`, `apply*assume-unseen-slices*remove-object`, `apply*assume-unseen-slices*remove-world-object` |
| `thor-soar/search-closed-receptacles.soar` | 16, 18, 21, 23, 26, 27, 29 | `thor-soar*elaborate*attend*search-closed-receptacles*candidate`, `apply*search-closed-receptacles*opened-by-search`, `apply*search-closed-receptacles*look-inside`, `apply*search-closed-receptacles*searched-after-closed` |
| `thor-soar/search-open-surfaces.soar` | 16, 18, 29 | `thor-soar*elaborate*attend*search-open-surfaces*candidate`, `thor-soar*propose*search-open-surfaces*info`, `apply*search-open-surfaces`, `thor-soar*compare*scan-room*search-open-surfaces`, `thor-soar*compare*search-open-surfaces*search-closed-receptacles`, `thor-soar*compare*search-open-surfaces*unreachable`, `thor-soar*elaborate*search-open-surfaces*expected-distance`, `thor-soar*compare*search-open-surfaces*distance` |
| `thor-soar/slice-object.soar` | 29 | `apply*slice-object*internal*no-cook*no-temperature` |
| `thor-soar/smem-copy-retrieved-in.soar` | 38 | `thor-soar*elaborate*smem-copy-retrieved-in*container-candidate*reidentify`, `thor-soar*elaborate*smem-copy-retrieved-in*existing-container*reidentify`, `apply*smem-copy-retrieved-in*create-in*argument2-exist*reidentify`, `apply*smem-copy-retrieved-in*create-on*argument2-exist*reidentify` |
| `thor-soar/update-scene-smem-object-visible.soar` | 16, 26, 27, 29, 38 | `thor-soar*elaborate*update-scene-object-visible*remove-changed-feature*reidentify`, `thor-soar*elaborate*update-scene-object-visible*remove-changed-feature*activated*reidentify`, `thor-soar*elaborate*update-scene-object-visible*remove-changed-feature*contains*reidentify` |
| `thor-soar/version.soar` | 18, 26, 27, 29, 38, 39, 43, 45 | `elaborate*init-thor-soar*flags*agent-version`, `elaborate*init-thor-soar*print*agent-version`, `elaborate*init-thor-soar*output-link*agent-version` |

## Existing rules edited since 1 December (72 rules in 23 files)

| File (THOR-Soar `agent/`) | PRs | Rules |
| --- | --- | --- |
| `default-world/agent-world/elaborations/achieved-desired-operators.soar` | 30 | `agent-world*elaborate*operator*acheived-desired*handle*anchored-only`, `agent-world*elaborate*operator*acheived-desired*handle`, `agent-world*elaborate*operator*acheived-desired*info` |
| `default-world/agent-world/elaborations/smem-store-scene.soar` | 38 | `store-scene*smem*recur` |
| `default-world/agent-world/external-operator-application.soar` | 27 | `apply*operator*external*argument1`, `apply*operator*external*argument2*no-handle2` |
| `default-world/selection-iterative-deepening/Impasse__Operator_Tie/evaluate-operator/task-operator/Impasse__State_No-Change/initialize-failure-count.soar` | 29 | `failure-evaluation*propose*initialize-failure-evaluation`, `failure-evaluation*propose*initialize-failure-evaluation2` |
| `default-world/selection-iterative-deepening/Impasse__Operator_Tie/increment-current-evaluation-depth.soar` | 43 | `selection*propose*increment-current-evaluation-depth`, `selection*propose*increment-current-evaluation-depth*all-evals-have-values` |
| `default-world/selection-iterative-deepening/Impasse__Operator_Tie/init-current-evaluation-depth.soar` | 43 | `apply*init-current-evaluation-depth*max` |
| `thor-soar/anchor-info-existing-object.soar` | 18 | `thor-soar*compare*anchor-info-existing-object*in` |
| `thor-soar/anchor-smem-object-retrieve.soar` | 21, 29, 32 | `thor-soar*propose*anchor-smem-object-retrieve`, `apply*anchor-smem-object-retrieve*search*copy-features` |
| `thor-soar/break-object.soar` | 24, 30, 43 | `apply*break-object*external*egg*in-microwave*create-event`, `apply*break-object*internal`, `apply*break-object*internal*not-egg` |
| `thor-soar/close-container.soar` | 32 | `thor-soar*propose*close-container*open-object-in-the-way` |
| `thor-soar/elaborations/achieved-desireds-operators.soar` | 30 | `thor-soar*elaborate*operator*acheived-desired*handle2`, `thor-soar*elaborate*operator*achieved-desired*disjunction`, `thor-soar*elaborate*operator*acheived-desired*abstract-property`, `thor-soar*elaborate*operator*unacheived-desired`, `thor-soar*elaborate*operator*unacheived-desired-origin`, `thor-soar*elaborate*operator*unacheived-desired*abstract-property`, `thor-soar*elaborate*operator*unacheived-desired-origin*abstract-property`, `thor-soar*elaborate*operator*acheived-desired*holding`, `thor-soar*elaborate*operator*acheived-desired*holding*origin`, `thor-soar*elaborate*operator*unacheived-desired*holding*unachieved1`, `thor-soar*elaborate*operator*unacheived-desired*holding*unachieved2`, `thor-soar*elaborate*operator*acheived-desired*self`, `thor-soar*elaborate*operator*unacheived-desired**self`, `thor-soar*elaborate*operator*achieved-desired*container*stored`, `thor-soar*elaborate*operator*acheived-desired*container`, `thor-soar*elaborate*operator*acheived-desired*controlled-by`, `thor-soar*elaborate*operator*unachieved-desired*container*stored`, `thor-soar*elaborate*operator*unacheived-desired*container`, `thor-soar*elaborate*operator*acheived-desired*sliced`, `thor-soar*elaborate*operator*unacheived-desired*sliced*unachieved2`, `thor-soar*elaborate*operator*achieved-desired*handle*object*dishes-clean`, `thor-soar*elaborate*operator*achieved-desired*handle*object*dishes-not-clean` |
| `thor-soar/elaborations/attended-objects.soar` | 38 | `thor-soar*elaborate*state*desired*contains` |
| `thor-soar/elaborations/desireds.soar` | 18 | `elaborate*thor-soar*desired*holding-fork39*restricted` |
| `thor-soar/elaborations/distance.soar` | 38 | `thor-soar*elaborate*objects*distance`, `thor-soar*elaborate*objects*distance*remove-old` |
| `thor-soar/elaborations/reachable.soar` | 27, 32, 34, 38, 39 | `thor-soar*extract*reachable-objects`, `elaborations*elaborate*state*world*reachable`, `elaborations*elaborate*state*world*reachable*false`, `elaborations*elaborate*state*world*reachable*unknown` |
| `thor-soar/finish-broken-egg.soar` | 30, 43 | `thor-soar*propose*finish-broken-egg`, `apply*finish-broken-egg*microwave`, `apply*finish-broken-egg*microwave2`, `apply*finish-broken-egg*microwave3` |
| `thor-soar/go-to.soar` | 22, 26, 29, 38 | `apply*go-to*external*in-view*false`, `apply*go-to*external*in-container`, `apply*go-to*flush*looked-at` |
| `thor-soar/go-to/Impasse__State_No-Change/look-at.soar` | 22, 43 | `goto*SNC*thor-soar*propose*look-at-on` |
| `thor-soar/scene-creation.soar` | 38 | `apply*scene-creation*reattach`, `apply*scene-creation*not-hidden`, `apply*scene-creation*not-hidden*visible-again` |
| `thor-soar/search-closed-receptacles.soar` | 16, 18, 21, 23, 26, 27, 29 | `thor-soar*propose*search-closed-receptacles*info`, `thor-soar*propose*search-closed-receptacles*info*storage-location`, `thor-soar*propose*search-closed-receptacles*info*object-handle`, `thor-soar*propose*search-closed-receptacles*info*object-handle*storage-known`, `apply*search-closed-receptacles`, `apply*search-closed-receptacles1` |
| `thor-soar/search-smem.soar` | 21 | `thor-soar*propose*search-smem*object*class` |
| `thor-soar/smem-copy-retrieved-in.soar` | 38 | `apply*smem-copy-retrieved-in*create-in`, `apply*smem-copy-retrieved-in*create-on`, `apply*smem-copy-retrieved-in*create-in*argument2-exist`, `apply*smem-copy-retrieved-in*create-on*argument2-exist` |
| `thor-soar/update-scene-smem-object-visible.soar` | 16, 26, 27, 29, 38 | `thor-soar*elaborate*update-scene-object-visible*remove-changed-feature`, `thor-soar*elaborate*update-scene-object-visible*remove-changed-feature*activated` |

## Boolean flag tests to change in the port (L6-020)

L6-020 was accepted on 28 December 2026: rules test a boolean flag for true or for false, never with a negation (`-^flags.x true`). The library was changed in v2.53. These counts come from a text scan of the rule conditions, and nothing was run.

Library v2.51 has 11 conditions that negate a boolean flag. Each becomes a test for `false`.

| Library file (`thor-soar/`) | Condition | Rules |
| --- | --- | --- |
| `anchor-smem-object-retrieve.soar` | `-^flags.smem-retrieve true` | `thor-soar*apply*anchor-smem-object-retrieve*issued` |
| `search-closed-receptacles.soar` | `-^flags.smem-retrieve true` | `thor-soar*propose*search-closed-receptacles*info`, `thor-soar*propose*search-closed-receptacles*info*object-handle`, `thor-soar*propose*search-closed-receptacles*info*object-handle*storage-known`, `thor-soar*propose*search-closed-receptacles*info*storage-location` |
| `break-object.soar` | `-^flags.view-frustum true` | `thor-soar*apply*break-object*external*egg*in`, `thor-soar*apply*break-object*external*egg*in-on` |
| `elaborations/in-container.soar` | `-^flags.view-frustum true` | `thor-soar*elaborate*in-container`, `thor-soar*elaborate*in-container*picked-up`, `thor-soar*elaborate*in-container*put-down` |
| `elaborations/on-location.soar` | `-^flags.view-frustum true` | `thor-soar*elaborate*on-location-remove` |

One more rule, `thor-soar*propose*scan-room*object-anchored*class` (`scan-room.soar`), tests `^flags.smem-retrieve true` together with a second condition inside a negated conjunction. It can't be changed by replacing one test, so decide its form during the port.

The THOR-Soar agent (2.1.8) also needs changes when its rules are ported:

- It negates `reidentify-objects` in 16 rules, and `view-frustum` in 5 (`elaborate*in-container`, its `*picked-up` and `*put-down` variants, `elaborate*on-location-remove`, `thor-soar*propose*finish-broken-egg`). A few other rules test a flag inside a negated conjunction.
- `reidentify-objects` is only ever set to true, and the agent sets no value for `search-open-surfaces`. Both need a default of `false`.
