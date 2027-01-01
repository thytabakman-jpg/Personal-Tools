# Job 5: Interactive visual library

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Starting Point

### Start here

**Learning and technical outcome:** A learner or editor can locate each real Triangle object, distinguish an interactive scene from a static illustration, explore the correct concepts and relationships using faithful source-linked controls, and inspect actual transitions without mistaking experimental edits for accepted production behaviour.

| Phase | Task | Result |
| --- | --- | --- |
| 5A–5B | Inventory and classify | Actual objects, types, source revisions, state/dependency contracts |
| 5C–5D | Catalogue and previews | Discoverable, correctly labelled entries and source-faithful previews |
| 5E–5F | Shared runtime and compatibility | Single adapter/renderer contract, verified behaviour and library regressions |
| 5G | Performance | Practical before/after improvement with equivalent rendering |
| 5H | Completion | Reconciled evidence, documentation and release handoff |
| 5I | Transition inspector | Real source-linked playback, seek, frame step and Original/Modified comparison |
| 5K–5L | Card statuses and backend interaction | ChatGPT can read the owner's existing card choices while the owner continues using the Library |

**Authoritative tracker:** Eleven checkboxes, **5A–5I and 5K–5L**, below. [Job 5 Evidence](../../docs/Job%205%20Evidence%20v1.md) is the evidence register, not a second task list. Existing features and four previously reported Triangle tabs are **unverified until inspected**, not automatically absent or accepted. Keep checked tasks and their source revisions; never infer implementation from a design document or a published thumbnail.

**Workflow:** For each task, perform **Do**, produce **Deliver**, verify **Complete when**, record actual source SHA, browser/runtime tests, semantic fidelity and limitations in the evidence register, then check the box and commit. Work on independent tasks while resolving missing cross-repository or owner decisions. A static screenshot is never counted as an interactive preview.

**Key links:** [Job 5 Evidence](../../docs/Job%205%20Evidence%20v1.md) · [Extended Context](../Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md) · [Library App](../../docs/Library%20App%20v1.js) · [Library Catalogue](../../docs/Library%20Catalogue%20v1.js) · [Library instructions](../../docs/AGENTS.md) · [Triangle source](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/README.md) · [Job 4 choreography](CLAUDE%20Job%204.md) · [Shared release](../Integration/CLAUDE%20Release.md).

## Operating Instructions

### Owner decision: component-level Triangle Library with multi-tab membership (2026-12-29)

**Supersedes any whole-site iframe interpretation below:** My Drawing Library must **not** embed the full Study Guide or entire Triangle Display PAD as a single item. It must present **individual canonical Triangle components**, each in its own Library card, with the same card-style browsing and search as the other Library artwork. The underlying renderer, geometry, images and animation assets remain authoritative in ICC-System; the Library loads component-scoped views from that source rather than maintaining copies. Keep existing Library content and status data accessible during migration.

**Tabs:** Provide distinct discoverable views for **Terminal Objects**, **Lines & Artwork**, **Ends**, **Transitions**, **Shapes & Layers**, and **Labels & Colours**. Inventory the real source graph, PAD records and renderer first, and refine names or membership only based on real component semantics. A transition card offers playback, pause, slow motion, seek and frame-step; a static component card isolates the selected object/layer. Include every meaningful navigable sub-element, including labels and lines, without presenting an entire website as the card.

**Many-to-many membership is mandatory:** A single canonical component ID may appear in **any number of tabs**. Tab membership is a list of categories attached to one source record, **not** duplicated image or renderer files. A terminal object can appear in Terminal Objects, Ends, Lines & Artwork and Transitions where relevant. Search, status, annotations and editing identity are keyed to that one canonical ID and remain consistent in all views. A source change propagates to all cards referencing the ID and to the production Triangle through documented release/cache mechanics.

**Implementation contract:** Model `componentId -> canonical source reference + renderer adapter + supported initial state + categories[]`; render cards from this single registry; tab filtering operates on `categories.includes(tab)`, not on filename duplication. Reuse the same component-scoped runtime and source assets for every card, with viewport isolation, lazy mounting, keyboard-focus containment and resource limits. Do not expose private code or learner data on the public Library. Before claiming complete, verify one multi-category object is identical in all tabs, retains status and interactions, updates from a single canonical edit, and survives reload/deployment.

