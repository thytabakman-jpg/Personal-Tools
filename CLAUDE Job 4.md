# Job 4: Triangle experience

**Owner-approved execution decisions:** Follow [the five current decisions](CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Execution, documentation and handoff

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; remove finished work from active queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 5 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. GitHub-hosted runner minutes still require explicit task-specific permission; use authorised alternatives.

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md)

This workstream is activated by the owner's approval of the six-job sequence or an explicit assignment. Follow the autonomous execution and handoff rules above.

**Identity:** The existing Triangle navigation, spatial transitions and animation experience.

**Mission:** Enable smooth, meaningful exploration of related knowledge while preserving the distinctive existing interaction and aesthetic.

**Vision:** Every valid navigation action behaves consistently in both directions and at every level.

**Goal:** Audit the complete valid transition matrix, repair actual defects and verify the result without flattening the intended visual design.

| Subjob | Deliverable |
|---|---|
| 4A | Enumerate runtime states and valid transitions |
| 4B | Verify keys, alternate controls, repeated input, depth and wraparound |
| 4C | Review spatial orientation, continuity, timing, easing and glow |
| 4D | Fix verified functional and visual defects |
| 4E | Retest complete relevant transition matrix and add regressions |
| 4F | Profile and optimize animation/rendering cost without visual compromise; rerun the complete acceptance matrix |

## Relevant links

- [Live Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) · [Study Guide source instructions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md) · [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md).
- **States and inputs:** [Triangle graph](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/graph.js) and [navigation](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/runtime/navigation.js).
- **Transitions and visuals:** [map camera](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/map/camera.js), [animation](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/runtime/animation.js), [Feelings PAD renderer](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/runtime/pad.js) and [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md).
- **Tests and handoff:** [transition checks](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tests/test_transition_handoff_fixes.mjs), [transition evidence](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Job%204%20Transition%20Evidence.md) and [shared release process](CLAUDE%20Release.md).

## Autonomous execution and exit criteria

1. Enumerate the authoritative runtime graph and establish the expected transition contract from the extended context and working reference transitions.
2. Test every valid directed edge in the actual renderer, including reverse, repeated and rapid input.
3. Repair reproduced deviations from the contract without redesigning working behaviour.
4. Retest repaired edges, adjacent edges and the complete matrix; repeat repairs and tests until all pass.
5. Profile and optimize the verified animation implementation (4F), provide practical evidence of improvement and visual parity, and rerun the applicable acceptance matrix.
6. Update the audit records and mark each completed subjob done. Return one completion report with coverage counts, repairs, regression evidence, exact revision and release issue number. Report “all clear” only when every applicable implementation check passes; otherwise identify the remaining blocker and unverified coverage. Live publication is a separate handoff, not an implementation acceptance gate.

Do not pause for routine implementation choices, defect confirmation, previews or individual approvals. Escalate only genuine blockers, conflicting design requirements that cannot be resolved from authoritative evidence, or actions outside granted permissions. Do not silently expand scope or claim publication without verification.

Existing tests are a starting point, not evidence of complete transition coverage. Source is in private ICC-System, not the Drawing Library. Completion requires documented expected/observed results for every valid edge, visual inspection of the actual renderer, regression checks and exact source/release identity. Job 4 assignment authorizes preparing and pushing the in-scope implementation to its appropriate working branch and creating a release issue in ICC-System with exact revision, changes, verification evidence and deployment instructions. Do not publish the live site; hand the integrated implementation and evidence to the shared release process for release. See [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md).

**Mandatory element-level gate:** The transition matrix must include a complete source-to-destination correspondence for every line, vertex, marker and label, with intentional paths, anchors, pivots, length constraints and reverse mappings. Apply the extended context's mandatory choreography specification to every valid directed edge. Smoothness and correct destination alone do not pass. No line fades or identity-breaking swaps. Verify intermediate renderer frames and include the element-level evidence in the final report.


## 4F: Performance optimization without visual compromise

### Purpose and decision context

The owner experiences occasional computationally heavy animations on an older Windows desktop (Intel i7-6700, Intel HD 530, 16 GB RAM). The purpose is to make the existing experience smoother by doing less unnecessary work, not to redesign it or qualify a particular machine. These specifications explain why efficiency matters; they are not test targets or acceptance requirements. OBS transparency and per-object glow explain the visual environment that existing behaviour must preserve.

