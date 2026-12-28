# Job 4 Evidence v1

The [Job 4 checklist](../Documentation/Claude%20Jobs/CLAUDE%20Job%204.md) owns **29 task checkboxes** (six new 4A/4B/4D coverage tasks plus 23 transferred tasks with original IDs). This document is the single **evidence and output register**, not a second checklist. Historical 108 sampled transitions and previous repairs are candidates for reconciliation, not a complete acceptance result.

## Completion register

**Job 4 status:** REVIEW REQUIRED (existing repairs and historical evidence have not been reconciled)  
**Verified task completion:** 0/29 verified in this register  
**Last verification:** Not performed  
**Authoritative source SHA:** Not recorded  
**Release state:** Not assessed independently

| Stage | Status | Evidence | Blocker |
| --- | --- | --- | --- |
| 4A Runtime graph and navigation | REVIEW REQUIRED | Pending exhaustive graph and input audit | |
| 4B Element correspondence | REVIEW REQUIRED | Pending complete mapping and intermediate frames | |
| 4C Defect reproduction and repair | REVIEW REQUIRED | Pending transferred-task reconciliation | |
| 4D Full matrix and pedagogy/visual acceptance | REVIEW REQUIRED | Pending complete directed-edge regression | |
| 4F Performance and visual parity | REVIEW REQUIRED | Pending proportionate before/after evidence | |
| Release handoff | REVIEW REQUIRED | Pending exact integrated SHA and release record | |

**Meaning of zero verified:** No task has been credited in this register yet; it does **not** mean no repairs exist. Use NOT STARTED, IN PROGRESS, REVIEW REQUIRED, BLOCKED or DONE. Do not mark a stage DONE while any mapped task is unverified. Reconcile the checklist and task table before reporting completion.

## Task-level evidence

The transferred IDs remain their original identifiers; e.g. **Transferred 4A** is the heartbeat reproduction task, not the **new stage 4A**. Use the `Transferred` prefix when linking ambiguous IDs.

| Task ID | Deliverable or source path | Inspected/changed SHA | Actual tests and frames | Result / limitations | Verified by/date |
| --- | --- | --- | --- | --- | --- |
| 4A.1 | | | | REVIEW REQUIRED | |
| 4A.2 | | | | REVIEW REQUIRED | |
| 4B.1 | | | | REVIEW REQUIRED | |
| 4B.2 | | | | REVIEW REQUIRED | |
| 4D.1 | | | | REVIEW REQUIRED | |
| 4D.2 | | | | REVIEW REQUIRED | |
| Transferred 1B | | | | REVIEW REQUIRED | |
| Transferred 1C | | | | REVIEW REQUIRED | |
| Transferred 1D | | | | REVIEW REQUIRED | |
| Transferred 2A | | | | REVIEW REQUIRED | |
| Transferred 2B | | | | REVIEW REQUIRED | |
| Transferred 2C | | | | REVIEW REQUIRED | |
| Transferred 3A | | | | REVIEW REQUIRED | |
| Transferred 3B | | | | REVIEW REQUIRED | |
| Transferred 3C | | | | REVIEW REQUIRED | |
| Transferred 3D | | | | REVIEW REQUIRED | |
| Transferred 4A | | | | REVIEW REQUIRED | |
| Transferred 4B | | | | REVIEW REQUIRED | |
| Transferred 4C | | | | REVIEW REQUIRED | |
| Transferred 5A | | | | REVIEW REQUIRED | |
| Transferred 5B | | | | REVIEW REQUIRED | |
| Transferred 5C | | | | REVIEW REQUIRED | |
| Transferred 6A | | | | REVIEW REQUIRED | |
| Transferred 6B | | | | REVIEW REQUIRED | |
| Transferred 6C | | | | REVIEW REQUIRED | |
| Transferred 6D | | | | REVIEW REQUIRED | |
| Transferred 7A | | | | REVIEW REQUIRED | |
| Transferred 7B | | | | REVIEW REQUIRED | |
| Transferred 7C | | | | REVIEW REQUIRED | |