**Execution status:** This section is an approved design requirement, **not** a claim that the component-scoped renderer, category registry, transitions or publication have been implemented or verified.

### Owner decision: one authoritative Triangle Display PAD and identical imagery (2026-12-29)

**Binding implementation direction:** The Triangle section in My Drawing Library is **not a collection of standalone SVG cards**. Do not convert its interactive objects into SVG card previews, create a second set of Triangle pictures, or assume an SVG is the canonical image. Instead, embed or load the **existing authoritative Triangle Display PAD** from ICC-System as the Library's Triangle viewing surface. The Library's catalogue/search/navigation selects an object and initial state; the Display PAD renders it.

**One image, one source, two viewing locations:** Every Triangle image, geometric element, label, semantic colour, glow, animation and associated asset must be read from the **same canonical source and asset identity** in the Study Guide/Triangle runtime. A fix to any of these in the authoritative Triangle source must propagate to both the Study Guide and the Library without copying or manually fixing a second image. Use a shared runtime entry point with a stable object ID/state contract and versioned asset URLs or a versioned package; do not fork renderer or artwork files into Personal-Tools. Cache invalidation/version pinning must prevent stale imagery after a release. Do not promise instant updates across separate websites before both have deployed or begun loading the same updated release.

**Concrete integration:** (1) Inspect the existing Triangle Display PAD runtime, its asset resolution and the actual four Library Triangle tabs; distinguish the tabs from SVG artwork elsewhere in the catalogue. (2) Identify a public-safe, read-only embedded entry point or shared package and its canonical owner. (3) Route Library object selection into that entry point via stable IDs and initial state, preserving existing navigation, colours, controls, Canvas geometry and per-object glow. (4) Isolate keyboard focus, sizing and lifecycle so the Library and PAD do not interfere. (5) Add an inspector on the **same** runtime, with reversible seek/frame stepping and Original/Modified versions isolated from production. (6) Verify one changed canonical image/label/geometry asset renders identically in both locations after their respective releases, with version/source SHA and cache checks; verify no duplicate runtime or image source remains.

**Fallback and security:** If a direct cross-site embed is blocked by CSP, frame restrictions, origin rules or private-source access, use an explicitly versioned, publicly safe shared renderer bundle/asset endpoint with a single canonical build and reproducible publishing. Never expose private ICC-System source, credentials or learner data. A static image fallback may be offered only when genuinely necessary and must be clearly identified as non-interactive, never mistaken for the Triangle section's canonical content.

**Acceptance:** The same Triangle object and image identities resolve to the same canonical source revision in both viewers; edits are made once, propagate via documented release/cache mechanics, and produce visual/behavioural parity. Confirm with actual browser frames, keyboard interactions, source revision checks, update propagation and rollback. Job 4 owns changes to the underlying Triangle choreography; Job 5 owns the shared viewing integration. This decision refines tasks 5A–5I without adding checklist items or marking unverified work complete.