### Work to perform

1. Inspect the actual animation/rendering implementation and identify avoidable work. Consider redundant geometry and trigonometry, repeated projections and matrix calculations, expensive shadows/glow/blur, overdraw, unchanged layers, redundant Canvas state changes, allocations and garbage collection, competing animation loops, layout reads and idle redraws. These are investigative leads, not a checklist of presumed defects.
2. Determine which opportunities offer meaningful benefit with low risk. Consider mathematically equivalent algorithms, cached invariant geometry and transforms, reusable buffers, compatible draw batching, cached glow or static layers where equivalent, and synchronized requestAnimationFrame scheduling. Choose techniques based on the actual implementation; no particular optimization is mandatory.
3. Preserve correct invalidation, transparency, z-order, blending, line identity, anchors, pivots, lengths, semantic labels, colours, timing and interruption/reversal behaviour. Do not trade away visual fidelity, resolution or choreography for efficiency.
4. Verify the computational benefit using proportionate evidence appropriate to the change, such as operation counts, code analysis or lightweight measurements in the available environment. Compare affected rendered transitions, including intermediate frames and reversals, against the intended geometry. Revert regressions and rerun relevant regression checks.
5. Integrate the improvements into the overall Job 4 repair and verification loop. Briefly summarize what was changed, why it is cheaper and how equivalence was verified in the consolidated completion report.

Use judgment about the depth of investigation and testing. No owner-hardware access, device qualification, FPS target, OBS benchmark, exhaustive performance metrics or separate performance report is part of this assignment.


## Transferred Triangle Transition Plan tasks (2026-12-28)

