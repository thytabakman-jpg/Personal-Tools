# Job 4 Evidence v1

The [Job 4 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) owns **29 task checkboxes** (six new 4A/4B/4D coverage tasks plus 23 transferred tasks with original IDs). This document is the single **evidence and output register**, not a second checklist. Historical 108 sampled transitions and previous repairs are candidates for reconciliation, not a complete acceptance result.

## Completion register

**Reconciliation performed:** 2026-12-29 (source inspection only; no new test execution).  
**ICC-System inspected main-head candidate:** [`cc2be9d3f8a53e9ddca3d4eedca9546e3db55b8c`](https://github.com/thytabakman-jpg/ICC-System/commit/cc2be9d3f8a53e9ddca3d4eedca9546e3db55b8c), from the latest repository commit listing at inspection. Individual source blob SHAs below are more precise than a historical release claim.  
**Verified task completion:** **0/29** under each task's complete acceptance contract; **this does not mean zero implemented**.  
**Source evidence:** Current graph, navigation, map camera, PAD renderer, animation, focused test source; [historical transition report](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Job%204%20Transition%20Evidence.md).  
**Historical tests:** 108 directed transitions recorded with zero page errors on an older candidate; source-level handoff regression test exists. Neither was rerun here.  
**Live/OBS:** Not independently tested; shared release owns publication.

| Stage | Status | Evidence | Remaining acceptance |
| --- | --- | --- | --- |
| 4A Runtime graph and navigation | IN PROGRESS | Graph topology enumerated; input.js keyboard mapping and ring wrap statically traced | Enumerate special runtime edges; execute real key, wrap and interruption matrix |
| 4B Element correspondence | IN PROGRESS | PAD tip-growth and orientation geometry present | Complete per-element anchors and intermediate-frame evidence |
| 4C Defect reproduction and repair | IN PROGRESS | Several historical fixes exist | Resolve pointer, Feelings, heartbeat and Behaviours-specific acceptance gaps |
| 4D Full matrix and pedagogy/visual acceptance | IN PROGRESS | 108 historical sampled transitions; focused regression test exists | Current complete matrix, pedagogy and visual parity |
| 4F Performance and visual parity | IN PROGRESS | Occupancy and rotation optimisation; local benchmark reported | Comparable current benefit and visual parity evidence |
| Release handoff | REVIEW REQUIRED | Historical source/release reports | Final integrated source SHA, results and limits |

### Reconciled task inventory

**Interpretation:** “Implementation present” means code exists, not that the task's entire acceptance contract passes. “Partial evidence” means some relevant work exists but the deliverable is incomplete. “Review required” means current inspection cannot establish the specific requested repair. All remain unchecked until task-specific acceptance evidence exists. This is a source-only review; no browser or hardware claims are made.

| Task ID | Source or evidence inspected | Reconciliation outcome |
| --- | --- | --- |
| 4A.1 | graph.js; navigation.js | SOURCE FOUND; exhaustive edge inventory not produced |
| 4A.2 | navigation.js; existing navigation checks reported in ICC-System commit cc2be9d | PARTIAL EVIDENCE; full live control matrix not run |
| 4B.1 | map/camera.js; runtime/pad.js | PARTIAL EVIDENCE; no complete object correspondence table |
| 4B.2 | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; 108 sampled transitions, no full element acceptance |
| 4D.1 | Deployment/tests/test_transition_handoff_fixes.mjs; historical transition report | PARTIAL EVIDENCE; no current complete matrix execution |
| 4D.2 | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; no final pedagogical and before/after review |
| Transferred 1B | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; Feelings transitions sampled, angles and defect matrix incomplete |
| Transferred 1C | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; other views sampled, OBS not established |
| Transferred 1D | map/camera.js; runtime/pad.js | PARTIAL EVIDENCE; axis tip mapping present, complete anchor table absent |
| Transferred 2A | map/camera.js | REVIEW REQUIRED; pointer removal scope not demonstrated |
| Transferred 2B | map/camera.js | REVIEW REQUIRED; no confirmed removal of decorative leader strokes |
| Transferred 2C | Job 4 Transition Evidence.md | REVIEW REQUIRED; no focused pointer regression evidence |
| Transferred 3A | map/camera.js: PAD tip growth; test_transition_handoff_fixes.mjs | IMPLEMENTED IN PART; continuous identity of all PAD elements unverified |
| Transferred 3B | map/camera.js; runtime/pad.js | REVIEW REQUIRED; moving endpoint attachment not demonstrated |
| Transferred 3C | runtime/pad.js; map/camera.js | REVIEW REQUIRED; Feelings label path not accepted |
| Transferred 3D | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; reverse sampled, complete reverse contract unverified |
| Transferred 4A | runtime/pad.js | REVIEW REQUIRED; inversion reproduction angles not recorded |
| Transferred 4B | runtime/pad.js: affectCompassFrame rightVec | IMPLEMENTATION PRESENT; orientation sweep not run |
| Transferred 4C | Job 4 Transition Evidence.md | REVIEW REQUIRED; PAD variants/OBS acceptance missing |
| Transferred 5A | Job 4 Transition Evidence.md | REVIEW REQUIRED; Behaviours-specific midpoint reproduction not isolated |
| Transferred 5B | map/camera.js; historical branch-fold repair | PARTIAL EVIDENCE; general midpoint repair, Behaviours-specific pass unverified |
| Transferred 5C | Job 4 Transition Evidence.md | REVIEW REQUIRED; interruption/reverse test matrix missing |
| Transferred 6A | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; historical local microbenchmark and visual baseline |
| Transferred 6B | map/camera.js: occupancy; historical point-rotation optimisation | IMPLEMENTATION PRESENT; specific scoped benefit needs confirmation |
| Transferred 6C | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; microbenchmark not complete before/after visual parity |
| Transferred 6D | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; older desktop/OBS explicitly not measured |
| Transferred 7A | Deployment/tests/test_transition_handoff_fixes.mjs | TEST EXISTS; not executed in this reconciliation |
| Transferred 7B | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; 108 sampled, incomplete rotations/interruption/reduced motion |
| Transferred 7C | Job 4 Transition Evidence.md | PARTIAL EVIDENCE; historical exceptions documented, final release readiness open |

### Pinned source files inspected

| File in ICC-System | Blob SHA |
| --- | --- |
| `Projects/Study Guide/Resources/triangle/components/model/graph.js` | `4eefe0a0d72c23aa3d8eb80bca46c7d247721e24` |
| `Projects/Study Guide/Resources/triangle/components/runtime/navigation.js` | `8c89cd15e04f8ad2dffeee731e7c488ecd345f15` |
| `Projects/Study Guide/Resources/triangle/components/map/camera.js` | `6148ca5ed1c7c376edd3eb20e625ff3277b75a8b` |
| `Projects/Study Guide/Resources/triangle/components/runtime/pad.js` | `08fde4b56e656f5e9b51468338a732da898c1603` |
| `Projects/Study Guide/Resources/triangle/components/runtime/animation.js` | `37ed87c76b783723aba0c95c0014eaf33e9cc182` |
| `Projects/Study Guide/Deployment/tests/test_transition_handoff_fixes.mjs` | `8bc368a65434ba5d72ed78cb6c81a825ad3f3022` |
| `Projects/Study Guide/Job 4 Transition Evidence.md` | `c3f4b3fa1fcb2d5ac3bbd560b98c916656a3b172` |

### Next execution order

1. Generate a machine-checkable directed-edge inventory from the actual graph and input handlers, including invalid actions and ring wrap.
2. Execute existing focused tests on a pinned source checkout and attach command/output; do not infer success from test files.
3. Reproduce pointer lines, Feelings identity/labels/endpoints, heartbeat orientation and Behaviours midpoint; credit already-working repairs after actual checks.
4. Complete element and intermediate-frame matrices, full regression, pedagogy review and proportionate performance comparison.
5. Mark each of the 29 checkboxes only with exact acceptance evidence, then record the integrated SHA and hand off to shared release.

## Phase 2 graph-derived inventory (2026-12-29)

**Method:** Parsed the `data` object from the current `ICC-System/Projects/Study Guide/Resources/triangle/components/model/graph.js` blob `4eefe0a0d72c23aa3d8eb80bca46c7d247721e24`. Enumerated each authored containment child once in each direction. This is a **static topology count**, not a browser navigation pass, and not a complete valid-input matrix.

| Static category | Unique pairs | Directed candidates | Qualification |
| --- | ---: | ---: | --- |
| Graph-space parent/child (`data[child]` exists) | 12 | 24 | Enter/back are implemented by navigation route; current browser execution not checked |
| Terminal children (`data[child]` absent) | 27 | 54 | Includes Ought Be/Do/Reason, whose native-group semantics differ from ordinary leaf dives |
| **Graph-derived total** | **39** | **78** | Not a full count of valid runtime actions |

**Graph spaces:** `root`, `Thoughts`, `Feelings`, `Behaviours`, `Ought`, `Is`, `Want`, `Valence`, `Dominance`, `Arousal`, `Intentional`, `Habitual`, `Reactive`.

**Additional actions excluded from the 78:** Discrepancy relation dive/back, Ought native detail selection, special detail records, regular/full-map mode handoffs, lateral jumps between graph spaces, rotations, ring wrap, invalid actions and repeated/interrupting input. Historical 108 recorded transitions are a different test inventory and must not be compared numerically to 78 as if their scope matched.

**Navigation source inspection:** `runtime/navigation.js` blob `8c89cd15e04f8ad2dffeee731e7c488ecd345f15` defines `navigationRoute` (lowest common ancestor routing), `stepTo` and `completeNavigation`, `afterMotion` (latest queued deliberate action), `visualBack`, `select`, and `selectRelation`. These are implementation evidence only. The keyboard handler itself, including Ctrl+Alt+W/A/S/D and ring wrap, has **not yet been traced to its owning file or executed**. No pass is claimed for 4A.2.

**Element mapping source inspection:** `map/camera.js` blob `6148ca5ed1c7c376edd3eb20e625ff3277b75a8b` includes PAD child growth from axis tips and regular/full-map handoff code; `runtime/pad.js` blob `08fde4b56e656f5e9b51468338a732da898c1603` includes projected axis frames and ECG transverse orientation. These are partial implementation anchors, **not** a completed edge × element identity table. Full 4B.1/4B.2 acceptance remains open.

**Next required evidence:** identify the actual keyboard event owner and test every shortcut and wrap boundary; enumerate detail and mode edges from live eligibility; construct the element identity table with intermediate and reverse frames; run tests on the pinned integrated revision.

## Phase 2 keyboard contract and semantic mapping audit (2026-12-29)

**Keyboard owner found:** `ICC-System/Projects/Study Guide/Resources/triangle/components/runtime/input.js`, blob `93b6fae7dda9ebd5ef0ec6fb284bdbd985dd2224`. Static source audit, not an executed browser test.

| Input | Source contract | Status |
| --- | --- | --- |
| Up / Ctrl+Alt+W | Activate focused eligible choice, or first choice when no focus | CODE CONFIRMED; runtime untested |
| Down / Ctrl+Alt+S | `triangleKeyBack()` → `stageParent()` | CODE CONFIRMED; runtime untested |
| Left / Right | Traverse authored ordered perimeter, including visible relationship labels | CODE CONFIRMED; runtime untested |
| Ctrl+Alt+A / Ctrl+Alt+D | Same lateral keys but skip choices without `depth` eligibility | CODE CONFIRMED; runtime untested; **not equivalent** to plain Left/Right |
| Ring wrap | `(currentIndex + step + choices.length) % choices.length` with eligible-choice scan | CODE CONFIRMED; root and Behaviours actual visual rings untested |
| Space | Toggle regular/full map and queue identity restoration | CODE CONFIRMED; runtime untested |
| H | Home | CODE CONFIRMED; runtime untested |
| Held/rapid input | Repeated Space/Home ignored; while busy non-repeat input deferred via `afterMotion`; latest command wins | CODE CONFIRMED; no browser interruption test |
| Input exclusion | Modified non-shortcut keys, dialogs, study mode, settings, editable fields and companion excluded | CODE CONFIRMED; accessibility/browser test pending |

**Ordering:** `triangleGraphFocusOrder(space)` starts with the authored closing relationship, then alternates child nodes and authored relationships; it appends any remaining authored relationships. It does **not** infer every pairwise edge. The full-map keyboard list filters real visible/activatable SVG targets and uses the same authored order. Hence the 78 static parent/child movements do not enumerate every keyboard choice or interaction state.

**Special-state mapping:** `triangleKeyChoices()` handles (a) full-map nodes, relations and portals, (b) native Ought presentation groups and their detail IDs, (c) active detail/anchor children, (d) ordinary node and visible relation choices. `navigation.js` treats Discrepancy in Thoughts as a relation dive, terminal graph leaves as leaf dives, and Ought native groups as non-leaf selections. These require separate transition and element correspondence rows rather than a fabricated one-to-one graph-edge mapping.

**Element correspondence currently grounded in code:** graph-space containment uses `stepTo` with outer/inner camera and semantic-space transition identity; leaf dive uses `beginLeafDive`; Discrepancy uses a relation tile or camera origin anchor; regular/full map uses camera handoff, shared occupancy and PAD tip projection; PAD/heartbeat uses oriented axis geometry. This identifies mapping *families*, not every individual line, marker, vertex and label. For 4B.1, the missing deliverable is a frame-derived table per directed edge with stable semantic IDs, anchors, reverse paths and entrances/exits.

**Acceptance limitation:** The actual renderer has not been launched in this audit. No keyboard keypresses, screenshots, 108-transition replay, frame-by-frame visual mapping or OBS observations were performed. Accordingly 4A.1, 4A.2, 4B.1 and 4B.2 remain open; a static code audit cannot establish full Phase 2 completion.

## Phase 2 expanded static inventory and executable source assertions

**Scope and status:** This section exhaustively lists authored **graph containment/terminal pairs** and **within-space authored relationships** from the inspected graph blob. It does **not** enumerate runtime-only detail records, map targets, all keyboard state combinations, or per-frame geometry. All rows are **STATIC ONLY**, not verified browser transitions. A relationship is not a containment edge. Special Ought groups are not ordinary terminal dives.

### Authored containment and terminal pairs (39 pairs; 78 directional candidates)

| Parent space | Child ID | Topology | Runtime qualification | Browser result |
| --- | --- | --- | --- | --- |
| `root` | `Thoughts` | containment | standard candidate | STATIC ONLY |
| `root` | `Feelings` | containment | standard candidate | STATIC ONLY |
| `root` | `Behaviours` | containment | standard candidate | STATIC ONLY |
| `Thoughts` | `Ought` | containment | standard candidate | STATIC ONLY |
| `Thoughts` | `Is` | containment | standard candidate | STATIC ONLY |
| `Thoughts` | `Want` | containment | standard candidate | STATIC ONLY |
| `Feelings` | `Valence` | containment | standard candidate | STATIC ONLY |
| `Feelings` | `Dominance` | containment | standard candidate | STATIC ONLY |
| `Feelings` | `Arousal` | containment | standard candidate | STATIC ONLY |
| `Behaviours` | `Intentional` | containment | standard candidate | STATIC ONLY |
| `Behaviours` | `Habitual` | containment | standard candidate | STATIC ONLY |
| `Behaviours` | `Reactive` | containment | standard candidate | STATIC ONLY |
| `Ought` | `Be` | terminal | native group / special | STATIC ONLY |
| `Ought` | `Do` | terminal | native group / special | STATIC ONLY |
| `Ought` | `Reason` | terminal | native group / special | STATIC ONLY |
| `Is` | `Actuality` | terminal | standard candidate | STATIC ONLY |
| `Is` | `Possibility` | terminal | standard candidate | STATIC ONLY |
| `Is` | `Necessity` | terminal | standard candidate | STATIC ONLY |
| `Want` | `Desire` | terminal | standard candidate | STATIC ONLY |
| `Want` | `Goal` | terminal | standard candidate | STATIC ONLY |
| `Want` | `Value` | terminal | standard candidate | STATIC ONLY |
| `Valence` | `Pleasant` | terminal | standard candidate | STATIC ONLY |
| `Valence` | `Unpleasant` | terminal | standard candidate | STATIC ONLY |
| `Valence` | `Neutral` | terminal | standard candidate | STATIC ONLY |
| `Dominance` | `Self` | terminal | standard candidate | STATIC ONLY |
| `Dominance` | `Situation` | terminal | standard candidate | STATIC ONLY |
| `Dominance` | `Others` | terminal | standard candidate | STATIC ONLY |
| `Arousal` | `Neural` | terminal | standard candidate | STATIC ONLY |
| `Arousal` | `Bodily` | terminal | standard candidate | STATIC ONLY |
| `Arousal` | `Felt` | terminal | standard candidate | STATIC ONLY |
| `Intentional` | `Choice` | terminal | standard candidate | STATIC ONLY |
| `Intentional` | `Planning` | terminal | standard candidate | STATIC ONLY |
| `Intentional` | `Execution` | terminal | standard candidate | STATIC ONLY |
| `Habitual` | `Context` | terminal | standard candidate | STATIC ONLY |
| `Habitual` | `Repetition` | terminal | standard candidate | STATIC ONLY |
| `Habitual` | `Automaticity` | terminal | standard candidate | STATIC ONLY |
| `Reactive` | `Orienting` | terminal | standard candidate | STATIC ONLY |
| `Reactive` | `Approach` | terminal | standard candidate | STATIC ONLY |
| `Reactive` | `Defence` | terminal | standard candidate | STATIC ONLY |

### Authored within-space semantic relationships (39 relations)

| Space | Relationship | Endpoint A | Endpoint B | Selection semantics |
| --- | --- | --- | --- | --- |
| `root` | `Appraisal` | `Thoughts` | `Feelings` | relation selection; geometry/visibility dependent |
| `root` | `Affective feedback` | `Feelings` | `Behaviours` | relation selection; geometry/visibility dependent |
| `root` | `Direction` | `Behaviours` | `Thoughts` | relation selection; geometry/visibility dependent |
| `Thoughts` | `Discrepancy` | `Ought` | `Is` | special relation dive |
| `Thoughts` | `Unfulfilled desire` | `Is` | `Want` | relation selection; geometry/visibility dependent |
| `Thoughts` | `Tension` | `Want` | `Ought` | relation selection; geometry/visibility dependent |
| `Feelings` | `Affective agency` | `Valence` | `Dominance` | relation selection; geometry/visibility dependent |
| `Feelings` | `Activated agency` | `Dominance` | `Arousal` | relation selection; geometry/visibility dependent |
| `Feelings` | `Affective activation` | `Arousal` | `Valence` | relation selection; geometry/visibility dependent |
| `Behaviours` | `Readjustment` | `Intentional` | `Habitual` | relation selection; geometry/visibility dependent |
| `Behaviours` | `Automatic responding` | `Habitual` | `Reactive` | relation selection; geometry/visibility dependent |
| `Behaviours` | `Modulation` | `Reactive` | `Intentional` | relation selection; geometry/visibility dependent |
| `Ought` | `Normative agency` | `Be` | `Do` | relation selection; geometry/visibility dependent |
| `Ought` | `Justification` | `Do` | `Reason` | relation selection; geometry/visibility dependent |
| `Ought` | `Grounding` | `Reason` | `Be` | relation selection; geometry/visibility dependent |
| `Is` | `Contingency` | `Actuality` | `Possibility` | relation selection; geometry/visibility dependent |
| `Is` | `Constraint` | `Possibility` | `Necessity` | relation selection; geometry/visibility dependent |
| `Is` | `Necessary truth` | `Necessity` | `Actuality` | relation selection; geometry/visibility dependent |
| `Want` | `Goal formation` | `Desire` | `Goal` | relation selection; geometry/visibility dependent |
| `Want` | `Self-concordance` | `Goal` | `Value` | relation selection; geometry/visibility dependent |
| `Want` | `Preference` | `Value` | `Desire` | relation selection; geometry/visibility dependent |
| `Valence` | `Ambivalence` | `Pleasant` | `Unpleasant` | relation selection; geometry/visibility dependent |
| `Valence` | `Negative contrast` | `Unpleasant` | `Neutral` | relation selection; geometry/visibility dependent |
| `Valence` | `Positive contrast` | `Neutral` | `Pleasant` | relation selection; geometry/visibility dependent |
| `Dominance` | `Mastery` | `Self` | `Situation` | relation selection; geometry/visibility dependent |
| `Dominance` | `Influence` | `Situation` | `Others` | relation selection; geometry/visibility dependent |
| `Dominance` | `Interpersonal agency` | `Others` | `Self` | relation selection; geometry/visibility dependent |
| `Arousal` | `Autonomic regulation` | `Neural` | `Bodily` | relation selection; geometry/visibility dependent |
| `Arousal` | `Interoception` | `Bodily` | `Felt` | relation selection; geometry/visibility dependent |
| `Arousal` | `Conscious activation` | `Felt` | `Neural` | relation selection; geometry/visibility dependent |
| `Intentional` | `Strategizing` | `Choice` | `Planning` | relation selection; geometry/visibility dependent |
| `Intentional` | `Implementation` | `Planning` | `Execution` | relation selection; geometry/visibility dependent |
| `Intentional` | `Volition` | `Execution` | `Choice` | relation selection; geometry/visibility dependent |
| `Habitual` | `Consistent practice` | `Context` | `Repetition` | relation selection; geometry/visibility dependent |
| `Habitual` | `Habit formation` | `Repetition` | `Automaticity` | relation selection; geometry/visibility dependent |
| `Habitual` | `Triggering` | `Automaticity` | `Context` | relation selection; geometry/visibility dependent |
| `Reactive` | `Opportunity recognition` | `Orienting` | `Approach` | relation selection; geometry/visibility dependent |
| `Reactive` | `Competition` | `Approach` | `Defence` | relation selection; geometry/visibility dependent |
| `Reactive` | `Threat detection` | `Defence` | `Orienting` | relation selection; geometry/visibility dependent |

### Source-level assertions executed in connector analysis

The following 9 assertions were evaluated against the **fetched UTF-8 source strings** in a JavaScript execution environment; 9 passed, 0 failed. These are *source-presence assertions*, not Node/browser regression tests and not proof of correct runtime outcomes.

- PASS: shortcut dispatch
- PASS: modifiers guard
- PASS: wraparound index
- PASS: depth-only skip
- PASS: map eligibility
- PASS: Ought special selection
- PASS: relation dive
- PASS: deferred busy input
- PASS: LCA route

**Pinned blobs:** graph `4eefe0a0d72c23aa3d8eb80bca46c7d247721e24`; input `93b6fae7dda9ebd5ef0ec6fb284bdbd985dd2224`; navigation `8c89cd15e04f8ad2dffeee731e7c488ecd345f15`.

**Unclosed Phase 2 gates:** runtime detail registry and map eligibility inventory; actual keypresses and wrap cycles in a browser; real intermediate/reverse frames for every element, label and semantic axis. No test runner/browser is exposed by the connected GitHub file interface; the local working container has no network route to clone GitHub. These gates remain open rather than being falsely counted as passes.

## Phase 2 final static qualification and execution boundary

An additional eight source-presence assertions passed against `runtime/input.js` blob `93b6fae7dda9ebd5ef0ec6fb284bdbd985dd2224`: authored focus order; full-map portal activation; native Ought group enumeration; detail registry traversal; visible-node eligibility; visible-relationship eligibility; Back dispatch; and focus restoration. Together with the prior nine, **17/17 static source assertions passed**. These checks are deliberately not represented as browser tests.

**Execution attempt:** The connected browser tool was attempted but returned: “Browser access requires the originating browser context. Open ChatGPT in the browser with the connected extension and try again.” The local runtime has Chromium installed but no checked-out ICC-System repository and no connector-to-container file bridge. Consequently a meaningful browser test against the current authored Triangle is unavailable in this session. A blank Chromium smoke test would not verify Job 4 and was not substituted.

**Phase 2 disposition:** **BLOCKED ON RUNTIME ACCESS, NOT DONE.** Static authored graph and keyboard navigation contracts have been recorded, but real input acceptance and exhaustive per-element intermediate-frame correspondence cannot be certified from source text alone. To close Phase 2, open ChatGPT in the connected browser-extension context with the Study Guide Triangle live page, or supply a mounted source checkout/test artefact. Then execute real keypress and reverse/wrap tests, capture frames, record exact SHA and check every element mapping. This is an execution dependency, not permission to advance to Phase 3.

## Phase 2 executable regression added

New tracked test: [`Deployment/tests/test_job4_navigation_contract.mjs`](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_job4_navigation_contract.mjs), introduced on ICC-System main in commit [`43e49044d87b8b16a09304269076114a5fc9ca99`](https://github.com/thytabakman-jpg/ICC-System/commit/43e49044d87b8b16a09304269076114a5fc9ca99).

The test uses Node's `vm` to execute the **actual authored graph**, `triangleGraphFocusOrder` and `navigationRoute` from the repository. It asserts 13 graph spaces, 39 parent/child pairs, 39 relationships, ordered focus across all 13 spaces, and all 169 ordered routes between graph spaces, plus source contracts for shortcuts, cyclic focus, depth-only eligibility, input deferral, Ought groups, detail children and Discrepancy. This is a real executable test artifact, **not an executed passing result**.

**Run from repository root:** `node "Projects/Study Guide/Deployment/tests/test_job4_navigation_contract.mjs"`. Record actual output, exit status and the tested commit SHA before crediting acceptance. The test does not simulate DOM focus or render intermediate animation frames; actual browser and element mapping gates remain open.

## Phase 2 actual JavaScript execution result (2026-12-29)

**PASS, executed in the connected V8 JavaScript runtime:** fetched the exact `ICC-System` source blobs and evaluated the actual `triangleGraphFocusOrder` and `navigationRoute` function bodies, using the authored `data` graph. Assertions passed for 13 spaces, 39 unique parent/child pairs (12 space containment and 27 terminal), 39 within-space relationships with valid endpoints, 13 authored focus orders, **169 ordered routes** between graph spaces and **432 individual route steps** with correct adjacency and destinations. Nine additional keyboard/selection source-contract assertions passed. No failing assertion was observed in this run.

**Tested source blobs:** graph `4eefe0a0d72c23aa3d8eb80bca46c7d247721e24`; input `93b6fae7dda9ebd5ef0ec6fb284bdbd985dd2224`; navigation `8c89cd15e04f8ad2dffeee731e7c488ecd345f15`. This was an actual JavaScript execution of the fetched function bodies, **not** an execution of the committed Node test file and **not** a browser session. The committed Node test remains available for reproducible local CI runs.

**Acceptance boundary:** graph routing and focus ordering now have passing execution evidence. Browser keyboard delivery, native Ought/detail activation, map eligibility, rapid interruptions and stable semantic geometry at start/mid/end frames remain untested. Therefore Phase 2's full 4A.2/4B.1/4B.2 gates remain OPEN; the phase is not certified complete.

## Phase 2 implemented navigation repairs

Two source repairs have been committed to `ICC-System/main`:

1. [`fffbdab7742c1fc75428c025bb5b90c7badca9c6`](https://github.com/thytabakman-jpg/ICC-System/commit/fffbdab7742c1fc75428c025bb5b90c7badca9c6): Ctrl+Alt+W/A/S/D now resolves physical `KeyboardEvent.code` when available, avoiding altered printable `event.key` under Ctrl+Alt on some keyboard layouts. Existing character fallback remains.
2. [`5bc0da61a3617dfc47226ad5b4a4a15be6d40b7e`](https://github.com/thytabakman-jpg/ICC-System/commit/5bc0da61a3617dfc47226ad5b4a4a15be6d40b7e): while a motion is busy, held arrow/alternate directional key repeats now update the latest deferred command instead of being discarded. Space/Home repeats remain suppressed; `afterMotion` retains latest-command-wins semantics.

The [navigation contract test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_job4_navigation_contract.mjs) has corresponding source guards, committed as `62bcd3579228bd95948eeb896612655e851fab0e` and `b01180a82160cf1eeeb4bff14d0406572d05bd5f`. These are **implemented repairs**, but not independently verified in the actual browser. No claim of animation parity or Phase 2 acceptance is made.

## Phase 2 keyboard handler execution (2026-12-29)

**PASS: eight behavioural cases** executed by evaluating the actual `triangleKeyboard` and `runStageKey` function bodies extracted from `runtime/input.js` blob `07ccc46a260d4f6c7c7d0ba359c6aeabbb3815d9` with a mocked stage environment and authored-choice fixture. Observed: initial Left selects last choice; Right wraps last-to-first; ordinary Right traverses a relationship; Ctrl+Alt+D and Ctrl+Alt+A skip a non-depth relationship in opposite directions; Ctrl+Alt+W activates the focused node even when `event.key` is a non-letter and `event.code` is `KeyW`; Ctrl+Alt+S invokes Back; held ArrowRight during a busy transition dispatches to the deferred-command path. No assertion failed.

**Limitations:** These are real handler executions with mocked DOM/stage state, not browser event dispatch, OBS keyboard forwarding, canvas rendering, or full graph/element correspondence. The mock's deferred callback executes immediately, so it does not verify animation timing or asynchronous command replacement. **Phase 2 remains open** pending rendered input and frame acceptance; do not count this as a complete 4A.2 or 4B.2 pass.

## Phase 2 held-key route preservation repair

**Defect identified:** the held-key repair introduced a route-interruption hazard: `afterMotion` cleared `pending` on every repeat while a transition was active. A held direction could discard intermediate steps of a multi-step route. **Source repair committed to ICC-System main:** [navigation `bf03209e`](https://github.com/thytabakman-jpg/ICC-System/commit/bf03209e11b71ead3509706493c61cd5fffaf4dd) adds `preserveRoute` for deferred commands; [input `e9303178`](https://github.com/thytabakman-jpg/ICC-System/commit/e93031784033996918746fefdd83c57cec8b572c) passes that option only for repeat events. A fresh command still clears stale route state. [Regression guard `4b09dc86`](https://github.com/thytabakman-jpg/ICC-System/commit/4b09dc86a213520414bd60f482e2e33b94eb063d) updates the test.

**Executed JavaScript behaviour test PASS (2 cases):** using the actual `clearPendingTriangleRoute` and `afterMotion` functions from navigation blob `aac79cae3e5bdd05e801849ba10184ed3018e7c8`, simulated a busy transition with two pending route steps and destination selection. A repeat preserved both steps and destination; a subsequent fresh command cleared the stale steps and destination. This is a real function execution with mocked scheduling, **not browser rendering**.

## Phase 3 visual repairs (started 2026-12-29)

**Branch-fold semantic-label opacity repair:** [ICC-System commit `c6d854bd5f635b55897290f38727a2f9230fde47`](https://github.com/thytabakman-jpg/ICC-System/commit/c6d854bd5f635b55897290f38727a2f9230fde47) changes `Resources/triangle/components/map/camera.js` so `mapBranchFoldFrame` no longer forces every text/glyph's opacity to `1` on ordinary frames. It preserves each element's authored opacity, suppressing visibility only at a mathematically edge-on frame where inverse-label compensation cannot be computed. The previous unconditional `mapFoldStyle(el,'opacity',labelFrameStable?1:0)` could brighten subdued labels during the fold. This is a source-level repair; no before/after browser capture or rendered visual acceptance is claimed. Phase 2's unfinished browser gates remain explicitly open while Phase 3 proceeds by owner direction.

## Phase 3 Feelings Compass handoff clipping repair

**Source repair:** [ICC-System commit `a0eace7561e9be7604db4f5d64a9deaa076b48dd`](https://github.com/thytabakman-jpg/ICC-System/commit/a0eace7561e9be7604db4f5d64a9deaa076b48dd) enlarges the transparent handoff paint bounds in `map/camera.js` `mapAffectHandoff` from `Math.max(5,f.length*.20)` to `Math.max(5,f.length*.65)`. The handoff painter draws transverse/off-axis Compass artwork, not only the axis endpoints; the former endpoint-only margin risked clipping heartbeat, rings or vine at oblique projected poses. This is a targeted, reversible source change; no captured frames establish a visual pass. Verify at oblique poses, in both handoff directions, and compare rendering cost because a larger offscreen surface can be more expensive. **Phase 3 remains in progress.**

## Phase 3 geometry regression and execution

Added [`Deployment/tests/test_job4_phase3_geometry.mjs`](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_job4_phase3_geometry.mjs) in [commit `91b090e8`](https://github.com/thytabakman-jpg/ICC-System/commit/91b090e8fc6ea17111c76557ff3aaaa06c17936e). The Node test checks three named geometry families at seven frames each, finite positions, exact endpoints, noncollapsed first edges, mirrored midpoint and the label-opacity and handoff-margin source guards.

**Executed JavaScript function check PASS:** evaluated the actual `mapAssemblyFrame` from `map/camera.js` blob `d6e1907050e19085a7daa9a391088e086e0103f0` with the same three geometry families × seven frames = **21 geometry frames**. Finite geometry, noncollapsed first edges, exact endpoints and visual-source guards passed. This execution did **not** run the committed Node file or use a browser. Behaviours in-browser midpoint, pointer cleanup and all rendered visual parity remain OPEN; Phase 3 is not complete.

## Phase 3 visible choreography priority

Owner requested prioritising noticeable improvements rather than only subtle defects. [ICC-System commit `fb8915c3`](https://github.com/thytabakman-jpg/ICC-System/commit/fb8915c3908f4f4637dba9c759b6443f6e2a7cbe) adjusts `foldChildPreviews` so child outlines stay visible through 82% of the fold instead of beginning their fade at 65%. The named preview geometry still reaches its target at 80%; the remaining 18% crossfade now follows that arrival rather than preceding it. This is a source-level choreography improvement, not yet a rendered comparison. Check overlap/brightness and reverse motion before accepting visual parity.

## Phase 3 performance and glitch acceptance gate

The owner explicitly requires **no increase in rendering cost or animation glitches** for the identity-preserving transformation architecture. [Job 4 specification commit `ddc847b5`](https://github.com/thytabakman-jpg/Personal-Tools/commit/ddc847b5c45428363aa04820ca8aa0dfa306c9cf) adds a mandatory Behaviours-first pilot, equivalent before/after frame pacing and allocation comparison where accessible, visual identity correspondence, reverse/rapid/interrupted/reduced-motion checks, and an optimise-or-revert rule on material regressions. **Status: OPEN.** No benchmark or browser acceptance has yet established parity; prior geometry tests do not satisfy this gate.

## Phase 3 child-outline identity timing correction

[ICC-System commit `0f9fa627`](https://github.com/thytabakman-jpg/ICC-System/commit/0f9fa627c45ea765581e55a83c795e1be16badf8) changes the ordinary named child-outline preview to use the shared `q=motionSmooth(u/.8)` geometry clock rather than raw `u`. The preview now reaches its named destination corners at 80% of the handoff and remains fully visible until 82%, avoiding the previous geometry/fade mismatch. Source-level check **PASS** at eight sampled times (0, .2, .4, .6, .8, .82, .9, 1): destination reached at .8 and fade begins at .82. **Not browser-rendered; no frame pacing or glitch comparison.** The complete identity-preserving Canvas-to-map architecture and no-regression acceptance gate remain OPEN.

## 2026-12-29 deployment readiness and exhaustive transformation plan

- **Plan expanded:** [Job 4 spec commit `f9464081`](https://github.com/thytabakman-jpg/Personal-Tools/commit/f94640816f2972a0a4c829d054d2fa19eb8272ab) defines continuous identity-preserving transformations for **all valid directed runtime transitions**, with distinct renderer families, special Thoughts/Feelings/Behaviours views, reverse/wraparound/interruption/reduced-motion coverage, and a Behaviours-first pilot. The performance and no-new-glitches acceptance gate remains OPEN.
- **Qualification wiring:** [ICC-System commit `57b1a66b`](https://github.com/thytabakman-jpg/ICC-System/commit/57b1a66bac1355e31211064a76830df28fde0ee8) adds `test_job4_phase3_geometry.mjs` to the existing `study-guide-main-qualification.yml` focused test list. This workflow is manual-only, self-hosted Windows, build/test-only, and **does not publish**.
- **Current evidence:** GitHub combined commit statuses for `57b1a66b`: **none reported**. Push-triggered workflow runs for that commit: **none reported**. No qualification run was dispatched. The Study Guide Deployment README identifies `main` as canonical source and says its historical recovery-branch route is not a verified `main` publication path. The live ChatGPT Sites revision and deployed visuals are **not verified**.
- **Release assessment:** Source changes are committed on `main`, and the additional regression is wired for the next qualification, but **deployment readiness is conditional**, not a pass: run free authorized qualification, reconcile exact build and live release pointer, use shared release process to publish, then verify live rendering. No paid/limited runner was used. Do not conflate release of the existing modest improvements with completion of the continuous-morph architecture.

## Runtime directed-edge inventory

| Source state/level | Destination state/level | Action/key | Reverse edge | Valid/invalid rationale | Expected state and visual transition | Observed state | Source SHA | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Derive the complete edge list from the actual [graph](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/components/model/graph.js) and [navigation](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/components/runtime/navigation.js). Include direct selection, depth, rotation, wraparound, invalid actions, rapid input, reverse and interruptions where applicable. Record the enumerated total, passed, failed and untested counts. Do not extrapolate from 108 historical samples.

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

If native [Pedagogy](../Reasoning/Tools/pedagogy.py) `review_task` is run, record exact `basis`, `kind`, `full`, supplied evidence, coverage, results, missing evidence, changes and rerun. Otherwise label the assessment **manual/editorial**. Neither a native result nor static code review establishes actual rendered choreography or learner comprehension.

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
**Publication/live readback:** Not a Job 4 acceptance requirement; record only if independently verified by [shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md).

For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. Preserve existing source paths and historical links; do not copy private implementation source or private user data into this public register.
