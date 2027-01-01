## 2026-12-30 Phase 1 completion: dependency, identity, state and publishing inventory

**Inventory complete for the inspected current implementation.** This is a source-level architecture gate, not a claim of browser parity or Job 5A/5B end-to-end acceptance. The implementation may proceed using the mappings below; newly discovered dynamic components must be reconciled against this inventory.

### Canonical ownership and dependency closure

- `ICC-System/Projects/Study Guide/Deployment/build.py` (blob `cc5278d3494bba484135dca48cbb63e07bc04ee9`) builds the combined shell using `tools/source_layout.py` (blob `5b53b120ee265ad7ea96e0afda3829d595e7b86b`), which maps logical Triangle modules to **Resources/triangle** unless the module is explicitly Deployment-owned. The Triangle manifest's paths are *logical*, not all physical files in `Deployment/src`. The first Phase 2 inventory script must use `source_file()` to resolve these owners before it can execute correctly.
- `Deployment/src/triangle/components/runtime/bootstrap.js` (blob `da87a8880082f6616aa8628f85e796a51b589ccb`) binds `C=document.getElementById('space')` and `ctx=C.getContext('2d')`. `Resources/triangle/components/runtime/geometry.js` (blob `287df65e80ca7bbed246435c4041506b31eaf0a9`) reads that Canvas and stage DOM, shared dimensions, selection, camera and transitions. A card adapter cannot safely reuse the combined script by swapping only a Canvas pointer.
- The production manifest (blob `cde30486dabb1272b6e2a89ced114ad3e5d3a84b`) orders 5 CSS and 42 JS entries: wrapper; education gallery; bootstrap; model graph/object registry/semantics/concepts/references/evidence/visual definitions/palettes; runtime colour/detail topology/state/hit testing/object detail/geometry/labels/PAD/semantic geometry/animation/navigation; education state/components/diagrams/companion; input; map/occupancy/camera; presentation; wrapper. Dependencies are cross-cutting; a public export must derive a reviewed closure, not assume every manifest entry is safe.
- The production visual data is `triangle/data/visuals.json` and `triangleVisualData` in `build.py`; `components/model/visual-definitions.js` is a small adapter, **not** the complete source data. The pure detail-object registry is `Deployment/src/triangle/components/model/object-registry.js` (blob `3800d89c1b3f7040290584955fbd71a12b20b1b0`).
- Renderer type: JavaScript Canvas 2D with projected 3D geometry, semantic drawing and native animations. PAD sub-elements in `Resources/triangle/components/runtime/pad.js` (blob `62d8dd2ca12cc76efc08681cc1ce78cc22b5b3b6`) include Valence, Arousal and Dominance axes; axis line state, poles, beads/bulbs, centre, labels and spatial projection; `affectCompassV8`, `affectAxisPulse`, `affectDesignPaint`, `drawFeelingsPad`-style assembly. These are native **sub-elements**, not currently separate stable catalogue IDs. New IDs require explicit semantic mapping rather than guessed names.
- Geometry's reviewed glyph painter is `reviewedTerminalGlyph` (around line 354), fallback `terminalGlyph` (around line 695), relationship path registry and `drawRelationGlyph` (around line 1236), scene assembly `drawScene` (around line 1310). The source-derived catalogue covers 27 named glyph records but its mapping to all visual variants remains unverified.

### Current Library identity and consumer contract

