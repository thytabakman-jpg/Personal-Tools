# Job 5: Interactive visual library

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Once assigned, execute 5A–5H autonomously in order; no routine intermediate or final owner approval gate is required for documented in-scope work. Follow [CLAUDE.md](CLAUDE.md); no runner minutes, deployment or unrelated changes without applicable authorisation.

**Identity:** The Drawing Library catalogue and authoring/preview experience for interactive Triangle objects.

**Mission:** Make interactive visual objects discoverable and reusable without pretending they are static teaching cards.

**Vision:** One authoritative runtime implementation, discoverable in the library with faithful previews and explicit interaction support.

**Goal:** Inventory and organise the real objects, integrate source-linked interactive previews where feasible, and verify ownership and behaviour.

| Subjob | Deliverable |
|---|---|
| 5A | Inventory actual Triangle objects and dependencies |
| 5B | Classify SVG, Canvas, JavaScript, 3D and composite objects |
| 5C | Organise catalogue and tabs around actual objects |
| 5D | Integrate faithful interactive previews or labelled static previews |
| 5E | Integrate the Job 2C shared renderer/adapter into the library; no duplicate infrastructure |
| 5F | Verify library functionality and regression safety using Job 2C compatibility evidence |
| 5G | Profile and optimize preview resource usage without visual compromise |
| 5H | Complete documentation, check off verified work and return one consolidated report |

Four Triangle-related library tabs were reported in the earlier inspection; inventory their actual current content and behaviour before adding more. Job 4 owns production Triangle transitions, Job 5 owns library discovery/preview. Completion requires source-linked discoverability, documented preview limitations and verified interaction without a parallel drifting runtime. See [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md).


## Relevant links

- **Library:** [live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Library app](docs/Library%20App%20v1.js), [catalogue](docs/Library%20Catalogue%20v1.js), [drawings](docs/Drawings/) and [Library instructions](docs/AGENTS.md).
- **Interactive previews and inspector:** [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md), [Job 2 shared infrastructure](CLAUDE%20Job%202.md) and [Job 4 transitions](CLAUDE%20Job%204.md).
- **Toolbar and layout:** [Library page](docs/index.html) and [Library app](docs/Library%20App%20v1.js).
- **Dinosaur inventory and checks:** [drawings](docs/Drawings/) and [Library validator](docs/Check%20Library%20v1.py). Inspect actual assets and references before diagnosing anatomy.
- **Release:** [Job 6](CLAUDE%20Job%206.md).

## Autonomous execution and binding acceptance criteria

Assignment of Job 5 authorizes routine in-scope catalogue implementation, testing, repairs and documentation without individual approvals. Existing deployment, private-source, runner and repository permissions remain binding. Do not use paid runner minutes. Escalate only genuine blockers, incompatible requirements or decisions outside the assigned scope; continue independent work where possible.

1. Inventory the four previously reported Triangle-related tabs and the authoritative ICC-System runtime. Enumerate actual objects and dependencies, including existing catalogue entries, stable IDs, renderer type, controls, state, source revision and ownership. Distinguish objects from states and exported variants; do not manufacture duplicate assets.
2. Classify each object and map it to a meaningful catalogue entry. Preserve unrelated library tabs and existing useful entries. Resolve duplicate references without deleting authoritative source assets or unrelated content.
3. Implement faithful previews using the authoritative renderer or a thin, versioned adapter. Preserve geometry, semantic colours, labels, transparency, per-object glow, state and supported interactions. Where a full interactive preview is infeasible, document the concrete technical/security constraint and label the fallback explicitly; never count a screenshot as interactive support. Keep private source and credentials out of public artifacts.
4. Consume the shared source ownership, renderer/adapter and synchronization contract delivered by Job 2C. Verify that authoritative updates appear in the actual library preview; report contract defects to Job 2 rather than implementing a second bridge. Job 4 owns production animation changes; Job 5 owns catalogue integration.
5. Test actual browser rendering, supported input, focus/keyboard isolation, resizing, mobile/desktop layout, multiple previews, opening/closing/reopening and source revision consistency. Verify supported transitions against Job 4's element-level choreography requirements, not merely destination states. Record expected versus observed results and repair regressions. Check existing Feedback, People and All Answers functionality.
6. Profile preview performance (5G). Measure representative frame times, dropped frames, CPU/render cost and memory where available. Avoid starting a full active renderer for every catalogue thumbnail; use lazy initialization, visibility-aware scheduling, resource reuse, disposal and idle suspension where compatible with behaviour. Prevent duplicate animation loops and leaked listeners/contexts. Benchmark before/after and compare equivalent rendered frames; preserve visual quality and interaction. Target the owner's Intel i7-6700 / Intel HD 530 desktop where accessible; disclose if target hardware is untested.
7. Repeat repair and verification until all applicable criteria pass. Update catalogue inventory and documentation, mark verified subjobs complete, and return one consolidated report (5H) with object counts, interactive/static/blocked counts, source revisions, compatibility results, performance evidence, remaining limitations and deployment status. Do not report all clear if required coverage remains unverified. No routine approval gate; no unauthorized deployment or runner execution.