**Execution clarification:** Tasks 5A–5E and 5I apply the [single authoritative Display PAD decision](#owner-decision-one-authoritative-triangle-display-pad-and-identical-imagery-2026-12-29). Do not interpret “preview” as recreating a static SVG card. The Library's Triangle viewer loads the actual PAD; separate SVG catalogue entries remain distinct artwork. Every Triangle image and visual element shares its canonical source across both websites, with versioned releases and cache checks.

### Active checklist

- [ ] **5A. Inventory real objects and current tabs**
  - **Do:** Inspect the current Library's four reported Triangle-related tabs and the authoritative ICC-System source. Distinguish actual objects from states, variants, screenshots and duplicates. Record stable IDs, owners, dependency graph, source revisions, controls and existing preview status.
  - **Deliver:** Source-linked object/tab inventory in [Job 5 Evidence](../../docs/Job%205%20Evidence%20v1.md).
  - **Complete when:** Every currently discoverable Triangle object and applicable production source is accounted for; uncertain identities are explicitly marked rather than invented.
- [ ] **5B. Classify renderers and preview capabilities**
  - **Do:** Classify SVG, Canvas, JavaScript, 3D and composites, including their data, security, state, input and revision dependencies. Decide interactive versus labelled static fallback from actual constraints.
  - **Deliver:** Per-object renderer and capability matrix with public/private boundary decisions.
  - **Complete when:** Every inventoried object has a justified preview mode, supported controls and documented limits; no private source or credentials are exposed.
- [ ] **5C. Organise catalogue and tabs**
  - **Do:** Preserve useful existing entries and other Library families. Add or repair stable catalogue IDs, meaningful grouping, source links and search/discovery without multiplying variants as separate canonical objects.
  - **Deliver:** Canonical Library catalogue/tab changes and revision-bound discoverability evidence.
  - **Complete when:** Every intended object is findable in the correct tab; no stale duplicate wins and Feedback, People and All Answers remain intact.
- [ ] **5D. Implement faithful previews**
  - **Do:** Use the authoritative renderer or a verified thin adapter for interactive objects; accurately label any static fallback. Preserve semantics, colours, line/label identity, transparency, per-object glow and supported navigation. Keep preview keyboard focus isolated.
  - **Deliver:** Working source-linked Library previews with observed desktop/mobile behaviour.
  - **Complete when:** Each interactive-labelled preview performs its advertised controls and transitions, and each static-labelled fallback is accurate with explicit limits.
- [ ] **5E. Implement and verify shared renderer/adapter**
  - **Do:** Establish one versioned interface for stable IDs, source revision, state, animation clock, dependencies, initialization, disposal and source-to-preview synchronization. Reuse production code where safe; do not fork a drifting Triangle engine into the public Library. Resolve private/public constraints explicitly.
  - **Deliver:** Implemented adapter/renderer contract, compatibility tests and source-to-preview revision evidence.
  - **Complete when:** Library preview and authoritative source agree for tested transitions, updates propagate by a documented trigger, and no second independent runtime or secret exposure is introduced.
- [ ] **5F. Browser and regression verification**
  - **Do:** Test real browser interaction, key isolation, state reset, resizing, multiple previews, repeated open/close, mobile/desktop, stale source revisions and failure recovery. Compare meaningful intermediate frames against Job 4's element-level contract, not just arrival state. Regression-test existing Library tabs.
  - **Deliver:** Expected/observed browser and source-parity matrix, tests, defects and rechecks.
  - **Complete when:** All advertised interactions and relevant regressions pass with actual renderer evidence; unsupported cases are labelled and unresolved defects remain open.
- [ ] **5G. Resource and performance parity**
  - **Do:** Inspect rendering and lifecycle cost; avoid hidden active renderers, duplicate animation loops, leaked listeners/contexts and unnecessary redraws. Apply justified optimizations and compare before/after visual and interaction behaviour with proportionate measurements or operation counts.
  - **Deliver:** Revision-bound performance comparison and frame/interaction parity evidence.
  - **Complete when:** A meaningful reduction in verified avoidable work is demonstrated without semantic, visual or interaction regression. Owner hardware and OBS are optional observations, not required benchmarks.
- [ ] **5H. Reconcile documentation and handoff**
  - **Do:** Reconcile 5A–5G, 5I and 5K–5L against actual implementation; preserve durable technical links and existing owner decisions. Verify canonical/mirror/catalogue integrity, update evidence and provide exact source revisions, rollback and release instructions.
  - **Deliver:** Verified object counts (interactive/static/limited), source SHAs, regression results, remaining blockers and release handoff in [Job 5 Evidence](../../docs/Job%205%20Evidence%20v1.md).
  - **Complete when:** Every other Job 5 task has a verified disposition, source integration is confirmed and the release process can act without rediscovering the implementation.
- [ ] **5I. Triangle transition inspector and comparison**
  - **Do:** Inventory actual production transitions and implement source-linked transition selection, logical-clock speeds **0.1×/0.25×/0.5×/1×/2×**, pause/resume, restart, deterministic seek/scrub, frame stepping, start/end inspection, per-object geometry and source-revision inspection, and synchronized Original/Modified views. Keep experimental edits isolated from accepted production; separate design defects from rendering cost.
  - **Deliver:** Working Library inspector with baseline SHA, experimental revision, playback/seek tests, comparison frames, lifecycle tests and observed transition coverage.
  - **Complete when:** Actual transitions including Feelings regular/full and reverse demonstrate deterministic controls, source parity, isolated experiments and no resource leaks or regressions. Unsupported transitions are counted and disclosed, not silently passed.


- [ ] **5K. Share existing card status choices with ChatGPT**
  - **Do:** Inspect the Library's existing Looks good, Needs fixing, Delete and other status controls and browser-local persistence. Implement a secure owner-accessible connection that lets ChatGPT read the owner's actual current choices and the exact associated card identity. Preserve existing choices and controls; address migration, multiple browser sessions, updates and unavailable connection states without silently losing data. Avoid treating a Delete status as authorization for permanent source deletion.
  - **Deliver:** Working Library-to-ChatGPT status connection, documented data and access boundaries, and evidence from real status changes and readback.
  - **Complete when:** Marking and changing statuses on distinct cards can be accurately read through the connection, existing saved choices remain intact or are safely migrated, and failures are reported rather than presented as success.
- [ ] **5L. Work in the backend without taking over the owner's screen**
  - **Do:** Make the status-reading workflow accessible to ChatGPT through the backend while the owner continues using the Library. Preserve normal button behaviour and the owner's control of the page; do not require screen takeover for supported operations.
  - **Deliver:** Tested backend interaction route and concise operating documentation.
  - **Complete when:** The owner can continue using the Library while ChatGPT reads a newly changed card status without taking control of the screen, with observed end-to-end evidence and clear limitations.


## Ownership and Authority

### Drawing Library connection: identity, source information and requested changes

Build the connection so ChatGPT can read an exact card's stable identity, category, question and variation where applicable, including the status the owner selected; resolve the canonical SVG, relevant catalogue/mapping records, generated mirrors and known composition consumers from existing authoritative sources. Distinguish unavailable or ambiguous information from verified identity; do not create an independent competing source of truth. Provide a backend route for explicitly requested card changes, preserving concurrent edits and existing choices, using the existing preparation and validation procedures and reporting actual results. Job 1 owns individual People, Feedback and Theory & Concepts card identity and content; Job 2 owns Combined People and All Answers composition identity, source slots and design. The shared release process owns publication and live verification. This extends 5K–5L and does not claim the connection is already implemented.

**Acceptance:** Demonstrate identification and source/dependency retrieval for at least one individual card and one composition, including an ambiguous or missing identity case. Demonstrate a requested, reversible change through the supported backend route, canonical and mirror checks, and accurate reporting of source and release status while the owner retains control of the screen. Record exact revisions and actual tests in Job 5 Evidence. Do not equate local preview, source commit or a selected Delete status with a published change or authorization to delete source.

## Verification and Completion

### Completion and handoff

**Close a task** only after its named deliverable and acceptance tests have exact revision-bound evidence; preserve checked boxes. **Close Job 5** only after **11/11** checkboxes and corresponding evidence statuses are DONE, the source-linked object inventory and advertised preview/inspector tests pass, existing Library regressions are clear, and the source integration and shared-release handoff are documented. If unfinished, record verified count/11, remaining IDs, blockers, affected objects and source revisions. A missing owner approval never turns an experimental preview into production.

**Ownership:** Job 4 owns production Triangle choreography and defects. Job 5 owns Library discovery, shared adapter, preview, inspector and resource use. Job 3 consumes integration contracts for native Study Guide work. Dinosaur anatomy is Job 6's separate work. The **shared release process** owns publication and live readback, even if Job 6 coordinates a handoff. No paid or limited Actions allowances without explicit task-specific permission.

### Execution, documentation and handoff

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; retain verified 5A–5I and 5K–5L checkboxes and their evidence; remove only obsolete duplicate queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 6 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. Use authorized free compute; paid or limited allowances require explicit task-specific permission.

[Shared context](../Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md) · [Job 5 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md)

This workstream is activated by the owner's approval of the six-job sequence or an explicit assignment. Follow the autonomous execution and handoff rules above.

**Identity:** The Drawing Library catalogue and authoring/preview experience for interactive Triangle objects. Dinosaur anatomical artwork and the dinosaur catalogue belong to [Job 6](CLAUDE%20Job%206.md); historical 5J references are non-operative.

**Mission:** Make interactive visual objects discoverable and reusable without pretending they are static teaching cards.

**Vision:** One authoritative runtime implementation, discoverable in the library with faithful previews and explicit interaction support.

**Goal:** Inventory and organise the real objects, integrate source-linked interactive previews where feasible, and verify ownership and behaviour.

| Subjob | Deliverable |
|---|---|
| 5A | Inventory actual Triangle objects and dependencies |
| 5B | Classify SVG, Canvas, JavaScript, 3D and composite objects |
| 5C | Organise catalogue and tabs around actual objects |
| 5D | Integrate faithful interactive previews or labelled static previews |
| 5E | Integrate the shared renderer/adapter into the library; no duplicate infrastructure |
| 5F | Verify library functionality and regression safety using shared runtime compatibility evidence |
| 5G | Profile and optimize preview resource usage without visual compromise |
| 5H | Complete documentation, check off verified work and return one consolidated report |

Four Triangle-related library tabs were reported in the earlier inspection; inventory their actual current content and behaviour before adding more. Job 4 owns production Triangle transitions, Job 5 owns library discovery/preview. Completion requires source-linked discoverability, documented preview limitations and verified interaction without a parallel drifting runtime. See [Job 5 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md).


## Navigation

### Relevant links

- **Anatomical SVG work (the separate dinosaur job):** [SVG Repair (private ChatGPT plugin)](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) describes component-level source editing and visual review. Claude may not have access; use the equivalent practices in [Library instructions](../../docs/AGENTS.md). Group bones and landmarks only when supported by source evidence; this is not an automatic anatomy-separation tool.
- **Library:** [live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Library app](../../docs/Library%20App%20v1.js), [catalogue](../../docs/Library%20Catalogue%20v1.js), [drawings](../../docs/Drawings/) and [Library instructions](../../docs/AGENTS.md).
- **Interactive previews and inspector:** [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/README.md), [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md), [shared runtime specification](../Claude%20Extended%20Context/CLAUDE%20Job%203%20Extended%20Context.md#2c-shared-interactive-visual-infrastructure) and [Job 4 transitions](CLAUDE%20Job%204.md).
- **Job 6 dinosaur inventory and checks (cross-reference only):** [drawings](../../docs/Drawings/) and [Library validator](../../docs/Check%20Library%20v1.py). Inspect actual assets and references before diagnosing anatomy.
- **Release:** [the shared release process](../Integration/CLAUDE%20Release.md).

## Verification and Completion

### Autonomous execution and binding acceptance criteria

Assignment of Job 5 authorizes routine in-scope catalogue implementation, testing, repairs and documentation without individual approvals. Existing deployment, private-source, runner and repository permissions remain binding. Do not use paid runner minutes. Escalate only genuine blockers, incompatible requirements or decisions outside the assigned scope; continue independent work where possible.

1. Inventory the four previously reported Triangle-related tabs and the authoritative ICC-System runtime. Enumerate actual objects and dependencies, including existing catalogue entries, stable IDs, renderer type, controls, state, source revision and ownership. Distinguish objects from states and exported variants; do not manufacture duplicate assets.
2. Classify each object and map it to a meaningful catalogue entry. Preserve unrelated library tabs and existing useful entries. Resolve duplicate references without deleting authoritative source assets or unrelated content.
3. Implement faithful previews using the authoritative renderer or a thin, versioned adapter. Preserve geometry, semantic colours, labels, transparency, per-object glow, state and supported interactions. Where a full interactive preview is infeasible, document the concrete technical/security constraint and label the fallback explicitly; never count a screenshot as interactive support. Keep private source and credentials out of public artifacts.
4. Consume the shared source ownership, renderer/adapter and synchronization contract implemented within Job 5. Verify that authoritative updates appear in the actual library preview; repair contract defects without implementing a second bridge. Job 4 owns production animation changes; Job 5 owns catalogue integration.
5. Test actual browser rendering, supported input, focus/keyboard isolation, resizing, mobile/desktop layout, multiple previews, opening/closing/reopening and source revision consistency. Verify supported transitions against Job 4's element-level choreography requirements, not merely destination states. Record expected versus observed results and repair regressions. Check existing Feedback, People and All Answers functionality.
6. Profile preview performance (5G). Measure representative frame times, dropped frames, CPU/render cost and memory where available. Avoid starting a full active renderer for every catalogue thumbnail; use lazy initialization, visibility-aware scheduling, resource reuse, disposal and idle suspension where compatible with behaviour. Prevent duplicate animation loops and leaked listeners/contexts. Benchmark before/after and compare equivalent rendered frames; preserve visual quality and interaction. Target the owner's Intel i7-6700 / Intel HD 530 desktop where accessible; disclose if target hardware is untested.
7. Repeat repair and verification until all applicable criteria pass. Update catalogue inventory and documentation, mark verified subjobs complete, and return one consolidated report (5H) with object counts, interactive/static/blocked counts, source revisions, compatibility results, performance evidence, remaining limitations and deployment status. Do not report all clear if required coverage remains unverified. No routine approval gate; no unauthorized deployment or runner execution.


## Operating Instructions

### Approved scope expansion: Triangle inspection and anatomical SVGs

These requirements extend Job 5's existing 5A–5H workstream; preserve its original inventory, preview, reuse, performance and regression obligations. Do not rename or repurpose existing subjob identifiers.

#### 5I — Triangle transition inspector and comparison

- Catalogue the **actual** production Triangle transitions and their source states, destination states, variants, element IDs, runtime dependencies and authoritative source revisions. Discover them from the ICC-System implementation; do not invent transition names or treat a hand-written sample list as complete.
- Embed the authoritative renderer or verified thin adapter in My Drawing Library v2. Preserve existing colours, glow, transparency, geometry, labels, navigation, animations, timings and keyboard behaviour. Avoid an independent, drifting reimplementation.
- Provide transition selection, playback at 0.1× / 0.25× / 0.5× / 1× / 2×, pause/resume, restart, timeline scrubbing, frame stepping and exact start/end inspection. Scale the animation clock rather than merely skipping or delaying frames; test deterministic seeking and restore state correctly.
- Provide synchronized **Original vs Modified** side-by-side views with independent or linked playback where useful, a clearly identified baseline source revision, and isolated experimental edits. Do not imply that an unmodified baseline is a separately deployed version.
- Enable inspection of per-object position, scale, rotation, orientation, anchors, line endpoints, semantic state and visibility; highlight disconnected endpoints, floating labels, inverted orientation and other element-level defects. Include frame time, dropped-frame and resource measurements, explicitly separating genuine rendering faults from animation-design faults.
- Distinguish Preview and Edit modes; experiments never change the live Study Guide. Changes to production Triangle choreography belong to Job 4; release and publication controls belong to the shared release process. Preserve unrelated live edits and avoid claiming publication based on a GitHub commit.
- Acceptance: demonstrate actual Triangle transitions (including Feelings regular/full) at multiple playback rates, seek/frame-step correctness, synchronized comparisons, source-revision parity, no leaked animation loops, and no regressions to existing Drawing Library tabs. Report unsupported transitions and evidence rather than claiming blanket parity.

**Execution boundaries:** This addition documents the requested features; it does not claim they are implemented. No paid or limited compute, deployment, production edits, or publication are authorized by this documentation change alone. Keep stable filenames and increment versions only when creating a separately versioned artifact.


### Support for transferred Triangle tasks (2026-12-28)

**Job 5I supplies optional inspection tools, not primary ownership of the transferred Job 4 transition tasks.** Its playback, frame stepping, source comparison, anchor inspection and profiling can support Job 4's diagnosis and acceptance evidence. Production fixes belong to Job 4; baseline reconciliation, publication and live verification belong to the shared release process. An inspector demonstration does not close a production acceptance task. [Source routing index](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Feelings%20Triangle%20Transition%20Plan%20v1.2.md).


### Shared release deployment separation (2026-12-28)

Job 5 owns implementation and tests for the Drawing Library catalogue, previews, inspector workflow. Integrate verified changes into the repository's documented authoritative target (normally `main` for Personal-Tools), record exact SHA and evidence, and mark **IMPLEMENTATION COMPLETE — AWAITING RELEASE** when its implementation acceptance is met. Hand changed paths, preview/source dependencies, target destination, checks and limitations to [the shared release process](../Integration/CLAUDE%20Release.md). Job 5 does not own website publication or post-publication verification; the shared release process may publish independently qualified early subsets before Job 5 is wholly complete. Job 5I remains a support tool for Job 4, not a second production runtime.


### Shared infrastructure boundary (2026-12-28)
Job 5 shared infrastructure owns shared runtime/adapter implementation, stable identity, dependency and revision contracts, synchronization and cross-system compatibility. Job 5D/5E/5F and 5I consume that interface and own library preview UI, catalogue integration, inspector controls, user-facing fidelity and library regression tests. Job 5A/5B provide the inventory; 5G retains library-specific profiling. Preserve all functional acceptance criteria. Independent library tasks can proceed while the shared runtime is being built. the shared release process owns publication and live verification.

## Ownership and Authority

### Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.
