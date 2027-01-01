# Terminal Object Architecture and Pedagogy

**Purpose:** Explain how terminal glyphs are authored, why many still look flat, and how to make their geometry, motion and interaction teach the underlying concepts. For build, publishing and live verification, use the [Triangles README](../README.md). This file is a technical reference, **not** a second release checklist.

**Direct code route (search these exact symbols):** [`cameraVector()`](../staged/components/runtime/geometry.js) rotates 3D coordinates → [`projectCameraVector()`](../staged/components/runtime/geometry.js) projects at a caller-owned anchor and scale → [`project()`](../staged/components/runtime/geometry.js) supplies viewport anchoring → [`reviewedTerminalGlyph()`](../staged/components/runtime/terminal-objects.js) paints the 27 reviewed identities → [`terminalGlyph()`](../staged/components/runtime/terminal-objects.js) provides the caller/fallback boundary → [`NativeTriangleGallery.mount()`](../staged/component-gallery-adapter.js) forwards Gallery state. The [Triangles README](../README.md) owns the release process.

## Authoritative implementation

| Concern | Source |
| --- | --- |
| Reviewed terminal identity dispatch and glyph artwork | [terminal-objects.js](../staged/components/runtime/terminal-objects.js) |
| Camera and Canvas projection | [geometry.js](../staged/components/runtime/geometry.js) |
| Semantic layouts and special dimensional models | [semantic-geometry.js](../staged/components/runtime/semantic-geometry.js) |
| Animation clocks and transitions | [animation.js](../staged/components/runtime/animation.js) |
| OBS output | [presentation-display.js](../staged/components/runtime/presentation-display.js) |
| Shared native Gallery component transport | [component-gallery-adapter.js](../staged/component-gallery-adapter.js) |
| Hierarchical detail objects (different registry) | [object-registry.js](../staged/components/model/object-registry.js) |

`REVIEWED_TERMINAL_IDENTITIES` explicitly lists the **27** reviewed terminal identities; `reviewedTerminalGlyph()` dispatches them using `terminalCompositionHelpers()` for common scene operations. `terminalGlyph()` provides one generic compatibility fallback for identities outside that registry, not competing per-identity artwork. The Gallery consumes native components via `TriangleComponentTransport`; do not duplicate glyph artwork there.

## Existing engine first: architecture invariant

The application already has a native 3D camera and perspective projection in [geometry.js](../staged/components/runtime/geometry.js): `cameraVector(v,camera)` and `project(v,camera)`. These are permanent runtime capabilities, not proposed features. Terminal artwork must consume the actual component camera and the existing Canvas pipeline. The Gallery already shares native rendering via `TriangleComponentTransport`. A new terminal geometry helper may organise shapes, but must not own an independent yaw/pitch, perspective equation, renderer or Gallery artwork source. Before implementing any 3D terminal object, trace the actual camera passed into the terminal painter and its host projection; if that path is missing, repair the integration rather than inventing a second camera.

**Current geometry contract:** `terminalSpatialPainter()` uses the existing host camera through `terminalCoordinateContract()`. Every reviewed identity supplies its own XYZ structures, with camera-projected luminous strokes, depth-dependent translucent nodes, selective surfaces and spatial motion. `terminalCompositionHelpers()` owns the shared routes, markers, labels and agent compositions; it does not introduce another renderer. `oughtPeerWorld()` supplies four equal peer anchors for Ought groups; `oughtTerminalModel()` supplies concept-specific scenes for the sixteen research details. Neither owns a second camera or introduces a fifth concept.

## Reviewed terminal inventory

| Family | Identities | Teaching opportunity |
| --- | --- | --- |
| Normative/action | Be, Do, Reason, Desire, Goal, Value | Distinguish states, obligations, reasons, attraction, targets and values |
| Modal | Actuality, Possibility, Necessity | Distinguish what obtains, what can obtain and what holds across accessible contexts |
| Valence | Pleasant, Unpleasant, Neutral | Show direction and intensity without conflating neutrality with absence |
| Affect/body | Neural, Bodily, Felt | Separate neural signalling, bodily change and subjective feeling |
| Social/context | Self, Situation, Others, Context | Show agents, environment, relationships and causal direction |
| Action process | Choice, Planning, Execution, Repetition, Automaticity | Show selecting, anticipating, acting, repeating and cue-driven automatic action |
| Reactive | Orienting, Approach, Defence | Show attention, movement toward and distinct threat responses |