## Approved scope expansion: Triangle inspection and anatomical SVGs

These requirements extend Job 5's existing 5A–5H workstream; preserve its original inventory, preview, reuse, performance and regression obligations. Do not rename or repurpose existing subjob identifiers.

### 5I — Triangle transition inspector and comparison

- Catalogue the **actual** production Triangle transitions and their source states, destination states, variants, element IDs, runtime dependencies and authoritative source revisions. Discover them from the ICC-System implementation; do not invent transition names or treat a hand-written sample list as complete.
- Embed the Job 2C authoritative renderer or verified thin adapter in My Drawing Library v2. Preserve existing colours, glow, transparency, geometry, labels, navigation, animations, timings and keyboard behaviour. Avoid an independent, drifting reimplementation.
- Provide transition selection, playback at 0.1× / 0.25× / 0.5× / 1× / 2×, pause/resume, restart, timeline scrubbing, frame stepping and exact start/end inspection. Scale the animation clock rather than merely skipping or delaying frames; test deterministic seeking and restore state correctly.
- Provide synchronized **Original vs Modified** side-by-side views with independent or linked playback where useful, a clearly identified baseline source revision, and isolated experimental edits. Do not imply that an unmodified baseline is a separately deployed version.
- Enable inspection of per-object position, scale, rotation, orientation, anchors, line endpoints, semantic state and visibility; highlight disconnected endpoints, floating labels, inverted orientation and other element-level defects. Include frame time, dropped-frame and resource measurements, explicitly separating genuine rendering faults from animation-design faults.
- Distinguish Preview and Edit modes; experiments never change the live Study Guide. Changes to production Triangle choreography belong to Job 4; release and publication controls belong to Job 6. Preserve unrelated live edits and avoid claiming publication based on a GitHub commit.
- Acceptance: demonstrate actual Triangle transitions (including Feelings regular/full) at multiple playback rates, seek/frame-step correctness, synchronized comparisons, source-revision parity, no leaked animation loops, and no regressions to existing Drawing Library tabs. Report unsupported transitions and evidence rather than claiming blanket parity.

### 5J — Dinosaur anatomical SVG framework and catalogue

- Build a reusable, **editable SVG** anatomy workflow for skeletons and skulls; preserve original source art and styles. Identify bones, teeth, sutures, fenestrae and landmarks where anatomically meaningful; give separable elements stable semantic IDs and sensible grouping.
- Record articulations, anatomical constraints, provenance, reference species/specimen, uncertainty and fossil-supported vs inferred reconstruction. Never treat a traced silhouette or flattened raster as already separated bones; flag ambiguous/hidden boundaries for manual scientific review.
- Support targeted evidence-based changes to individual structures while keeping adjacent anatomy and reference geometry consistent; retain reversible versions and verify editability, not just rendered appearance.
- Establish a dinosaur work queue by **auditing the existing artwork inventory**, not inventing a definitive species list. Initial candidates from the conversation: Microraptor (existing skeleton), Wendiceratops (existing skull/card), Daspletosaurus (verify whether a usable asset exists), then additional inventory-confirmed dinosaurs. Mark every candidate as confirmed asset / reference only / not yet located, with source link and anatomical-completeness status.
- Acceptance: verify an existing Microraptor SVG's real object structure, demonstrate one non-destructive bone-level correction, demonstrate a skull import with explicit separation/uncertainty status, and show the dinosaur catalogue without affecting Triangle functionality.

