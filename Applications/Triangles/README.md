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

### All 3D objects: ownership and scope

For a request about **all 3D objects**, cover the full individual object collection, including terminal identities, Is, Ought, Thoughts artwork, affect objects and Ought details. The 27 reviewed terminal identities are only one subset. Inspect [object-definitions.js](src/components/runtime/object-definitions.js), including `object3DInventory()` and `object3DRecord()`, and trace actual renderers, graph data and consumers. The inventory also includes graph or scene identities; it is a discovery index, not proof that every entry has individual artwork or a complete reviewed contract.

The 27 terminal identities have named artwork files; other objects may have named files, share artwork or be drawn within scene code. [object-rendering.js](src/components/runtime/object-rendering.js), [object-geometry.js](src/components/runtime/object-geometry.js), [geometry.js](src/components/runtime/geometry.js) and [semantic-geometry.js](src/components/runtime/semantic-geometry.js) supply shared rendering, camera or scene context. For sharing code for improvement or execution, include the relevant dependencies and application context; individual artwork files are not standalone. Do not describe the terminal subset as the full object collection. The [terminal audit](Documentation/Terminal%20Object%20Audit.md) applies to that subset only.

### Terminal-object assessment: find the right tools first

For a request to grade, improve or repair all terminal objects, distinguish **assessment** from **implementation**. Start with the [Terminal Object Architecture and Pedagogy](Documentation/Terminal%20Object%20Audit.md) for the 27-identity inventory, five-part design contract and close conceptual contrasts. Use the [native Pedagogy specification](../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [native tool-selection route](../../Reasoning/Documentation/Operations.md#personal-tools-native-reasoning-tool-routes) for the actual assessment method and availability. Do not represent a manual review as execution of a native tool. If the user requests “RTC”, identify and verify its exact current specification before claiming an RTC grade; there is no verified `RTC Specification.md` at the standard Tool Specifications path.

Inspect each identity in [the canonical glyph registry](src/components/runtime/object-definitions.js) through [the native camera](src/components/runtime/geometry.js) and [Gallery adapter](src/component-gallery-adapter.js). Record conceptual distinctions, meaningful XYZ depth, semantic motion, reduced-motion legibility and the rendered result separately. Source code that constructs 3D points does **not** alone prove the object looks or teaches in 3D. Repair only demonstrated weaknesses in the existing shared renderer, then use [the existing release procedure](#start-here-change--live-website) when publication is part of the request. Do not add a second camera, a new workflow or a separate Gallery glyph implementation.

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
| [Documentation/](Documentation/) | [Terminal Object Audit](Documentation/Terminal%20Object%20Audit.md) explains terminal identities; [Release and Verification](Documentation/Release%20and%20Verification.md) owns qualification, publication and recovery. |
| [src/components/](src/components/) | Runtime, model, education, map and styles assembled in [manifest order](src/manifest.json). |
| [src/data/](src/data/) and [markup/](src/markup/) | Visual data and HTML fragments used by the builder. |
| [src/](src/) root files | The manifest and shell define assembly; the component bridge, transport, isolated view and Gallery adapter connect consumers; diagram and companion files provide shared data and behaviour. |
| [tests/](tests/) | Focused model and geometry tests plus Gallery lifecycle and browser component tests. Inspect the relevant test before changing behaviour. |
| [tools/](tools/) | [build.py](tools/build.py) builds locally; [prepare_release.py](tools/prepare_release.py) qualifies a candidate; the remaining scripts support Gallery preview, release source and catalogue, public export, output and navigation checks. |

The `src/` directory is the canonical editable application source. [build.py](tools/build.py) resolves it by path, and the manifest lists its component inputs. Trace these references and downstream consumers before moving files.

Inspector source navigation: the [Gallery README](../Triangle%20Gallery/README.md) owns the inspector DOM/control mapping and CSS boundaries; the native adapter and isolated view own transport and projection respectively.

The [Gallery application](../Triangle%20Gallery/README.md) owns its interface, geometric form categories and independent semantic role filters; it consumes the shared renderer without defining new native identities. Triangle frames, other standalone 3D compositions and standalone line/relationship objects are Gallery presentation categories, not renderer type contracts. [docs/Triangles/](../../docs/Triangles/) holds qualified generated Pages artifacts. ICC-System retains separate private Study Guide compatibility inputs and deployment. Before changing paths, trace those consumers, the build scripts, manifests and workflows; preserve their existing contracts.

The [Gallery catalogue](../Triangle%20Gallery/Triangle%20Gallery%20Catalogue.js) owns the visible order and category membership. The native Gallery preview builder embeds it into the interface.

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
| Reviewed terminal identity or 3D artwork | [`reviewedTerminalGlyph()` and `terminalCompositionHelpers()`](src/components/runtime/object-rendering.js) and [terminal pedagogy](Documentation/Terminal%20Object%20Audit.md) | [`terminalGlyph()` fallback](src/components/runtime/object-rendering.js) |
| Relationship paths and animation | [`RELATION_MOTION` and `relationGlyphFrame()`](src/components/runtime/animation.js), [`RELATION_GLYPH_PATHS`](src/components/model/visual-definitions.js) and [`drawRelationGlyph()`](src/components/runtime/geometry.js) | [`drawScene()`](src/components/runtime/geometry.js) |
| Semantic dive navigation and camera transitions | [`semanticDiveCamera()`, `semanticDiveSource()` and `semanticZoom()`](src/components/runtime/navigation.js) | [semantic scene layout](src/components/runtime/semantic-geometry.js) |
| Semantic coordinate systems | [`semanticSpec()` and `semanticProject()`](src/components/runtime/semantic-geometry.js) | [`semanticScene()`](src/components/runtime/semantic-geometry.js) |
| Affect and valence | [`affectStageLayout()`, `valenceBLayout()`](src/components/runtime/affect-object.js) | [`drawAffectModelB()`](src/components/runtime/affect-object.js) |
| Is-space gyroscope | [`isGyroRings()`, `drawIsGyroscope()`](src/components/runtime/is-object.js) | [`semanticDraw()`](src/components/runtime/semantic-geometry.js) |
| Ought topology and navigation | [`oughtGroupSpec()`, `oughtRootLayout()`](src/components/runtime/semantic-geometry.js) | [`drawOughtNativeStage()`](src/components/runtime/semantic-geometry.js) |
| Scene composition and interaction | [`drawCurrent()`, `drawScene()`](src/components/runtime/geometry.js) and [`semanticScene()`](src/components/runtime/semantic-geometry.js) | [animation frame orchestration](src/components/runtime/animation.js) |

The runtime shares bindings and one camera. Preserve [manifest order](src/manifest.json) when moving code; verify the affected standalone, Gallery and OBS consumers.

### Where to edit

For component interfaces, follow [Gallery adapter](src/component-gallery-adapter.js) (identity, mount, render, disposal) → [transport](src/component-transport.js) (validation, handshake, controller) → [isolated view](src/component-isolated-view.js) (state, timeline, camera, paint). For Gallery assembly, [native preview builder](tools/build_native_gallery_preview.py) embeds the Gallery-owned interface and styles; [release preparation](tools/prepare_release.py) validates inputs, assembles pages, qualifies the browser and captures rollback data.

| Concern | Canonical path |
| --- | --- |
| Application shell, resources and manifest | [source directory](src/) |
| Terminal dispatch and shared composition | [object-definitions.js](src/components/runtime/object-definitions.js) dispatches artwork; [object-rendering.js](src/components/runtime/object-rendering.js) composes the shared paint state; artwork lives in the named `*-object.js` files in [runtime](src/components/runtime/) |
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

[object-definitions.js](src/components/runtime/object-definitions.js) lists the 27 reviewed terminal identities. [object-rendering.js](src/components/runtime/object-rendering.js) composes the paint state for each named artwork file; [Pleasant](src/components/runtime/pleasant-object.js), [Unpleasant](src/components/runtime/unpleasant-object.js) and [Neutral](src/components/runtime/neutral-object.js) own their distinct markers and share the axis frame in [valence-object.js](src/components/runtime/valence-object.js). The shared camera and spatial painter remain in [geometry.js](src/components/runtime/geometry.js) and [object-geometry.js](src/components/runtime/object-geometry.js).

## Navigation

### Function-level navigation: 3D terminal change

Follow [native `cameraVector()`, `projectCameraVector()` and `project()`](src/components/runtime/geometry.js) → [`reviewedTerminalGlyph()`](src/components/runtime/object-rendering.js) → [Gallery adapter camera-state forwarding](src/component-gallery-adapter.js). For meaning and object identity use the [terminal pedagogy reference](Documentation/Terminal%20Object%20Audit.md); for publication use [release preparation](tools/prepare_release.py) and the [Pages workflow](../../.github/workflows/publish-drawing-library.yml). The shared `objectSpatialPainter()` in [object-geometry.js](src/components/runtime/object-geometry.js) provides camera-projected XYZ strokes, luminous nodes, shells, arrows, lightly filled faces and selective solids; `terminalCompositionHelpers()` supplies scene-level routes, labels, agents and markers; Ought peer groups and research details consume it in [ought-object.js](src/components/runtime/ought-object.js) and the [Ought detail files](src/components/runtime/). This is a navigational chain, not an additional release process.

**Runtime split:** [geometry.js](src/components/runtime/geometry.js) owns camera and scene composition; [object-geometry.js](src/components/runtime/object-geometry.js) owns shared spatial drawing; [object-rendering.js](src/components/runtime/object-rendering.js) owns terminal shared composition; object-definitions.js owns artwork dispatch. Artwork is in named object files, loaded through the [manifest](src/manifest.json).

**Local reference-integrity check:** run `python3 Applications/Triangles/tools/check_contextual_navigation.py` from the repository root. The [checker](tools/check_contextual_navigation.py) detects missing local Markdown destinations, drifting line-number anchors and missing declared production symbols in the documented camera, semantic layout, animation and Gallery adapter modules. It does not validate external URLs, runtime invocation or pedagogical quality; inspect actual callers and tests for those questions. This check runs locally and does not require hosted Actions minutes.

### Navigation acceptance examples

Use these examples to verify that contextual navigation reaches the existing owner **before** proposing new code. Each route names a stable function or responsibility; search the linked file for the symbol, then inspect its actual callers and manifest membership. A file link alone is not evidence that a function is invoked.

| Request | First implementation to inspect | Meaning and consumer | Avoid |
| --- | --- | --- | --- |
| Make a terminal object genuinely three-dimensional | [native camera in geometry.js](src/components/runtime/geometry.js) and [reviewed glyphs in object-rendering.js](src/components/runtime/object-rendering.js) | [Terminal Object Audit](Documentation/Terminal%20Object%20Audit.md) and [Gallery adapter](src/component-gallery-adapter.js) | Introducing a second camera or promoting the retired `terminal-3d-primitives.js` implementation without consolidation |
| Change semantic position or depth | [`semanticSpec()` and `semanticProject()` in semantic-geometry.js](src/components/runtime/semantic-geometry.js) | [Native camera/projector](src/components/runtime/geometry.js) and [manifest](src/manifest.json) | Treating semantic coordinates as screen pixels |
| Repair motion or transitions | [animation.js](src/components/runtime/animation.js) | [Native renderer](src/components/runtime/geometry.js) and [state](src/components/runtime/state.js) | Adding an independent frame clock |
| Change Gallery camera behaviour | [Gallery adapter](src/component-gallery-adapter.js) | [Native component transport](src/) and [Gallery README](../Triangle%20Gallery/README.md) | Copying glyph painting into Gallery |
| Change OBS glow | [presentation-display.js](src/components/runtime/presentation-display.js) | [Native renderer](src/components/runtime/geometry.js) | Replacing foreground pixels with a second renderer |

**Navigation pass criterion:** starting from the [root task router](../../README.md), [Claude guide](../../CLAUDE.md), [repository Knowledge Web](../../Reasoning/Documentation/Knowledge%20Web.md), [Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md) or this README, the first concrete implementation route for a terminal 3D repair must lead to the production geometry functions above. If it leads to an experimental helper, historical plan or generated page as the editing authority, repair the route at its entry point. This is a documentation check, not a substitute for browser or release verification.

## Operating Instructions

### Start here: change → live website

Follow the [release and verification procedure](Documentation/Release%20and%20Verification.md#start-here-change--live-website) for qualification, publication and live checks. A source commit or queued workflow is not a live release.

### Execution recovery when a release stalls

Use the [release recovery route](Documentation/Release%20and%20Verification.md#execution-recovery-when-a-release-stalls) to inspect the current workflow and identify the exact blocker. For this public application the documented default is standard free GitHub-hosted Windows; a queued self-hosted job without an eligible online runner is a runner-routing defect, not evidence of release qualification. Never change `runs-on` from a generic cost preference without checking eligibility and the actual queue.

## Verification and Completion

### Standalone release acceptance test

Use the [standalone acceptance test](Documentation/Release%20and%20Verification.md#standalone-release-acceptance-test) and report source, qualification, deployment and live verification separately.

## Unified 3D object ownership (migration contract)

Every authored individual 3D object belongs to **one conceptual object collection**, whether or not it is clickable, a terminal leaf, a semantic stage, a miniature, or an expanded view. Clickability, depth in the graph, and historical renderer family are **not** ownership criteria. An individual object may be composed of several primitives; a scene may contain multiple individual objects.

[object-definitions.js](src/components/runtime/object-definitions.js) owns graph identity contracts. Named terminal artwork files include [neural-object.js](src/components/runtime/neural-object.js). The sixteen Ought details each have an identity-specific `ought-*-detail.js` owner in [runtime](src/components/runtime/). They reuse ten geometric illustrations in [ought-detail-geometry.js](src/components/runtime/ought-detail-geometry.js) and are dispatched by exact record ID in [object-definitions.js](src/components/runtime/object-definitions.js). [is-object.js](src/components/runtime/is-object.js) owns the Is gyroscope; [thoughts-product-object.js](src/components/runtime/thoughts-product-object.js) owns the Thoughts product artwork. [ought-object.js](src/components/runtime/ought-object.js) owns Ought peer artwork, while [affect-object.js](src/components/runtime/affect-object.js) owns shared affect artwork. Scene navigation and interaction remain in semantic-geometry.js.

**Target contract:** A canonical inventory and uniform object-definition contract must cover *all* authored individual 3D objects, not just the 27 reviewed leaves. Each definition identifies its concept, semantic invariants, world-space geometry, motion, paint/labels, and miniature/expanded behaviour where applicable. Each authored terminal or Ought detail identity has a named file; shared mathematical shapes remain in their common owner. Shared rendering capabilities and the camera must be reused, while conceptual geometry remains distinct.

**Safe migration order:**
1. Inventory every authored individual 3D object across semantic and terminal paths; distinguish scene/stage infrastructure from object artwork and preserve identities and graph topology.
2. Introduce one authoritative object registry/contract and parity tests that cover semantic and terminal objects, including non-clickable objects.
3. Move object-specific artwork behind the common contract in small, independently testable batches. Keep scene composition, hit registration and education panels in their existing ownership domains until their consumers are verified.
4. Remove superseded dispatch and duplicated painting logic **only after** source, standalone, Gallery, OBS, hit-test, reduced-motion and visual parity checks pass. Preserve native camera and publication contracts.

**Acceptance:** No 3D object is excluded for being non-clickable; no second camera or Gallery-only renderer is introduced; Is/Ought and terminal artwork use the same technical 3D capabilities without being forced into identical shapes; semantic invariants, interaction, labels and release behaviour remain intact. Documentation of this target does **not** imply that the code migration or publication is complete.

## Exceptions and Boundaries

### Boundaries to preserve

- Public Triangles and Gallery share native component identities and rendering; the Gallery owns presentation, not duplicate terminal artwork.
- `docs/Triangles/` contains generated release artifacts. Keep private question banks, learner records and private Study Guide build/publisher out of public Pages.
- Preserve existing URLs, component IDs, camera/navigation, animations, reduced-motion behaviour, OBS query output and rollback. The native transport and existing Canvas projector remain authoritative.
- Use authorised Windows execution and standard GitHub-hosted runners for this public repository; do not consume paid runner minutes without explicit permission.