- `docs/Catalogues/Triangle 3D Source Records v1.js` blob `49ccdceec899ca46d2e05a39b0a811ee435b8f7a` supplies **124** source-derived records: 13 spaces, 39 terminals, 39 graph edges, 27 glyph names and six transition names. The `id` is canonical for the *catalogue*, not yet an exported native renderer selection API. `categories[]` is the many-to-many tab index.
- `docs/Library App v1.js` blob `4ef51b6e441b4a78797087f9d5103a4808f0aca5` defines two **distinct** six-tab families: `triangle-terminal/lines/ends/transitions/layers/labels` for existing drawing/export items, and `3d-terminal/lines/ends/transitions/layers/labels` for interactive object cards. `window.renderTriangle3DObjects(active, query)` (from `docs/App/Triangle 3D Objects v1.js`, blob `df6e35308fa61527d8f1e6544806134a018ce7ff`) is called from Library App's render path (around line 1112). It lazily creates a card by catalogue ID and filters by category. Keep both tab families and their existing item routing.
- Library App stores drawing item statuses under `localStorage['drawings']` (around lines 856–857, 1065) and SVG edits under `localStorage['drawing-svg-edits-v2']` (around line 1066). The 3D object card viewer currently has **no persistent per-card review status**. Separately, `docs/Triangle Gallery.template` (blob `0bde0c2f0038d4795c96c6ecf7449c858d5173de`) stores gallery statuses/notes under `localStorage['triangle-object-gallery-review-v2']` (around lines 343–345), with statuses `none/good/fix/hide` and an export action. These are **three distinct storage domains**, not an already unified card status.
- Existing Gallery object records include native geometry, Feelings PAD, axes, glyphs and relationship objects (template around lines 302–321). They use a separate gallery-local object identity; mapping to `space:/node:/edge:/glyph:/transition:` requires an explicit migration table, with preservation of review notes.
- Proposed initial state resolution: `node:Is:Necessity` and `node:Is:Possibility` select the named terminal in graph space `Is`; `edge:Is:Necessity:Actuality` selects the authored Necessary truth relationship in `Is`; `space:Feelings` opens Feelings with PAD mode. Native glyph and transition records resolve to their production owner functions; initial camera and clock values must be captured from production, not invented. PAD individual axes require stable new IDs only after the native inventory is validated.
- `runtime/state.js` blob `05aad0216f6d39bcc5bf0589e07c5e5bad3908fd` owns mutable `path`, `selected`, `selectedRelation`, `yaw/pitch/zoom/pan`, `memories`, `hit`, `padPhase`, motion settings, `localStorage['tzvi-triangles-motion-design63']` and legacy migration. Keyboard and pointer handlers must be scoped to the focused card; card clocks and cleanup must not affect the production stage.

### Publication and verification route

- `docs/Build Library Site.py` blob `d210a2ec7ca304dffb7fd6bc25d1ec354d7c7c21` stages Library assets, regenerates browse indexes, then invokes `docs/Build Triangle Gallery.py` (blob `b2eeada287b9aa145274a4a1f974823c42ad22e0`) to produce `Triangle Gallery.html`. The gallery fetches the published Study Guide URL unless supplied `--published-html`, extracts seven marked fragments and Thoughts-only visual data. This is a live publication coupling and is the replacement target.
- **Confirmed source defect:** `Build Library Site.py` includes literal backslash-n characters between executable statements in the staging block (not actual newlines). Repair and run Python syntax/build qualification before treating staged publication as operational. This fix is separate from Phase 1 inventory.
- `docs/AGENTS.md` defines canonical `docs/` files and generated mirror directories, `Prepare Library v1.py --write/--check`, public Pages publication and no paid runners. The future public runtime must be generated in ICC-System, audited for private content, pinned by source digest and consumed by Personal-Tools independently of ChatGPT Sites.
- **Verification not performed:** Python execution, browser frames, parity, performance, private-data audit, public deployment and cross-site cache invalidation. No runtime, publishing or storage migration has occurred.

### Phase 1 handoff and blockers

**Phase 1 source inventory and implementation contract are complete.** Phase 2 begins with (1) correcting the inventory tool's logical-path resolution, (2) enumerating the public-safe dependency closure, (3) constructing isolated component mounts with canonical rendering, and (4) validating one PAD and one line/terminal sample. Phase 3 then replaces the Library imitation and preserves status domains. The Job 5A/5B checklist remains unchecked until its stricter complete-coverage and actual preview evidence requirements are met.


## 2026-12-30 Phase 1: canonical renderer replacement contract (source inspection)

**Scope and status:** Architecture inventory and integration contract only. No runtime, build or publishing behaviour changed. This is partial evidence for Job 5A/5B, not completion of their full inventory or browser tests.

### Inspected source revisions