## Runtime directed-edge inventory

| Source state/level | Destination state/level | Action/key | Reverse edge | Valid/invalid rationale | Expected state and visual transition | Observed state | Source SHA | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Derive the complete edge list from the actual [graph](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/graph.js) and [navigation](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/runtime/navigation.js). Include direct selection, depth, rotation, wraparound, invalid actions, rapid input, reverse and interruptions where applicable. Record the enumerated total, passed, failed and untested counts. Do not extrapolate from 108 historical samples.

## Element-level correspondence

| Directed edge | Element stable identity | Source anchor/pivot | Destination anchor/pivot | Intended path and length constraint | Reverse correspondence | Intermediate frame evidence | Observed result |
| --- | --- | --- | --- | --- | --- | --- | --- |

For each valid edge, account for every line, vertex, marker, label and relevant semantic element, including entrants and exits. Check Valence/Energy, Dominance/Tension, Neural/Felt, moving midpoint and heartbeat polarity where relevant. Record intentional geometry, attachment, no line fading/swaps, colour meaning, camera, transparent OBS and per-object glow. Separate a visual handoff from a claim that two concepts mean the same thing.

## Controls and interaction

| Test case | Expected | Actual renderer/environment | Observed result | Reproduction | Regression SHA |
| --- | --- | --- | --- | --- | --- |
| Up / Ctrl+Alt+W deeper | | | | | |
| Down / Ctrl+Alt+S parent | | | | | |
| Left / Ctrl+Alt+A previous | | | | | |
| Right / Ctrl+Alt+D next | | | | | |
| Thoughts/Feelings/Behaviours ring wrap | | | | | |
| Intentional/Reactive/Habitual ring wrap | | | | | |
| Held/rapid/repeated/interrupt | | | | | |
| Direct selection and invalid edge | | | | | |
| Reverse/round trip and drift | | | | | |

## Pedagogy and visual QA

For every distinct transition type and any known defect, record (1) learner's intended concept/relationship, (2) semantic identities and expected spatial transformation, (3) actual intermediate visual frames and observed interpretation, (4) misconception or cognitive-load risk, (5) corrective repair and recheck, and (6) source SHA and rendering environment. A correct final state does not establish that the intervening animation teaches the right relationship.

If native [Pedagogy](../Tools/pedagogy.py) `review_task` is run, record exact `basis`, `kind`, `full`, supplied evidence, coverage, results, missing evidence, changes and rerun. Otherwise label the assessment **manual/editorial**. Neither a native result nor static code review establishes actual rendered choreography or learner comprehension.

## Performance and parity

| Revision before/after | Specific avoidable work | Comparable evidence (counts/analysis/timing) | Intermediate visual parity | Reverse/interruption parity | Result/limitations |
| --- | --- | --- | --- | --- | --- |

Use proportionate evidence of actual improvement. Do not require the owner's older computer, a particular FPS target, OBS hardware or a separate performance report. If available, record desktop/OBS observations as supplemental evidence, not mandatory gates.

## Final acceptance and handoff

**Complete directed-edge coverage:** __ / __ valid edges; __ failed; __ untested.  
**Element-level mapping coverage:** __ / __ semantic elements across valid directed edges.  
**Verified tasks:** __ / 29; list remaining unchecked IDs and blockers.  
**Integrated ICC-System source branch and SHA:** __.  
**Regression commands and results:** __.  
**Visual frame evidence and exceptions:** __.  
**Release candidate, issue (if useful), rollback and deployment instructions:** __.  
**Publication/live readback:** Not a Job 4 acceptance requirement; record only if independently verified by [shared release](../Documentation/Integration/CLAUDE%20Release.md).

Do not consume GitHub-hosted Actions runner minutes without explicit task-specific permission. Preserve existing source paths and historical links; do not copy private implementation source or private user data into this public register.