**Execution boundaries:** This addition documents the requested features; it does not claim they are implemented. No GitHub-hosted runner minutes, deployment, production edits, or publication are authorized by this documentation change alone. Keep stable filenames and increment versions only when creating a separately versioned artifact.


### 5K — Library toolbar and workspace layout

**Progress:** The grouped, collapsible sidebar was implemented in source commit `6d94b2baf862cd887a00a11e20f898818a6065c6` and observed live. Drawing views appear first; Questions 1–6 appear last. Status and background choices and searchable jump replace visible dropdowns. Live checks covered sidebar collapse, Question 2 navigation, jump search, status filtering and opening the SVG editor. The remaining 5K acceptance work includes desktop/mobile measurements, keyboard and touch checks, and broader catalogue/editor regression; do not mark 5K complete until that evidence is recorded.


- Audit the **current** My Drawing Library v2 top bar on desktop and mobile: measure its height, wrapping, occupied viewport area, duplicated controls, tab density, tool frequency and responsive behaviour. Record screenshots or measured evidence before proposing changes.
- Reduce the top bar's vertical footprint and visual clutter while maximising the usable artwork canvas. Separate library navigation, object selection and editing actions; retain immediate access to frequent controls, and group infrequent actions in discoverable menus or expandable panels.
- Preserve all existing controls and workflows, including keyboard shortcuts, selection state, editing tools, file operations, navigation, responsive behaviour and accessibility. Avoid hiding essential actions without an obvious route to them.
- Evaluate a compact single-row toolbar where viewport width permits, with responsive overflow, clearly labelled controls and optional collapsible secondary panels. Choose the final arrangement based on actual interface inspection and usage rather than a predetermined mock-up.
- Acceptance: compare before/after toolbar height and artwork viewport area at representative desktop and mobile sizes; verify every existing control remains reachable, focus/keyboard behaviour and touch targets work, and Feedback, People, All Answers and Triangle catalogue/editor flows remain intact. Record any deliberate UI changes and their rationale.

**Boundary:** 5K covers the shared Drawing Library shell, not production Study Guide toolbar changes. This is approved scope documentation, not implementation or deployment authorisation.


## Support for transferred Triangle tasks (2026-12-28)

**Job 5I supplies optional inspection tools, not primary ownership of the 27 transferred tasks.** Its playback, frame stepping, source comparison, anchor inspection and profiling can support Job 4's diagnosis and acceptance evidence. Production fixes belong to Job 4; baseline reconciliation, publication and live verification belong to Job 6. An inspector demonstration does not close a production acceptance task. [Source routing index](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Feelings%20Triangle%20Transition%20Plan%20v1.2.md).


## Job 6 deployment separation (2026-12-28)

Job 5 owns implementation and tests for the Drawing Library catalogue, previews, inspector, dinosaur SVG workflow and toolbar. Integrate verified changes into the repository's documented authoritative target (normally `main` for Personal-Tools), record exact SHA and evidence, and mark **IMPLEMENTATION COMPLETE — AWAITING JOB 6 RELEASE** when its implementation acceptance is met. Hand changed paths, preview/source dependencies, target destination, checks and limitations to [Job 6](CLAUDE%20Job%206.md). Job 5 does not own website publication or post-publication verification; Job 6 may publish independently qualified early subsets before Job 5 is wholly complete. Job 5I remains a support tool for Job 4, not a second production runtime.


## Shared infrastructure boundary (2026-12-28)
Job 2C owns shared runtime/adapter implementation, stable identity, dependency and revision contracts, synchronization and cross-system compatibility. Job 5D/5E/5F and 5I consume that interface and own library preview UI, catalogue integration, inspector controls, user-facing fidelity and library regression tests. Job 5A/5B provide the inventory; 5G retains library-specific profiling. Preserve every functional acceptance criterion, including dinosaur anatomy and toolbar work. Independent library tasks can proceed while 2C is pending. Job 6 owns publication and live verification.