- ICC-System `Deployment/src/triangle/manifest.json` blob `cde30486dabb1272b6e2a89ced114ad3e5d3a84b`: 5 CSS and 42 JavaScript entries in declared concatenation order, including graph, object registry, semantics, visual definitions, palette, state, geometry, labels, PAD, semantic geometry, animation, navigation, input and presentation. **Do not treat the current seven-fragment gallery extraction as a complete production dependency closure.**
- ICC-System `Resources/triangle/components/runtime/state.js` blob `05aad0216f6d39bcc5bf0589e07c5e5bad3908fd`: module-scope mutable path/selection, camera, hit regions, phases, animation and settings; `localStorage`, `matchMedia` and global clock references. A multi-card adapter must isolate runtime instances and persistence/keyboard scope, not merely swap a global Canvas `ctx`.
- ICC-System `Resources/triangle/components/runtime/geometry.js` blob `287df65e80ca7bbed246435c4041506b31eaf0a9`: `C`/`ctx`, `ResizeObserver`, `W`/`H`, projection, scene painter; depends on motion state, semantics and PAD.
- ICC-System `Resources/triangle/components/runtime/animation.js` blob `0324455e40406cbd043366aced21e077030fd35a`: frame orchestration, navigation transitions and geometry; depends on shared state and renderer.
- ICC-System `Resources/triangle/components/runtime/pad.js` blob `62d8dd2ca12cc76efc08681cc1ce78cc22b5b3b6`: Feelings PAD axes, geometry and animation, not a standalone interchangeable image.
- Personal-Tools `docs/App/Triangle 3D Objects v1.js` blob `df6e35308fa61527d8f1e6544806134a018ce7ff`: existing card UI, `window.renderTriangle3DObjects(active,query)`, lazy card creation and per-card pointer rotation; **independent simplified drawing logic** must be retired only after replacement parity.
- Personal-Tools `docs/Catalogues/Triangle 3D Source Records v1.js` blob `49ccdceec899ca46d2e05a39b0a811ee435b8f7a`: generated IDs `space:<space>`, `node:<space>:<node>`, `edge:<space>:<a>:<b>`, `glyph:<name>`, `transition:<name>`; `categories[]` supports many-to-many tab membership. Existing evidence records 124 entries (13 spaces, 39 terminals, 39 edges, 27 glyphs, 6 motion paths); **these are source-derived records, not verified complete native visual coverage**.
- Personal-Tools `docs/Library App v1.js` blob `4ef51b6e441b4a78797087f9d5103a4808f0aca5`: six `3d-*` tabs coexist with six `triangle-*` tabs. The latter and other drawing families are separate routes; do not conflate or delete them.
- Personal-Tools `docs/Build Triangle Gallery.py` blob `b2eeada287b9aa145274a4a1f974823c42ad22e0`: fetches published Study Guide, extracts seven components, filters `triangleVisualData` to Thoughts only, slices source by textual sentinels, injects a gyro patch and `/*__PUBLIC_TRIANGLE_RENDERER__*/` with `__SOURCE_DIGEST__`. This is **not** a stable canonical build.
- Personal-Tools `docs/Triangle Gallery.template` blob `0bde0c2f0038d4795c96c6ecf7449c858d5173de`: gallery grid, filters, per-card review statuses, inspector, animation controls and source digest; preserve the user-facing features while changing the renderer.
- Personal-Tools `docs/Build Library Site.py` blob `d210a2ec7ca304dffb7fd6bc25d1ec354d7c7c21`: staged site build invokes `Build Triangle Gallery.py`, so the dependency on published Study Guide is transitive. Source contains literal `\\n` sequences in its staging block; syntax/execution qualification is pending.

### Phase 2 integration interface to implement in ICC-System

One public-safe, versioned Triangle-only build with a component-view adapter. Suggested *contract*, not an existing API:
`mount({element, componentId, initialState, sourceRevision, mode}) -> {setState, play, pause, seek, resize, dispose, getRevision}`.
Each mounted card owns Canvas/context, camera, selected component, animation clock, listeners and disposal. Source graph, visual definitions, colour semantics, geometry and motion implementation stay canonical; `componentId` resolves through a single generated registry and retains `categories[]` across tabs. `mode` separates static object isolation from native transition inspection. Existing Study Guide/OBS entry points remain unchanged.

