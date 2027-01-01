# Terminal Object Architecture and Pedagogy

**Purpose:** Explain how terminal glyphs are authored, why many still look flat, and how to make their geometry, motion and interaction teach the underlying concepts. For build, publishing and live verification, use the [Triangles README](../README.md). This file is a technical reference, **not** a second release checklist.

**Direct code route (search these exact symbols):** [`cameraVector()`](../staged/components/runtime/geometry.js) rotates 3D coordinates → [`projectCameraVector()`](../staged/components/runtime/geometry.js) projects at a caller-owned anchor and scale → [`project()`](../staged/components/runtime/geometry.js) supplies viewport anchoring → [`reviewedTerminalGlyph()`](../staged/components/runtime/geometry.js) paints the 27 reviewed identities → [`terminalGlyph()`](../staged/components/runtime/geometry.js) provides the caller/fallback boundary → [`NativeTriangleGallery.mount()`](../staged/component-gallery-adapter.js) forwards Gallery state. The [Triangles README](../README.md) owns the release process.

## Authoritative implementation

| Concern | Source |
| --- | --- |
| Reviewed terminal identity dispatch, glyph artwork and Canvas projection | [geometry.js](../staged/components/runtime/geometry.js) |
| Semantic layouts and special dimensional models | [semantic-geometry.js](../staged/components/runtime/semantic-geometry.js) |
| Animation clocks and transitions | [animation.js](../staged/components/runtime/animation.js) |
| OBS output | [presentation-display.js](../staged/components/runtime/presentation-display.js) |
| Shared native Gallery component transport | [component-gallery-adapter.js](../staged/component-gallery-adapter.js) |
| Hierarchical detail objects (different registry) | [object-registry.js](../staged/components/model/object-registry.js) |

`reviewedTerminalGlyph()` accepts **27** terminal identities. This accepted-name dispatch is the effective reviewed-terminal registry. `terminalGlyph()` also has fallback drawing branches, but those are not a competing editable registry. The Gallery consumes native components via `TriangleComponentTransport`; do not duplicate glyph artwork there.

## Existing engine first: architecture invariant

The application already has a native 3D camera and perspective projection in [geometry.js](../staged/components/runtime/geometry.js): `cameraVector(v,camera)` and `project(v,camera)`. These are permanent runtime capabilities, not proposed features. Terminal artwork must consume the actual component camera and the existing Canvas pipeline. The Gallery already shares native rendering via `TriangleComponentTransport`. A new terminal geometry helper may organise shapes, but must not own an independent yaw/pitch, perspective equation, renderer or Gallery artwork source. Before implementing any 3D terminal object, trace the actual camera passed into the terminal painter and its host projection; if that path is missing, repair the integration rather than inventing a second camera.

**Current integration:** the three-object pilot's local `spatial()` now receives the host camera through the terminal painter and calls native `projectCameraVector()` for rotation and projection. It retains a glyph-local screen anchor/radius through the shared projection function; browser and Gallery camera regressions remain to be executed. The retired experimental projector is not part of the production renderer; keep all terminal projection in native geometry.js.

## Why many objects look 2D

The reviewed glyph painter frequently maps `[x,y]` directly to screen coordinates (`at.x + r*x`, `at.y + r*y`). Its lines, circles and motion remain planar. The existing [`project(v,camera)`](../staged/components/runtime/geometry.js) already handles world coordinates, camera rotation and perspective. Reuse that camera convention rather than introducing a second production projector. **Depth-bearing coordinates alone are not sufficient for good 3D**: visible depth changes, silhouette, overlap, material hierarchy and useful camera motion matter.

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

The inventory describes **conceptual families**, not a current visual-quality score. Inspect [geometry.js](../staged/components/runtime/geometry.js) for the current implementation before deciding an object is still flat.

## Three-object implementation: code committed, publication unverified