**Existing progress:** Some transition repairs and performance changes are already integrated. Historical sampled recordings cover 108 directed transitions, but do not establish element-level acceptance. See [Job 4 transition evidence](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Job%204%20Transition%20Evidence.md) and [issue #50](https://github.com/thytabakman-jpg/ICC-System/issues/50). Reconcile each task against current source and evidence before repeating work; open means acceptance remains unverified, not that no work has been done. The historical Feelings child-group repair also changes opacity: assess it against the no line-fade and continuous-identity contract before declaring that handoff accepted.

**Primary ownership: production Triangle runtime, repairs and qualification.** These executable tasks were transferred from [Feelings Triangle Transition Plan](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Feelings%20Triangle%20Transition%20Plan%20v1.2.md). Original task IDs, deliverables, acceptance criteria and dependencies are preserved. Transfer is **not completion evidence**. Reconcile existing repairs and tests before assigning work. Job 5I offers inspection tooling; the shared release process handles publication and live verification.

### Transferred task 1B: Capture Feelings transition defects (Job 4C/4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Reproduce both directions at multiple angles and record intermediate frames for axes, labels, heartbeat and lines.
- **Deliverable:** Reproduction matrix and frame evidence.
- **Done when:** Every owner-reported Feelings fault has reproducible steps or a recorded inability to reproduce.
- **Dependencies:** source identity from the shared release process task 1A; use the documented source branch to continue independent implementation and tests while live reconciliation is pending.

### Transferred task 1C: Compare affected views and OBS (Job 4C/4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Check Thoughts, Behaviours and PAD variants against the specific reported defects; compare website and OBS when accessible.
- **Deliverable:** Shared-versus-specific defect matrix.
- **Done when:** Each checked view has an outcome; unavailable OBS access is stated.
- **Dependencies:** source identity from the shared release process task 1A; continue independent implementation and tests while live reconciliation is pending.

### Transferred task 1D: Define geometry and object correspondence (Job 4A/4C)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Map each existing axis, triangle, centre, label, line endpoint and heartbeat from regular to full and back.
- **Deliverable:** Object/anchor correspondence table.
- **Done when:** Every moving element has a named identity, start, destination and anchor; no invented semantic connections.
- **Dependencies:** 1B.

### Transferred task 2A: Identify redundant pointer strokes (Job 4C)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Locate the renderer for short leader lines to labels at every Full Triangle depth, including Situation/Self/Other and Body/Felt/Neutral.
- **Deliverable:** Exact removal scope and code locations.
- **Done when:** Redundant strokes are distinguished from structural edges, PAD axes and meaningful connecting lines.
- **Dependencies:** source identity from the shared release process task 1A; continue independent implementation and tests while live reconciliation is pending.

### Transferred task 2B: Remove redundant strokes (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Eliminate the identified decorative pointers centrally where feasible without modifying meaningful geometry.
- **Deliverable:** Code change removing unwanted pointers.
- **Done when:** Pointers are absent across Thoughts, Feelings and Behaviours Full Triangle levels; meaningful lines remain.
- **Dependencies:** 2A.

### Transferred task 2C: Verify pointer cleanup (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Inspect all affected levels, rotations, zooms and both transition directions.
- **Deliverable:** Visual evidence and focused regression results.
- **Done when:** No unintended line loss or detached endpoints.
- **Dependencies:** 2B.

### Transferred task 3A: Preserve identity through Feelings handoff (Job 4C/4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Make Valence, Arousal and Dominance and their child geometry follow corresponding paths rather than appearing as unrelated replacements.
- **Deliverable:** Continuous regular-to-full object transformation.
- **Done when:** Every axis reaches its defined destination and retains identity in intermediate frames.
- **Dependencies:** 1D.

### Transferred task 3B: Keep moving line endpoints attached (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Bind meaningful connecting lines to the actual moving objects through rotation and perspective changes.
- **Deliverable:** Endpoint tracking correction.
- **Done when:** No line detaches or points to a stale location in either direction.
- **Dependencies:** 3A.

### Transferred task 3C: Anchor the Feelings label (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Bind the label to its intended parent geometry and define its path through the handoff.
- **Deliverable:** Stable Feelings label behaviour.
- **Done when:** Label never drifts independently across tested angles and directions.
- **Dependencies:** 1D, 3A.

### Transferred task 3D: Complete reverse handoff (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Apply the same correspondence and anchoring to Full-to-Regular Feelings.
- **Deliverable:** Correct reverse transition.
- **Done when:** Reverse path has continuous identity, endpoints and labels without replacement-like swaps.
- **Dependencies:** 3A, 3B, 3C.

### Transferred task 4A: Reproduce heartbeat inversion (Job 4C)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Identify the precise angles, direction and projection in which the heartbeat or Arousal orientation flips.
- **Deliverable:** Orientation reproduction case.
- **Done when:** Inversion is reproducible or explicitly unconfirmed with tested angles listed.
- **Dependencies:** 1B.

### Transferred task 4B: Correct orientation and attachment (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Keep heartbeat waveform polarity upright and attached to Arousal during movement and rotation; preserve original art.
- **Deliverable:** Heartbeat orientation code fix.
- **Done when:** No upside-down waveform in reproduced cases or tested angle sweep.
- **Dependencies:** 4A, 3A.

### Transferred task 4C: Validate shared PAD artwork (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Check regular, full, both handoffs, related PAD views and OBS where accessible.
- **Deliverable:** PAD orientation verification results.
- **Done when:** Orientation remains correct and no shared-artwork regression appears.
- **Dependencies:** 4B.

### Transferred task 5A: Isolate midpoint swamp (Job 4C)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Capture the Behaviours Regular-to-Full midpoint and locate the stall, wandering, reversal or unintended representation swap.
- **Deliverable:** Frame-specific cause and reproduction.
- **Done when:** Midpoint fault is pinned to a concrete frame/state/code path.
- **Dependencies:** source identity from the shared release process task 1A; continue independent implementation and tests while live reconciliation is pending.

### Transferred task 5B: Remove unintended intermediate motion (Job 4D)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Correct the faulty handoff while retaining intended visual design and semantic correspondence.
- **Deliverable:** Continuous Behaviours forward transition.
- **Done when:** No swamp, pause or unintended detour at the previously failing midpoint.
- **Dependencies:** 5A.

### Transferred task 5C: Validate reverse and interruptions (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Check Full-to-Regular, rotation, repeated toggles and interrupted input; retest other views if shared code changed.
- **Deliverable:** Behaviours regression evidence.
- **Done when:** All listed cases pass or remaining failures are explicitly documented.
- **Dependencies:** 5B.

### Transferred task 6A: Capture comparable performance baseline (Job 4F)

The owner selected practical evidence of improvement and visual parity. Detailed profiling, physical desktop access and OBS benchmarks are not mandatory; use the smallest evidence that supports the actual change.

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Identify relevant rendering costs and establish a comparable visual reference. Use proportionate profiling, code analysis, operation counts or lightweight measurements as appropriate; investigate frame pacing, script, drawing, layout or allocations when useful.
- **Deliverable:** Recorded baseline or cost analysis and visual reference.
- **Done when:** The relevant cost and test conditions are recorded; stutter is not mislabelled as a geometry defect.
- **Dependencies:** source identity from the shared release process task 1A; continue independent implementation and tests while live reconciliation is pending.

### Transferred task 6B: Implement proven low-cost optimisations (Job 4F)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Remove verified redundant per-frame work, redraws, calculations, allocations or DOM mutations where beneficial, without changing the successful transformation. Reuse the existing point-rotation and map-occupancy improvements when their evidence applies.
- **Deliverable:** Scoped performance changes where justified, or a documented finding that no further low-risk change is warranted.
- **Done when:** Each optimisation names its measured or inspected cost and preserves visual behaviour.
- **Dependencies:** 6A.

### Transferred task 6C: Compare before and after (Job 4F)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Compare equivalent transitions and affected visual frames, geometry, glow and input behaviour. Show the improvement with practical evidence such as operation counts, code analysis or lightweight timing; measure frame pacing when useful and available.
- **Deliverable:** Concise evidence of computational benefit and visual parity, with test conditions and limits.
- **Done when:** The practical benefit and visual parity are supported by appropriate evidence, or lack of benefit is recorded and the change reverted; visual regressions are rejected.
- **Dependencies:** 6B.

### Transferred task 6D: Check target environments (Job 4F)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Test on the slower desktop and OBS when accessible and useful; report any environment not checked. Access to either environment is not required for Job 4 completion.
- **Deliverable:** Available environment observations and testing limitations.
- **Done when:** No unverified claim of desktop or OBS improvement is made.
- **Dependencies:** 6C.

### Transferred task 7A: Run focused automated checks (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Execute existing relevant tests and add narrowly scoped regression cases for pointers, anchors, orientation and handoffs.
- **Deliverable:** Test output and any new regression tests.
- **Done when:** Relevant tests pass or failures are recorded with owners and next actions.
- **Dependencies:** 2C, 3A–3D, 4C, 5C, 6C. The original 3E reference had no corresponding task; the Feelings handoff work is 3A–3D.

### Transferred task 7B: Inspect visual and interaction matrix (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Check both directions, rotations, zoom, repeated toggles, rapid/interrupted input and reduced-motion mode.
- **Deliverable:** Visual acceptance matrix.
- **Done when:** Each scenario has pass/fail evidence, including intermediate frames.
- **Dependencies:** 7A.

### Transferred task 7C: Reconcile exceptions and limitations (Job 4E)

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Record unresolved defects, accessibility constraints and any performance/OBS limitations separately from passing checks.
- **Deliverable:** Release readiness record.
- **Done when:** No incomplete task is represented as verified or done.
- **Dependencies:** 7B.


## the shared release process deployment separation (2026-12-28)

Job 4's 23 transferred production Triangle tasks remain in Job 4. Finish implementation, verify the applicable complete transition matrix, integrate into the **documented authoritative Study Guide source branch** (confirm whether `study-guide-source-recovery` or a subsequently designated `main` is authoritative), and record exact source SHA, test results and outstanding qualification limits. Then mark **IMPLEMENTATION COMPLETE — AWAITING JOB 6 RELEASE** and hand the release package to [shared release process](CLAUDE%20Release.md). Job 4 does **not** require a live deployment, live FPS measurement, or the shared release process completion to close its own documented implementation scope.

Any historical wording about publishing, release issues or live acceptance is a **the shared release process handoff**, not a Job 4 completion gate. the shared release process can deploy a qualified subset early without waiting for all Job 4 tasks; this does not prematurely complete Job 4.

## Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](docs/Organized%20Folders%20v1.md) and [the dependency audit](Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.