**Public/private gate:** Publish only an audited Triangle-only artifact, no learner/Study Guide data, host sync, secrets or private endpoints. The package is generated from ICC-System, pinned by revision and digest; Personal-Tools consumes the artifact without scraping ChatGPT Sites. Preserve existing Library card status storage, tabs, URLs and all-card visibility; offscreen cards can suspend rendering, not disappear from browsing.

**Acceptance gate before deleting old renderer:** render `node:Is:Necessity`, `node:Is:Possibility`, `edge:Is:Necessity:Actuality` (Necessary truth), and Feelings/PAD native components against production at identical camera and motion state; confirm independent simultaneous cards, cross-tab ID/status persistence, transitions, keyboard containment, cleanup, public payload audit, source SHA, cache invalidation and OBS/Study Guide regressions. No browser parity or deployment verification has yet been run.

**Open inventory before 5A/5B can be checked:** enumerate native PAD sub-elements, all visual registry identities and renderer dependencies, current `triangle-*` tab consumers, source-to-card initial-state mappings, the exact existing review/status persistence keys and current release/publishing entry points. Verify actual repository checkouts and staged build execution before implementing or removing anything.

## 2026-12-29 follow-up: native registry and motion inventory

- Extended the source-derived catalogue to **124 records**: 13 spaces, 39 graph terminals, 39 semantic edges, 27 named reviewed native terminal glyphs, and six identified production motion paths. The glyph names are from `geometry.js:reviewedTerminalGlyph`; the transition identifiers are tied to production animation/geometry functions.
- Updated the sync script to parse the canonical glyph registry and validate transition owners. Its execution against a checkout and a byte-for-byte parity test are not yet verified.
- Glyph and transition entries now appear in their corresponding tabs as **source identifiers, not fabricated Canvas drawings**. Native terminal symbols, 3D geometry, production line artwork and animations are not rendered in the Library. The user-requested phase is therefore **not complete**.
- Publication of these commits and live visual QA are not yet verified.

## 2026-12-29 late session: source-derived 3D graph cards, partial phase delivery

- Replaced two invented graph preview records with **91 records extracted from ICC-System's authoritative `Resources/triangle/components/model/graph.js`**: 13 graph spaces, 39 child terminals and 39 authored semantic relationships. See `docs/Catalogues/Triangle 3D Source Records v1.js` (commit `6af765e`). Each record has one stable ID and can appear in multiple 3D tabs without copying the record.
- `docs/App/Triangle 3D Objects v1.js` (commit `9c3ebb3`) now creates isolated cards for individual graph nodes, edges and spaces. Its world vertex placement follows the canonical `geometry.js` unit-circle coordinate rule, but it is **not the full native Canvas renderer** and does not reproduce the production styles, 3D terminal geometry, line artwork, or animations. Cards mount lazily when visible. Existing Drawing Views are unchanged.
- `tools/sync_triangle_graph.py` (commit `da7f688`) provides a repeatable one-way catalogue export from an authorised ICC-System checkout. It has **not been run or tested in a local checkout**; the initial catalogue was produced by parsing the canonical GitHub source. The generated catalogue and scripts must be qualified before claiming sync reliability.
- Coverage: Terminal Objects, Lines & Artwork, Ends, Shapes & Layers and Labels & Colours have graph-derived entries; **Transitions has no native transition objects yet**. The full requirement to display the real production Triangle components, exact geometry and transitions remains OPEN. No live-site or publishing verification is claimed for these commits.

# Job 5 Evidence v1

