# Goal Applications

Version 1 | Bounded native extension; independent semantic interpretation remains open.

## Purpose

Use Goal to recover the actual governing objective and identify mismatches between the declared target, work, conditions and evidence. Distinct applications are lenses over the same semantic job, not twelve mandatory stages. Full collaboration uses the existing four-other-family policy; scoped audits are independently callable. Preserve Goal's configured preflight and existing result contracts. The host supplies admitted semantic evidence; Plan owns route selection, Architect owns structural judgment, and Verify owns independent satisfaction verification.

## Twelve native applications

| Lens | Native operation | Question |
|---|---|---|
| Identity | `recover_goal` | What is the governing target? |
| Ambiguity | `recover_goal` | Are alternative governing targets unresolved? |
| Multiple goals | `recover_goal_frame` | Which independently governed goals exist? |
| Goal hierarchy | `recover_goal_frame` | Is the declared decomposition topology consistent? |
| Prerequisites | `assess_goal_dependencies` | What necessary conditions remain unsatisfied or unknown? |
| Outcome progress | `audit_goal_progress` | Are outcomes witnessed or merely intermediate activity? |
| Alignment | `recover_goal_frame` | Is the user/object alignment receipt present and adequate on its declared basis? |
| Decomposition coverage | `audit_parent_coverage` | Does each alternative route cover the parent dimensions? |
| Drift | `audit_goal_change` | Which goal coordinates changed without declared authority? |
| Work relevance | `audit_goal_trace` | Which work has no declared outcome link and which outcomes have no supporting work? |
| Evidence fitness | `audit_goal_evidence` | Which admitted outcome witnesses are current, stale, conflicting or missing? |
| Portfolio conflicts | `audit_goal_portfolio` | Which goal pairs conflict or remain unreviewed? |

## New additive interfaces

All return dictionaries. Ordered ID inventories are unique nonblank strings, and declared links and witnesses carry nonblank evidence references. Invalid or duplicate coordinates are rejected, not silently overwritten.

- `audit_goal_change(before=GoalObject, after=GoalObject, authorized_changes={coordinate: evidence_ref})`: compares X, T, I, Sigma exactly; returns UNCHANGED, DRIFT, or AUTHORIZED_CHANGE_RELATIVE, including exact old/new coordinates and unapproved changes. Changed text does not prove semantic non-equivalence, and the function cannot validate the authenticity of authority references.
- `audit_goal_trace(outcomes=(...), work=(...), links=((work_id,outcome_id,evidence_ref),...))`: constructs the bipartite incidence graph, reports uncovered outcomes and unlinked work. A declared link is not a proof of contribution or necessity; indirect enabling work may be linked with evidence. Sufficiency stays OPEN. O(V+E) on the admitted finite inventory.
- `audit_goal_evidence(basis=..., outcomes=(...), witnesses=((witness_id,outcome_id,basis,status,evidence_ref),...))`: partitions PASS/FAIL witnesses by exact basis; stale witnesses are retained but cannot certify current coverage. Per-outcome statuses are CONFLICT, FAIL, PASS_RELATIVE, OPEN. The aggregate preserves conflict precedence, then fail, then open. Independent verification stays OPEN. O(V+E) on the admitted finite inventory.
- `audit_goal_portfolio(goal_ids=(...), relations=((left_id,right_id,status,evidence_ref),...))`: reviews unordered distinct pairs; status is COMPATIBLE, CONFLICT or OPEN. Missing and unresolved pairs remain visible. Duplicate pairs are rejected so competing assertions can be reconciled explicitly. Even all pairwise-compatible judgments do not establish joint feasibility; joint sufficiency stays OPEN. Pair inventory is quadratic in goal count. Multi-Object can investigate irreducible higher-order conflicts, and Plan can evaluate feasible alternatives.

These operations support Goal's evaluation frame; they do not transfer independent truth, scheduling, mutation or conflict-resolution authority into Goal. Core strategy hints expose them to Reconcile, Project Manager, Verify and Plan respectively, subject to actual registered application bindings and current needs. The strategy catalogue now contains 181 suggestions; prior counts are historical.

## Verification

`Tests/test_goal_applications.py` independently enumerates 256 coordinate/authority configurations, 16 bipartite incidences, 8 witness patterns and 64 three-goal pair classifications (344 finite combinations). It also checks invalid declarations and strategy discoverability. Twelve scoped native application demonstrations ran on host-authored examples; a separate registered full Goal transport call received four distinct supporting families (Architect, Show Me the Math, Raise the Ceiling and Verify). Neither these finite checks nor transport receipts establish autonomous natural-language extraction, general semantic equivalence, independent evidence truth or global goal completeness. Prior functions remain unchanged. No paid runner minutes are authorized.

## Conversational Goal referent discovery

### Host connection for referent discovery

For a conversational request, use the host's actual authorized file search, file read, repository lookup, calendar, task or other relevant connector. First identify required referents from the recovered goal; discover candidates, inspect evidence, and continue search where ambiguity matters. Pass the real observations to `Core.goal_host.make_discovery(search_host)` for an in-process provider, or run `python -m Core.goal_host < observations.json` in the portable runtime for a native assessment of a host's connector findings. The JSON keys are needs, candidates, searched, scope and coverage, with field names from GoalReferentNeed and GoalReferentMatch. Keep data local to the authorized host; never post private search receipts to the public Personal-Tools repository. A chat host lacking connector access reports OPEN and does not manufacture an observation. The bridge does not itself grant connector access or automate the host's semantic judgments.
