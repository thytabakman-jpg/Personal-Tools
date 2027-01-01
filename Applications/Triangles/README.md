# Triangles: canonical standalone source and publishing

**For agents entering through this document:**

**Task decision:** For application behaviour, start with [source directory](src/) and the [renderer map](#renderer-responsibility-map). For a flat-looking terminal glyph, inspect the terminal registry, native geometry, semantic layout and projection. For Gallery-only presentation, use the [Gallery owner](../Triangle%20Gallery/README.md). For OBS-only behaviour, inspect the presentation layer and verify the standalone display separately. For build, release or tests, use the [folder map](#folder-ownership).

**Owner:** [Applications/Triangles/src/](src/) in Personal-Tools is the editable public application source. **Live site:** https://thytabakman-jpg.github.io/Personal-Tools/Triangles/ . The Study Guide retains separate private compatibility inputs and publication in ICC-System. Never publish the Study Guide as part of a standalone Triangles change.


**AI navigation:** [Change to live website](#start-here-change--live-website) · [Stalled release recovery](#execution-recovery-when-a-release-stalls) · [3D terminal navigation](#function-level-navigation-3d-terminal-change) · [Renderer responsibilities](#renderer-responsibility-map) · [Editable sources](#where-to-edit) · [Preserved boundaries](#boundaries-to-preserve). Use the relevant route; acceptance examples are not additional steps.

### Source-to-live release status

From a checkout, run `python Applications/Triangles/tools/verify_outputs.py docs/Triangles --status` to compare the current source revision, the committed Pages release receipt and the live Pages receipt. A nonzero exit code indicates an unpublished source change, a live/committed release mismatch, or an unavailable live receipt. This is a release-status diagnostic, **not** proof of visual correctness or a browser test. Run the existing qualification and Pages verification separately before calling a rendering repair live.

### Fast terminal artwork preview (no production release)

From a local checkout, run `python Applications/Triangles/tools/preview_terminal.py --object Value`. This builds the canonical native component and pinned Gallery adapter into a temporary directory and opens a localhost Gallery view filtered to Value. Rotate and inspect it before merging or triggering the full release. Stop with Ctrl+C; rerun after source edits. The preview neither modifies `docs/` nor publishes to GitHub Pages. It is available only on the machine running the command, not as a public phone link. Full production qualification and Pages verification remain separate.

## Starting Point


### Terminal-object assessment: find the right tools first

For a request to grade, improve or repair all terminal objects, distinguish **assessment** from **implementation**. Start with the [Terminal Object Architecture and Pedagogy](Documentation/Terminal%20Object%20Audit.md) for the 27-identity inventory, five-part design contract and close conceptual contrasts. Use the [native Pedagogy specification](../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [native tool-selection route](../../Reasoning/Documentation/Operations.md#personal-tools-native-reasoning-tool-routes) for the actual assessment method and availability. Do not represent a manual review as execution of a native tool. If the user requests “RTC”, identify and verify its exact current specification before claiming an RTC grade; there is no verified `RTC Specification.md` at the standard Tool Specifications path.

Inspect each identity in [the canonical glyph registry](src/components/runtime/terminal-objects.js) through [the native camera](src/components/runtime/geometry.js) and [Gallery adapter](src/component-gallery-adapter.js). Record conceptual distinctions, meaningful XYZ depth, semantic motion, reduced-motion legibility and the rendered result separately. Source code that constructs 3D points does **not** alone prove the object looks or teaches in 3D. Repair only demonstrated weaknesses in the existing shared renderer, then use [the existing release procedure](#start-here-change--live-website) when publication is part of the request. Do not add a second camera, a new workflow or a separate Gallery glyph implementation.

### Repair work versus publication: no artificial gate

**Source repair is independently executable.** For a request to inspect, grade, fix or improve terminal objects, continue the source-level find → repair → focused check (when executable) → commit cycle across remaining objects. Browser screenshots, owner interaction, complete release preparation and Pages read-back are **not prerequisites for the next independent source repair**. An unavailable browser or workflow dispatcher blocks only the verification or publication step that actually needs it; do not stop unrelated repairs or ask the owner to change devices merely to continue source work.

**Verification is proportional to the change.** Use available source inspection, focused assertions and existing tests as appropriate. Record what was actually run; never describe source inspection as a passing browser test or an unviewed image as visually graded. If a particular repair depends on a missing capability, identify that narrow dependency and continue other independent repairs.

**Publication remains a separate completion milestone.** When the request includes live publication, retain the existing qualified four-artifact release process below, and attempt the authorised execution route when available. Never hand-edit generated Pages HTML or claim that a source commit is live. An unavailable publication capability does not undo completed source improvements or create a new approval gate. Report source completion and publication status separately, without repeatedly rechecking the same known unavailable capability during each object repair.

## Ownership and Authority


### Folder ownership

| Entry | Responsibility |
| --- | --- |
| [src/](src/) | Editable standalone application, including the manifest, shell, components, data, markup and Gallery transport. This is the canonical editable source, not generated output. |
| [tools/](tools/) | Application build, release preparation, output checks and navigation validation. |
| [tests/](tests/) | Focused model, geometry, Gallery lifecycle and browser regression tests. |
| [Documentation/](Documentation/) | Application design references, including terminal semantics. |
| [README.md](README.md) | This application entry point and release route. |

### One level inside the folders

| Location | Contents and first route |
| --- | --- |
| [Documentation/](Documentation/) | [Terminal Object Audit](Documentation/Terminal%20Object%20Audit.md) explains terminal identities and their teaching distinctions. |
| [src/components/](src/components/) | Runtime, model, education, map and styles assembled in [manifest order](src/manifest.json). |
| [src/data/](src/data/) and [markup/](src/markup/) | Visual data and HTML fragments used by the builder. |
| [src/](src/) root files | The manifest and shell define assembly; the component bridge, transport, isolated view and Gallery adapter connect consumers; diagram and companion files provide shared data and behaviour. |
| [tests/](tests/) | Focused model and geometry tests plus Gallery lifecycle and browser component tests. Inspect the relevant test before changing behaviour. |
| [tools/](tools/) | [build.py](tools/build.py) builds locally; [prepare_release.py](tools/prepare_release.py) qualifies a candidate; the remaining scripts support Gallery preview, release source and catalogue, public export, output and navigation checks. |

The `src/` directory is the canonical editable application source. [build.py](tools/build.py) resolves it by path, and the manifest lists its component inputs. Trace these references and downstream consumers before moving files.

The [Gallery application](../Triangle%20Gallery/README.md) owns its interface and consumes the shared renderer. [docs/Triangles/](../../docs/Triangles/) holds qualified generated Pages artifacts. ICC-System retains separate private Study Guide compatibility inputs and deployment. Before changing paths, trace those consumers, the build scripts, manifests and workflows; preserve their existing contracts.

Hand Gesture Control is a separate project; use its [project entry point](https://chatgpt.com/library?file_id=libfile_319727c26a908191af4f56577bb5aeb9&account_id=personal) for its current plan and OBS integration. Triangle keyboard and OBS presentation code remain in this application.

### Test maintenance: preserve signal, avoid test accumulation

The [tests directory](tests/) contains seven focused Node contract files and one Chromium integration harness. They serve different purposes: the focused files check geometry, semantic distinctions and Gallery source lifecycle; the browser harness checks assembled rendering and transport. A test count is not a quality target.

**Find and repair before adding:** For each defect, identify the observable failure and its existing test owner. Prefer correcting a misleading assertion, extending a relevant existing case or deleting a redundant or obsolete test over creating another file. Add a new test only when a distinct, important regression would otherwise remain unprotected. Do not create a test merely because source code changed.

**Known test limitation:** Several focused Node tests extract production functions using source-text boundaries and execute slices in a VM. They can fail when a function is moved or renamed without a behaviour change, and passing them does not prove the full application renders correctly. Treat them as narrow contracts, not independent evidence of visual quality. When refactoring, repair their extraction boundary or replace it with an existing executable public interface where practical; do not add parallel tests for the same invariant.

**Pruning rule:** Before removing a test, establish whether another retained test covers the same failure mode, and confirm it is not an active release requirement. Keep meaningful semantic contrasts (such as Choice versus Possibility, Orienting versus Approach, and Necessity across contexts) even when their fixtures look similar. Prefer fewer trustworthy assertions over more shallow checks. Use the existing browser harness for integration; do not spawn another browser framework.

### Component ownership at four levels

The source tree uses one assembly manifest, [src/manifest.json](src/manifest.json), as the authoritative load-order list. Navigate by responsibility rather than adding another wrapper directory:

| Directory | Owner and edit boundary |
| --- | --- |
| [src/components/education/](src/components/education/) | Learner-facing curriculum, teaching panels, activities, research and companion interactions; consumes model and runtime rather than owning projection. |
| [src/components/model/](src/components/model/) | Concept graph, semantics, palettes, topology, visual definitions and object registry; data/identity authority rather than rendering. |
| [src/components/runtime/](src/components/runtime/) | Canvas geometry, terminal glyphs, animation, state, navigation, hit testing, input and OBS presentation; owns renderer behaviour. |
| [src/components/map/](src/components/map/) | Map-specific camera, occupancy and map interaction; distinct from the main 3D projection camera. |
| [src/components/styles/](src/components/styles/) | CSS presentation; not the owner of Canvas-drawn geometry. |
| [src/markup/](src/markup/) | HTML shell fragments assembled by the build. |
| [src/data/](src/data/) | Authored visual JSON data; verify its consumers before editing. |

**Dependency rule:** A file's physical directory does not grant ownership of another subsystem. For example, the map camera is not a replacement for the terminal object's native projection, and the Gallery adapter at the source root is a transport consumer, not a second glyph renderer. Before relocating a component, check the manifest order, builder references, tests, Gallery adapter and published output. The existing separation is intentional; do not move files solely to make directory counts uniform.

### Renderer responsibility map

The runtime is assembled in [manifest order](src/manifest.json), so functions in different files share the application context. The renderer modules contain distinct regions, not interchangeable cameras or duplicate owners. Use these direct routes before modifying a region:

| Change | Entry point and responsibility | Connected consumer |
| --- | --- | --- |
| Camera rotation or perspective | [`cameraVector()` and `project()`](src/components/runtime/geometry.js): world coordinates to camera/screen | [Gallery camera forwarding](src/component-gallery-adapter.js) |
| Reviewed terminal identity or 3D artwork | [`reviewedTerminalGlyph()` and `terminalCompositionHelpers()`](src/components/runtime/terminal-objects.js) and [terminal pedagogy](Documentation/Terminal%20Object%20Audit.md) | [`terminalGlyph()` fallback](src/components/runtime/terminal-objects.js) |
| Relationship paths and animation | [`RELATION_MOTION` and `relationGlyphFrame()`](src/components/runtime/animation.js), [`RELATION_GLYPH_PATHS`](src/components/model/visual-definitions.js) and [`drawRelationGlyph()`](src/components/runtime/geometry.js) | [`drawScene()`](src/components/runtime/geometry.js) |
| Semantic dive navigation and camera transitions | [`semanticDiveCamera()`, `semanticDiveSource()` and `semanticZoom()`](src/components/runtime/navigation.js) | [semantic scene layout](src/components/runtime/semantic-geometry.js) |
| Semantic coordinate systems | [`semanticSpec()` and `semanticProject()`](src/components/runtime/semantic-geometry.js) | [`semanticScene()`](src/components/runtime/semantic-geometry.js) |
| Affect and valence | [`affectStageLayout()`, `valenceBLayout()`](src/components/runtime/semantic-geometry.js) | [`drawAffectModelB()`](src/components/runtime/semantic-geometry.js) |
| Is-space gyroscope | [`isGyroRings()`, `drawIsGyroscope()`](src/components/runtime/semantic-geometry.js) | [`semanticDraw()`](src/components/runtime/semantic-geometry.js) |
| Ought topology and navigation | [`oughtGroupSpec()`, `oughtRootLayout()`](src/components/runtime/semantic-geometry.js) | [`drawOughtNativeStage()`](src/components/runtime/semantic-geometry.js) |
| Scene composition and interaction | [`drawCurrent()`, `drawScene()`](src/components/runtime/geometry.js) and [`semanticScene()`](src/components/runtime/semantic-geometry.js) | [animation frame orchestration](src/components/runtime/animation.js) |

The two runtime files are now separate in [manifest order](src/manifest.json), with `terminal-objects.js` immediately after `geometry.js`. They share the same application bindings and camera. Any further split must preserve load order and be verified against native browser, Gallery and OBS behaviour. The table is an internal navigation map, not a new implementation layer.

### Where to edit

| Concern | Canonical path |
| --- | --- |
| Application shell, resources and manifest | [source directory](src/) |
| Terminal glyph artwork and spatial painter | [terminal-objects.js](src/components/runtime/terminal-objects.js) |
| Native Canvas projection and scene geometry | [geometry.js](src/components/runtime/geometry.js) |
| Semantic layouts | [semantic-geometry.js](src/components/runtime/semantic-geometry.js) |
| Animation clocks, relationship motion profiles and frame choreography | [animation.js](src/components/runtime/animation.js) |
| Authored relationship glyph silhouettes | [visual-definitions.js](src/components/model/visual-definitions.js) |
| OBS presentation layer | [presentation-display.js](src/components/runtime/presentation-display.js) |
| Native Gallery transport | [component-gallery-adapter.js](src/component-gallery-adapter.js) |
| Terminal inventory, semantics and remaining repairs | [Terminal Object Architecture](Documentation/Terminal%20Object%20Audit.md) |
| Release preparation and regression tests | [prepare_release.py](tools/prepare_release.py), [tests](tests/) |
| Qualified Pages output (generated, not editable source) | [generated Triangles artifacts](../../docs/Triangles/) |
| Broader ownership and private Study Guide boundaries | [Visual Sites Living Plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) |

**Permanent capabilities, not migration tasks:** the native 3D camera ([`cameraVector()` and `project(v,camera)`](src/components/runtime/geometry.js)), Canvas renderer, animation/navigation, OBS presentation, Gallery transport and established Pages release pipeline already exist. A flat terminal glyph is an artwork/renderer-integration defect, not evidence that a new 3D engine, camera or publishing platform is needed. Before adding a helper, demonstrate why the existing API cannot meet the requirement and integrate with its real camera state. The reviewed terminal painter passes the host camera through native `projectCameraVector()`; release and Gallery camera regression evidence remain required. The experimental `terminal-3d-primitives.js` (removed from the current tree) is not production authority.

`REVIEWED_TERMINAL_IDENTITIES` in `terminal-objects.js` is the explicit reviewed-terminal registry; `reviewedTerminalGlyph()` dispatches those identities and `terminalCompositionHelpers()` owns shared scene operations. [object-registry.js](src/components/model/object-registry.js) registers detail objects, not these terminal glyphs. Do not create a second glyph registry or a separate Gallery renderer.

## Navigation


### Function-level navigation: 3D terminal change

Follow [native `cameraVector()`, `projectCameraVector()` and `project()`](src/components/runtime/geometry.js) → [`reviewedTerminalGlyph()`](src/components/runtime/terminal-objects.js) → [Gallery adapter camera-state forwarding](src/component-gallery-adapter.js). For meaning and object identity use the [terminal pedagogy reference](Documentation/Terminal%20Object%20Audit.md); for publication use [release preparation](tools/prepare_release.py) and the [Pages workflow](../../.github/workflows/publish-drawing-library.yml). The shared `terminalSpatialPainter()` provides camera-projected XYZ strokes, luminous nodes, shells, arrows, lightly filled faces and selective solids; `terminalCompositionHelpers()` supplies scene-level routes, labels, agents and markers; Ought peer groups and research details consume it in [semantic-geometry.js](src/components/runtime/semantic-geometry.js). This is a navigational chain, not an additional release process.

**Runtime split:** `geometry.js` owns camera, projection, relationship path sampling/Canvas painting and scene composition; `animation.js` owns relationship motion profiles, timing and frame choreography; `visual-definitions.js` owns authored relationship glyph silhouettes; `navigation.js` owns semantic dive transitions; `terminal-objects.js` owns the reviewed terminal registry, spatial painter, shared composition helpers, identity choreography and fallback. The manifest loads terminal objects immediately after geometry in the same shared runtime. Keep a single camera and renderer.

**Local reference-integrity check:** run `python3 Applications/Triangles/tools/check_contextual_navigation.py` from the repository root. The [checker](tools/check_contextual_navigation.py) detects missing local Markdown destinations, drifting line-number anchors and missing declared production symbols in the documented camera, semantic layout, animation and Gallery adapter modules. It does not validate external URLs, runtime invocation or pedagogical quality; inspect actual callers and tests for those questions. This check runs locally and does not require hosted Actions minutes.

### Navigation acceptance examples

Use these examples to verify that contextual navigation reaches the existing owner **before** proposing new code. Each route names a stable function or responsibility; search the linked file for the symbol, then inspect its actual callers and manifest membership. A file link alone is not evidence that a function is invoked.

| Request | First implementation to inspect | Meaning and consumer | Avoid |
| --- | --- | --- | --- |
| Make a terminal object genuinely three-dimensional | [native camera in geometry.js](src/components/runtime/geometry.js) and [reviewed glyphs in terminal-objects.js](src/components/runtime/terminal-objects.js) | [Terminal Object Audit](Documentation/Terminal%20Object%20Audit.md) and [Gallery adapter](src/component-gallery-adapter.js) | Introducing a second camera or promoting the retired `terminal-3d-primitives.js` implementation without consolidation |
| Change semantic position or depth | [`semanticSpec()` and `semanticProject()` in semantic-geometry.js](src/components/runtime/semantic-geometry.js) | [Native camera/projector](src/components/runtime/geometry.js) and [manifest](src/manifest.json) | Treating semantic coordinates as screen pixels |
| Repair motion or transitions | [animation.js](src/components/runtime/animation.js) | [Native renderer](src/components/runtime/geometry.js) and [state](src/components/runtime/state.js) | Adding an independent frame clock |
| Change Gallery camera behaviour | [Gallery adapter](src/component-gallery-adapter.js) | [Native component transport](src/) and [Gallery README](../Triangle%20Gallery/README.md) | Copying glyph painting into Gallery |
| Change OBS glow | [presentation-display.js](src/components/runtime/presentation-display.js) | [Native renderer](src/components/runtime/geometry.js) | Replacing foreground pixels with a second renderer |

**Navigation pass criterion:** starting from the [root task router](../../README.md), [Claude guide](../../CLAUDE.md), [repository Knowledge Web](../../Reasoning/Documentation/Knowledge%20Web.md), [Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md) or this README, the first concrete implementation route for a terminal 3D repair must lead to the production geometry functions above. If it leads to an experimental helper, historical plan or generated page as the editing authority, repair the route at its entry point. This is a documentation check, not a substitute for browser or release verification.

## Operating Instructions


### Start here: change → live website

A request explicitly including **live publication** includes both implementation and publication. Work on source repairs continues independently when publication capability is unavailable; do not conflate source completion with a live release.

1. **Inspect before implementing:** identify the existing canonical subsystem, its entry point, camera/projection, animation, component identities, tests and all consumers. **Reuse the installed subsystem first; do not introduce parallel projection, rendering, camera, transport or publication infrastructure for a local artwork repair.** Then edit the canonical [source directory](src/) files. Gallery uses the shared renderer, not a second artwork implementation.
2. Run the focused tests and repair failures. For a complete standalone release, prepare the existing release candidate on authorised Windows with Python, Node 22 and Edge:

   ```powershell
   python Applications/Triangles/tools/prepare_release.py --output triangle-release-candidate
   ```

   This prepares and verifies the release; **it does not publish**. Use a fresh output directory. The preparation script runs the native browser regression suite, public-data audit, release-hash checks and rollback capture.
3. Publish **only the four qualified generated files** from the candidate into `docs/Triangles/`: `index.html`, `component.html`, `gallery.html`, `release.json`. Preserve their exact bytes and the rollback receipt. On a qualifying main-branch source change, the existing [Windows build workflow](../../.github/workflows/build-triangles-on-change.yml) prepares the candidate and commits the four files; the [Pages workflow](../../.github/workflows/publish-drawing-library.yml) handles publication after the build. Inspect the actual run and its result; do not hand-edit generated HTML.
4. Confirm the Pages deployment and read back the live [Triangles site](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), its release receipt and Gallery route. Verify the intended change plus navigation, animation, reduced motion and OBS query mode. Physical OBS Interact requires the owner's equipment; record it as unverified when unavailable.

**Completion rule:** A source commit, passing unit tests, prepared candidate or queued workflow is **not** a live release. Continue through publication and read-back when the tools permit. Before declaring an execution blocker, discover the existing authorised build workflow, inspect its dispatch mechanism and runner availability, and attempt an available qualified execution route. Never bypass release qualification or substitute unverified generated HTML. If no authorised route is executable, identify the precise blocker and explicitly report **not published**. Do not invent extra approvals or make subjective artwork grading a universal prerequisite. Preserve privacy, rollback and existing live consumers.

For a quick local build only:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

### Execution recovery when a release stalls

1. Inspect the actual repository workflows, runner labels and latest relevant runs rather than assuming an older README describes current automation.
2. Use the existing **standard GitHub-hosted Windows** build/qualification route for this public repository; standard runner compute is free. Preserve the user's no-paid-hosted-minutes constraint. Check whether the connected GitHub tools can dispatch, monitor, download artifacts and commit qualified outputs. A tool that can edit files but cannot dispatch a workflow is not itself a publishing route.
3. If the ordinary route is unavailable, investigate another already-authorised route that runs the **same** preparation, native browser tests, public-data audit and exact-byte publication. Do not invent a second release process, bypass qualification, or alter repository protections merely to make progress.
4. After a qualified build, update exactly the four generated files, confirm the actual Pages deployment and read back live content. Distinguish **source committed**, **release qualified**, **Pages deployed** and **live verified**.
5. Report **not published** only after concrete available execution paths have been checked. State the exact unavailable capability and next executable action. Do not stop at an optional visual-review or approval gate.

## Verification and Completion


### Standalone release acceptance test

Given a terminal-symbol or geometry repair, locate the actual editable source under [`src/`](src/), trace its renderer consumer and Gallery relationship, then run the documented focused checks. Verify the published GitHub Pages result independently after an authorised release. The ICC-System compatibility mirror is not the primary editing location, and a successful public release does not publish the combined Study Guide. A passing test records source identity, affected consumer, test evidence and actual live destination.

## Exceptions and Boundaries


### Boundaries to preserve

- Public Triangles and Gallery share native component identities and rendering; the Gallery owns presentation, not duplicate terminal artwork.
- `docs/Triangles/` contains generated release artifacts. Keep private question banks, learner records and private Study Guide build/publisher out of public Pages.
- Preserve existing URLs, component IDs, camera/navigation, animations, reduced-motion behaviour, OBS query output and rollback. The native transport and existing Canvas projector remain authoritative.
- Use authorised Windows execution and standard GitHub-hosted runners for this public repository; do not consume paid runner minutes without explicit permission.