The first code pilot changed `Possibility`, `Choice` and `Necessity` in [`reviewedTerminalGlyph()`](../staged/components/runtime/geometry.js) ([commit 8805dcc8](https://github.com/thytabakman-jpg/Personal-Tools/commit/8805dcc8f454945b529db82ba0efd5389b025586)).

| Object | Intended spatial semantics | Review question |
| --- | --- | --- |
| Possibility | Multiple distinct 3D branches remain available | Are alternatives legible without implying a selected one? |
| Choice | The same alternatives remain visible, with one committed path | Does selection read as an action, not merely a brighter option? |
| Necessity | A stable invariant appears across spatially different contexts | Can the viewer recognise the same proposition in each context? |

**Known limitation:** This pilot now uses the host camera vector, but its glyph-local screen scaling and full browser behaviour have not been independently verified. The production manifest uses native geometry.js for projection; validate that path before expanding the family. The code commit alone does **not** prove a published release.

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

Read the current implementation, apply the five-part design contract to the highest-value weak concept, repair the canonical glyph, run focused and native integration tests, and complete the [README's source-to-live workflow](../README.md). Use browser captures for appearance review when available, but do not block a demonstrated code fix solely because a browser session is unavailable. If a real test or release step fails, fix the failure or report the exact blocker.

**Current known work:** The 27-object source inventory is complete; the three-object pilot is committed; isolated geometry tests exist; the pilot's production qualification and live publication have not been established in this audit. Recheck Git commits, generated release hashes and the actual website rather than treating this paragraph as an evergreen status.

## Source-confirmed 3D repair triage (2027-01-01)

**Cleanup decision:** The unused `staged/components/runtime/terminal-3d-primitives.js` experiment and its sole dedicated test `tests/terminal-3d-primitives.test.cjs` were removed after verifying the production manifest excludes the helper. Their standalone geometric assertions were not production renderer tests; retain canonical camera tests and native Gallery integration checks.

This table distinguishes **code inspection** from browser visual QA. It is not a claim that the current live Pages release contains the latest staged source. The canonical reviewed-name dispatch in `geometry.js` is the inventory; no additional registry is needed.

| Source implementation | Reviewed identities | Confirmed geometry path | Next independently useful repair |
| --- | --- | --- | --- |
| Modal pilot | Possibility, Choice, Necessity | `spatialLine`, `spatialLoop`, `spatialNode` via native `projectCameraVector` | Verify host-camera rotation in native and Gallery; then add depth-aware overlap and surface cues without changing modal semantics. |
| Flat reviewed glyphs | Be, Do, Reason, Actuality, Desire, Goal, Value, Pleasant, Unpleasant, Neutral, Neural, Bodily, Felt, Self, Situation, Others, Planning, Execution, Context, Repetition, Automaticity, Orienting, Approach, Defence | Reviewed painter's `p([x,y])` screen-space transform and 2D `stroke/dot/ring/poly/agent` helpers | Convert by semantic family, preserving existing identities and fallback behaviour; do not merely extrude decorative outlines. |

**Meaningful distinction:** 3D world coordinates alone are insufficient for volume. The native pilot currently paints projected lines, loops and filled circles; these can remain visually wireframe-like. A shared surface painter, if justified, must reuse `cameraVector`/`projectCameraVector`, support far-to-near ordering and meaningful occlusion, and respect small Gallery previews. It must not introduce a separate camera, animation clock or Gallery renderer.

**Source-level acceptance checks:** (1) Rotate the host camera and verify actual projected depth changes; (2) verify an object's foreground/background order across viewpoints; (3) verify a static/reduced-motion pose communicates the intended concept; (4) verify native/Gallery identity and camera parity; (5) verify OBS does not modify foreground pixels. Browser captures and the live release receipt are required before claiming visual-quality or deployed-state verification.

**Repair ownership:** `geometry.js` owns terminal shapes and native projection; `animation.js` owns shared phase/frame timing; `semantic-geometry.js` owns other semantic stages, not the reviewed terminal registry; `component-gallery-adapter.js` forwards Gallery camera/timeline state; `presentation-display.js` owns optional OBS glow; `object-registry.js` owns hierarchical detail records, not reviewed glyphs; the redundant experimental projector was retired. Do not reintroduce a duplicate camera.