The inventory describes **conceptual families**, not a current visual-quality score. Inspect [terminal-objects.js](../staged/components/runtime/terminal-objects.js) for the current implementation before deciding an object is still flat.

## Five-part object design contract

For every new or revised terminal object, record these five decisions in the implementation or focused tests, not a new tracking document:

1. **Concept:** One sentence defining the idea being taught.
2. **Contrast:** The closest misleading neighbour and the visible distinction (for example, possibility has multiple open futures; choice commits to one).
3. **Geometry:** Explicit world-space objects, relationships, camera-dependent depth and the silhouette that carries meaning. Distinguish world coordinates from local glyph coordinates and screen pixels.
4. **Motion:** The semantic event over time, with a meaningful static or reduced-motion state; avoid movement solely for decoration.
5. **Evidence:** A focused executable assertion for geometry/selection/animation and a native integration check in both standalone Triangles and Gallery. Aesthetic screenshots may refine quality, but are not a universal prerequisite.

**Camera integration status:** The pilot's glyph-local `spatial()` now uses native `projectCameraVector(v3,hostCamera,anchor,scale)` instead of an independent yaw/pitch or perspective equation. This is a source integration repair, not yet a verified production release. Route world-space terminal points through the application's authoritative camera convention and native Canvas projection, using the component's actual camera state. Preserve the component's screen-space anchor and scale without creating a second camera model. Validate that changing host camera orientation changes projected terminal geometry consistently in standalone and Gallery. The obsolete experimental projector and its isolated test were retired; use the single canonical projection implementation.

## Pedagogical design rules

1. **Meaning first:** State what the concept means, what it is *not*, and what the viewer is expected to notice before choosing geometry.
2. **Use depth for meaning:** Put relationships, alternative outcomes, context or causal direction into spatial structure. Do not add depth merely as decoration.
3. **Make motion explanatory:** Use change over time to reveal selection, persistence, feedback, sequence or causality. Avoid generic perpetual spinning that teaches nothing.
4. **Distinguish near-neighbours:** Possibility is not Choice; Necessity is not Actuality; Neural is not Felt; Repetition is not Automaticity. Shared style is fine, but semantics must differ.
5. **Remain readable:** Preserve the concept at small Gallery size, with reduced motion and OBS presentation. Depth, glow and animation cannot replace a clear silhouette.
6. **Preserve integration:** Keep native identities, existing renderer, navigation, hit-testing, animation clocks, Gallery transport and public/private release boundaries.

## Practical repair sequence

Read the current implementation, apply the five-part design contract to the highest-value weak concept, repair the canonical glyph, run available focused checks and commit the improvement; then continue to the next independent weak concept. A missing browser session, unavailable native integration runner or unpublished release does not block further source repairs. Distinguish source evidence from rendered visual evidence, and record unavailable checks accurately. When publication is requested, use the [README's separate qualified source-to-live workflow](../README.md#start-here-change--live-website) after source repairs, without bypassing its existing safeguards. Report a blocked test or release step precisely, rather than treating it as a blocker for unrelated repairs.

## Repair ownership

- `geometry.js`: canonical camera, projection, relationship path sampling/Canvas painting and scene composition.
- `terminal-objects.js`: explicit 27-identity registry, semantic models, shared spatial painter, `terminalCompositionHelpers()`, reviewed glyph compositions and compatibility fallback.
- `semantic-geometry.js`: four-peer Ought group layout, hit targets and sixteen research illustrations; semantic dive transitions live in `navigation.js`.
- `animation.js`: native phase and frame timing, `RELATION_MOTION`, `relationMotion()` and `relationGlyphFrame()` choreography.
- `visual-definitions.js`: authored `RELATION_GLYPH_PATHS` silhouettes consumed by animation and geometry.
- `navigation.js`: `semanticDiveCamera()`, `semanticDiveSource()` and `semanticZoom()` transition ownership.
- `component-gallery-adapter.js`: Gallery camera, timeline and identity forwarding.
- `presentation-display.js`: optional OBS glow.
- `object-registry.js`: existing hierarchical detail records and source companions.

Inspect front and oblique poses, motion and reduced-motion state using the native component. Pixel changes establish rendering activity, not instructional quality; actual appearance must be reviewed in the deployed application. The release receipt identifies the qualified source.