The [Job 5 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md#active-checklist) owns the eleven task checkboxes (5A–5I, 5K and 5L). This file records evidence, not a second task queue. Existing Triangle tabs, preview features and runtime integrations must be inspected before any completion claim.

## Owner-approved shared Display PAD contract (2026-12-29)

**Decision recorded, implementation not yet verified.** The Triangle section uses interactive Display PAD objects, **not canonical standalone SVG cards**. Both My Drawing Library and Study Guide/Triangle must use **the identical canonical renderer and Triangle imagery/assets** from ICC-System. A change to a canonical image, geometry, label, colour, glow or transition is authored once and propagated to both viewers through a single versioned shared runtime/asset pipeline. Cross-site cache invalidation, version identity and release steps must be tested; do not imply a GitHub commit automatically updates both live sites. See [Job 5 specification](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md#owner-decision-one-authoritative-triangle-display-pad-and-identical-imagery-2026-12-29) and [extended context](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md#current-owner-decision-identical-triangle-display-pad-in-both-locations-2026-12-29).

**Verification required:** canonical PAD source path/SHA; object ID and state contract; image/asset provenance; Library embedding and focus isolation; before/after same-image comparison in both viewers; release/cache propagation; no duplicate editable image or renderer; Original/Modified inspector isolation. Status: **OPEN**, no browser test or deployment claim.

## Completion register

**Job 5 status:** REVIEW REQUIRED (existing implementation not yet reconciled)  
**Verified task completion:** 0/11 in this register  
**Last verification:** Not performed  
**Canonical Personal-Tools SHA:** Not recorded  
**Authoritative ICC-System source SHA:** Not recorded  
**Publication state:** Not independently verified

| Task | Status | Verified source/output revision | Actual test evidence | Blocker |
| --- | --- | --- | --- | --- |
| 5A Object and tab inventory | REVIEW REQUIRED | | | |
| 5B Renderer classification | REVIEW REQUIRED | | | |
| 5C Catalogue and tabs | REVIEW REQUIRED | | | |
| 5D Faithful previews | REVIEW REQUIRED | | | |
| 5E Shared runtime/adapter | REVIEW REQUIRED | | | |
| 5F Browser and regressions | REVIEW REQUIRED | | | |
| 5G Performance and parity | REVIEW REQUIRED | | | |
| 5H Documentation and handoff | REVIEW REQUIRED | | | |
| 5I Transition inspector | REVIEW REQUIRED | | | |

Use NOT STARTED, IN PROGRESS, REVIEW REQUIRED, BLOCKED and DONE. Zero verified in this register is **not** a claim that no work exists. Record source SHAs, observed results and owner decisions before marking tasks DONE.

## First canonical component integration investigation (2026-12-30)

- Verified live `get_triangle_object({object_id:"Ought:G"})` returns `status: OK`, a revision-bound canonical object named **Root-normative grammar**, with separate `main` and `companion` SVG records. Live release inspection returned base `835cf5b0615b7d4243cbc4e3f0c1396e7b0b259ce80967ca163d841b58d6d0dc`. This confirms a real component and a read interface **to the connected assistant**, not a public browser-readable API.
- **Integration blocker:** Public GitHub Pages cannot directly call the authenticated private Study Guide connector, and no public-safe read-only component endpoint or embedded component route has been established. Exporting a one-time copy of `main` to Personal-Tools would violate the owner requirement of one image/source and automatic updates. Therefore no copied image or misleading fake shared preview was committed.
- **Next executable prerequisite:** Add a read-only, publicly accessible and cache-versioned component-scoped view/feed to the authoritative Study Guide site, explicitly exposing approved public artwork and stable object IDs without credentials or learner data; verify its public URL, CSP and CORS. Then consume that URL from the Library using `Ought:G` as the first test, confirm the same source revision and image after one canonical edit, and only then generalise to other categories.

## 2026-12-30 component-category implementation, partial

- Personal-Tools commit `cc453661d5c9c62d5a55fa7d22bd09bda9e0024a` adds six category tabs and a many-to-many category index for **existing Library Triangle SVG records**, keyed by the existing single `item.file` identity. No duplicate cards or artwork sources are generated. Commit `282b554aedd4d302177f8dccf219b36455173d64` updates the HTML script cache version.
- The current classification is **provisional filename/title matching**, not a native Triangle component inventory. It does not expose the canonical Canvas/3D runtime, native terminal objects, ends or transitions. Empty categories do not prove native objects are absent. Browser, production parity and published-site verification remain unperformed. No 5A–5I checkbox is newly verified by these changes alone.
- The ICC-System canonical source was inspected: `Projects/Study Guide/Resources/triangle/data/visuals.json` holds detail-object `main` and `companion` SVG payloads; `Projects/Study Guide/Resources/triangle/components/model/graph.js` owns graph identities. This private repository is not an appropriate direct cross-origin asset URL for a public browser. A public-safe versioned component endpoint/adapter must be established before native cards can reuse those source records. Preserve canonical identity and avoid copying assets into the public repo.

## 2026-12-29 shared Display PAD integration, first implementation

- **Source:** [Personal-Tools commit `e2702ecd`](https://github.com/thytabakman-jpg/Personal-Tools/commit/e2702ecd654c2bd3229574b643d458cde81d189a), `docs/Library App v1.js`. The four existing Triangle tabs now display one embedded `https://tzvis-study-guide.victoriouslarch1.chatgpt.site/` viewer instead of their separate SVG-card grid. The iframe is loaded only when a Triangle tab is active and removed when leaving it; an external-link fallback remains available if framing is denied. No renderer, Canvas geometry or image assets were copied into Personal-Tools.
- **Current limitation:** This is a source-level integration, **not** proof that the ChatGPT Sites origin permits iframe embedding, that the page opens directly to its Triangle Display PAD, or that a particular Library object maps to an initial state. It loads the existing combined Study Guide site, not a new purpose-built embeddable route. No browser/device test or live GitHub Pages publication/readback was performed. A separate website release still controls when source changes to the canonical renderer become visible.
- **Next:** Verify iframe permissions and real interactive behaviour in the published Library. If framing is blocked, create a safe embeddable route or versioned shared bundle owned by ICC-System rather than copying images. Add stable object-ID/deep-link selection and isolated keyboard focus; test original/modified inspector on the same runtime. Reconcile the Library's historical Triangle SVG catalogue entries without deleting unrelated canonical artwork or breaking links. Keep 5A–5I OPEN until their full criteria pass.

## 5A–5B. Object and renderer inventory

| Stable object ID | Actual tab/group | Source repository/path/SHA | SVG/Canvas/JS/3D/composite | State/data dependencies | Controls and lifecycle | Interactive/static/limited preview | Security and public/private boundary | Observed result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Audit the four previously reported Triangle-related tabs and actual production sources. Do not count states or exported snapshots as distinct canonical objects without evidence.

## 5C–5E. Catalogue, preview and adapter compatibility

| Object ID | Catalogue/tab revision | Authoritative renderer and SHA | Adapter version/contract | Preview source revision | Supported controls | Intermediate-frame semantic parity | Actual browser result and fallback |
| --- | --- | --- | --- | --- | --- | --- | --- |

Record how source updates reach previews, source ID conflicts, private/public constraints, invalid revisions, keyboard isolation and whether a static thumbnail is explicitly labelled. Do not imply an unapproved experimental edit is an accepted production asset.

## 5F. Browser and educational verification

| Test case | Expected instructional/interaction behaviour | Actual browser/environment | Source SHA | Observed result | Repair and recheck |
| --- | --- | --- | --- | --- | --- |
| Find object by stable identity | | | | | |
| Open interactive preview | | | | | |
| Static fallback accurately labelled | | | | | |
| Keyboard focus isolation | | | | | |
| Resize and narrow/mobile view | | | | | |
| Multiple previews and repeated open/close | | | | | |
| Source update, stale revision and recovery | | | | | |
| Feedback, People and All Answers regressions | | | | | |
| Intermediate semantic identity and labels | | | | | |

**Pedagogy dimensions:** (1) learner objective and relevant Triangle concept, (2) relationship/axis/label meaning, (3) preview versus source semantic fidelity, (4) interaction affordance and cognitive load, (5) risk of mistaking a static capture or experiment for production, and (6) observable correction/retest. Record actual intermediate frames and source revisions. A technically functioning renderer can still misrepresent an educational relationship.

If native [Pedagogy](../Reasoning/Tools/pedagogy.py) `review_task` runs, record exact `basis`, `kind`, `full`, coverage, results and missing evidence. Otherwise label the review editorial/manual; do not claim a native pass or inferred learner comprehension.

## 5G. Performance and lifecycle

| Source before/after | Actual redundant work or leak | Comparable measurement/operation evidence | Visual and interaction parity | Hidden/idle/disposal behaviour | Result/limits |
| --- | --- | --- | --- | --- | --- |

Use practical evidence, not a mandatory FPS target or owner-hardware benchmark. Distinguish unavailable environment testing from passing results.

## 5I. Inspector transition and comparison matrix

| Actual transition/edge ID | Baseline source SHA | Modified/experimental SHA | Speed, pause and logical-clock test | Seek/frame-step determinism | Original/Modified synchronization | Element/anchor and intermediate-frame parity | Resource lifecycle result |
| --- | --- | --- | --- | --- | --- | --- | --- |

Record tests for 0.1×, 0.25×, 0.5×, 1×, 2×, pause/resume, restart, start/end, scrubbing and frame stepping. Include Feelings regular-to-full and reverse plus other inventoried transitions. Verify no duplicate loops, leaked contexts, keyboard conflicts or unintended production writes. Experimental edits remain isolated. A successful inspector demonstration does not complete Job 4's production transition acceptance.

## 5H. Handoff and final reconciliation

**Objects inventoried:** __; **interactive:** __; **static:** __; **limited/blocked:** __.  
**Transition inspector coverage:** __ / __ inventoried applicable transitions.  
**Verified tasks:** __ / 11; remaining IDs and blockers: __.  
**Canonical Library and adapter revisions:** __.  
**Authoritative Triangle source revision:** __.  
**Browser tests, source parity, performance and rollback:** __.  
**Mirror synchronization and catalogue checks:** __.  
**Release candidate and destination:** __.  
**Live publication/readback:** Owned and independently verified by [shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md), not inferred from a source commit.

No GitHub-hosted Actions runner minutes without explicit task-specific permission. Do not copy private runtime source or credentials into public evidence.

## 2026-12-30: animated object gallery candidate

The approved standalone gallery UI is integrated into the six existing 3D categories. `Build Triangle Gallery.py` extracts only allowlisted visual modules from the existing public Study Guide HTML and generates `Triangle Gallery.html` during the existing Drawing Library Pages build; `Triangle Gallery.template` owns only the gallery interface and adapter. No private repository renderer files or learner data are copied into Personal-Tools. The generated gallery records the SHA-256 of its renderer. Refresh via the existing Publish Drawing Library workflow (publish=true) after a Study Guide renderer release; every ordinary Pages build also refreshes it. Prior graph inventory remains available via the previous-inventory toggle. Actual native containment transitions are not implemented; do not mark Job 5I complete.

Local qualification: public renderer SHA-256 `73ce365b68178ea04c6be6e6fcf0300585d834659f970760545db44f3142d559`; 71 object previews changed pixels over logical time using Node Canvas with native Path2D; generated script and Library integration passed Node syntax checks. Full Pages build / actual browser review remain separately verifiable. Existing Study Guide released HTML was read only; no production change.

## 2026-12-30: all-object rotation

The gallery adapter now provides wraparound yaw and pitch and independent screen roll for all 71 objects, without changing the authoritative Triangle renderer. Native spatial objects retain source projection; planar glyphs and relationship artwork use orthographic projection of their actual artwork plane, not invented thickness. Card drag and keyboard controls and the full inspector share the same object state; touch card scrolling remains available, with unrestricted touch rotation in Inspect. Reset restores the original angle. Native transition playback remains a separate unfinished task.

Local qualification using the public renderer SHA-256 `73ce365b68178ea04c6be6e6fcf0300585d834659f970760545db44f3142d559`: all 71 objects had independent yaw/pitch/roll pixel changes, exact reset, continuing animation when rotated, and full-angle sampling without rendering errors. The original unrotated frame was pixel-identical for all 71; generated JavaScript passed syntax validation. Live browser and Pages publication are separately verified.
