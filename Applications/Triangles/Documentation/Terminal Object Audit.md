# Terminal Object Architecture and Pedagogy

**Purpose:** Explain how terminal glyphs are authored and how to assess whether their geometry, motion and interaction teach the underlying concepts. Earlier flatness findings are not evidence of the current rendered quality; inspect the latest named artwork and rendered output before assigning a visual defect. For build, publishing and live verification, use the [Triangles README](../README.md). This file is a technical reference, **not** a second release checklist.

**Direct code route (search these exact symbols):** [`cameraVector()`](../src/components/runtime/geometry.js) rotates 3D coordinates → [`projectCameraVector()`](../src/components/runtime/geometry.js) projects at a caller-owned anchor and scale → [`project()`](../src/components/runtime/geometry.js) supplies viewport anchoring → [`paintTerminalObject()`](../src/components/runtime/object-definitions.js) selects the named artwork → [`reviewedTerminalGlyph()`](../src/components/runtime/object-rendering.js) supplies shared terminal composition → [`terminalGlyph()`](../src/components/runtime/object-rendering.js) provides the caller/fallback boundary → [`NativeTriangleGallery.mount()`](../src/component-gallery-adapter.js) forwards Gallery state. The [Triangles README](../README.md) owns the release process.

**Scope:** This audit covers the 27 reviewed terminal identities only. It is not the inventory of all individual 3D objects. For the full collection, including semantic artwork and Ought details, start with the [all-object ownership route](../README.md#all-3d-objects-ownership-and-scope) and inspect the current code.

## Authoritative implementation

| Concern | Source |
| --- | --- |
| Terminal identity contracts and dispatch | [object-definitions.js](../src/components/runtime/object-definitions.js) |
| Individual artwork and shared composition | Named `*-object.js` files and [object-rendering.js](../src/components/runtime/object-rendering.js) |
| Camera and Canvas projection | [geometry.js](../src/components/runtime/geometry.js) |
| Semantic layouts and special dimensional models | [semantic-geometry.js](../src/components/runtime/semantic-geometry.js) |
| Animation clocks and transitions | [animation.js](../src/components/runtime/animation.js) |
| OBS output | [presentation-display.js](../src/components/runtime/presentation-display.js) |
| Shared native Gallery component transport | [component-gallery-adapter.js](../src/component-gallery-adapter.js) |
| Hierarchical detail objects (different registry) | [object-registry.js](../src/components/model/object-registry.js) |

`REVIEWED_TERMINAL_IDENTITIES` explicitly lists the **27** reviewed terminal identities; `paintTerminalObject()` in `object-definitions.js` dispatches to their named painters. `reviewedTerminalGlyph()` in `object-rendering.js` supplies shared composition through `terminalCompositionHelpers()`. `terminalGlyph()` provides one generic compatibility fallback for identities outside that registry, not competing per-identity artwork. The Gallery consumes native components via `TriangleComponentTransport`; do not duplicate glyph artwork there.

## Existing engine first: architecture invariant

The application already has a native 3D camera and perspective projection in [geometry.js](../src/components/runtime/geometry.js): `cameraVector(v,camera)` and `project(v,camera)`. These are permanent runtime capabilities, not proposed features. Terminal artwork must consume the actual component camera and the existing Canvas pipeline. The Gallery already shares native rendering via `TriangleComponentTransport`. A new terminal geometry helper may organise shapes, but must not own an independent yaw/pitch, perspective equation, renderer or Gallery artwork source. Before implementing any 3D terminal object, trace the actual camera passed into the terminal painter and its host projection; if that path is missing, repair the integration rather than inventing a second camera.

**Current geometry contract:** `objectSpatialPainter()` uses the existing host camera through `terminalCoordinateContract()`. Every reviewed identity supplies its own XYZ structures, with camera-projected luminous strokes, depth-dependent translucent nodes, selective surfaces and spatial motion. `terminalCompositionHelpers()` owns the shared routes, markers, labels and agent compositions; it does not introduce another renderer. `oughtPeerWorld()` supplies four equal peer anchors for Ought groups; `oughtTerminalModel()` supplies concept-specific scenes for the sixteen research details. Neither owns a second camera or introduces a fifth concept.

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

The inventory describes **conceptual families**, not a current visual-quality score. Inspect the named artwork files and [object-definitions.js](../src/components/runtime/object-definitions.js) for the current implementation before deciding an object is still flat.

## Executable terminal contract checks

Run `node Applications/Triangles/tests/test_terminal_object_contract.js`
from the repository root. This zero-dependency Node test validates the 27
identity names, motion-scale coverage, shared XYZ arc-length sampling,
Planning/Execution route continuity, modal branch contracts, Necessity
contexts and six stable Defence response frames. It runs without a browser,
camera or Canvas and cannot substitute for visual, Gallery, OBS or live Pages
qualification. Each artwork painter receives the single scene-state object constructed by
`reviewedTerminalGlyph()`; individual artwork remains unique.

## Scene-state ownership and dispatch

`reviewedTerminalGlyph()` creates the native-camera painter, composition helpers and motion context once per render. `paintTerminalObject()` in [object-definitions.js](../src/components/runtime/object-definitions.js) selects the named artwork painter and passes it the same state. The generic `terminalGlyph()` fallback is reserved for unreviewed identities.

Do not add a second camera, Gallery renderer or source of identity-specific artwork.

## Mathematical route contract

`terminalArcDistances(points)` accepts a finite, consistently dimensioned
2D or XYZ polyline with at least two points and no repeated consecutive
waypoints. It rejects malformed, zero-length and non-finite paths before
normalisation. The returned cumulative distances start at zero, increase
strictly and finish at one.

`actionSpatialPoint(points, distances, progress)` samples those normalised
distances, clamps finite progress outside [0, 1] to the endpoints and rejects
non-finite progress or malformed distance arrays. The same route is used by
Planning and Execution. Keep this maths independent of camera and Canvas.

The zero-dependency terminal contract test covers invalid geometry, strict
distance ordering, endpoint clamping and finite intermediate samples. This
tests mathematical integrity, not visual or live publication quality.

## Stage 4: individual source review, all 27 identities

This is a **source-level review**, not a claim that 27 objects have passed
visual inspection in a browser or OBS. Each identity was traced to its
existing family case and checked for its distinct conceptual/geometry
intent. The executable contract test verifies exactly one reviewed case
per identity. No generic artwork substitutions are permitted.

| Identity | Owner | Individual geometry/concept review | Outcome |
|---|---|---|---|
| Be | Concepts | Current/ideal anchor separation; ring depth | Retain two anchors and discrepancy |
| Do | Concepts | Gate, actor and directed route | Retain gate between actor and outcome |
| Reason | Concepts | Two premises converge into conclusion | Retain premise colour and distinctness |
| Actuality | Concepts | Single volumetric realised state | Retain three orthogonal meridians |
| Possibility | Concepts | Three uncommitted modal branches | Retain unselected endpoints |
| Necessity | Concepts | Invariant repeated across contexts | Retain context depth |
| Desire | Concepts | Attraction route and weaker impulses | Remove redundant cycle of normalised progress |
| Goal | Concepts | Goal target, forming shell, travel | Retain goal versus desire distinction |
| Value | Concepts | Faceted depth-sorted guiding crystal | Retain normal-based lighting |
| Pleasant | Experience | Positive end of valence field | Retain distinct polarity |
| Unpleasant | Experience | Negative end of valence field | Retain distinct polarity |
| Neutral | Experience | Neutral midpoint of valence field | Retain midpoint marker |
| Self | Experience | Focal agent with peripheral directions | Retain self-reference |
| Situation | Experience | Actor, barrier, detour and outcome | Retain obstacle and detour |
| Others | Experience | Two agents with reciprocal routes | Retain plural reciprocity |
| Neural | Experience | Connected neuron and bent axon | Sheath alignment repaired in prior Stage 4 commit |
| Bodily | Experience | Five spatial physiological channels | Clamp negative/inverted radial excursions |
| Felt | Experience | Subjective intensity within awareness | Retain distinct subjective field |
| Choice | Experience | Modal fork with one committed option | Retain distinction from Possibility |
| Planning | Actions | Anticipated dashed route | Retain shared XYZ distance model |
| Execution | Actions | Completed route and moving agent | Retain shared XYZ distance model |
| Context | Actions | Distributed context and focal response | Retain contextual anchors |
| Repetition | Actions | Three separated episodes | Retain independent episode phases |
| Automaticity | Actions | Cue and rapid learned response | Retain cue-first ordering |
| Orienting | Actions | Attention moves, agent stays | Retain stationary agent |
| Approach | Actions | Agent travels toward stimulus | Retain moving agent |
| Defence | Actions | Six organism-threat responses | Retain six distinct stable poses |

**Cross-object checks:** All 27 have one case owner; Pleasant, Unpleasant
and Neutral share one authored valence case without losing their individual
identities. Shared XYZ arc length and modal/context/defence models have
contract tests. The Desire motion cleanup avoids a redundant wrap of an
already normalised phase. The Bodily channel radius is now bounded away
from negative/inverted radial geometry. Neural myelin follows its bent
axon from the preceding repair.

**Not yet visually certified:** rotated native-camera views, miniature
legibility, expanded views, reduced-motion screenshots, Gallery parity and
OBS for every identity. These require actual rendered visual inspection,
not a source-level assertion. Treat any visual grade as pending until
those checks are performed.

## Individual geometry repair: Neural

The Neural identity retains its authored dendrites, soma, hillock, axon,
myelin and terminals. Myelin boundaries are authored as X positions along
the axon. The renderer now interpolates each boundary on its actual XYZ
polyline segment and retains intermediate axon bends inside each sheath.
The prior mapping treated X positions as fractions of cumulative arc
length, shifting internodes away from the intended anatomical positions.
The action-potential pulse still uses true XYZ arc length, independently
of sheath placement. No other identity's artwork was altered.

## Identity and artwork navigation

[object-definitions.js](../src/components/runtime/object-definitions.js) owns the 27 identity contracts and `paintTerminalObject()` dispatch. Named `*-object.js` files own their individual artwork. [object-geometry.js](../src/components/runtime/object-geometry.js) owns shared spatial models and painting primitives; [object-rendering.js](../src/components/runtime/object-rendering.js) composes paint state and provides the fallback.

For each identity, retain its meaning, XYZ geometry, motion, labels and reduced-motion pose. Check small and expanded views, camera rotation and the shared standalone, Gallery and OBS consumers. Static source inspection alone cannot establish visual quality.

## Terminal object visual quality standard

**Scope:** All 27 `REVIEWED_TERMINAL_IDENTITIES` in the canonical renderer, in the standalone site and in the Gallery's individual-object inspector. **Value** and **Felt** are useful reference examples, not interchangeable shape templates or automatic A grades. Meaningful spatial construction is mandatory; a solid crystal is not mandatory for every concept.

**Acceptance criteria for each identity:**

1. **Meaning and contrast:** Its visual structure identifies the concept and distinguishes the nearest misleading neighbour without relying on the caption alone.
2. **Real spatial structure:** World-space XYZ coordinates encode meaningful relationships. A full 360° yaw inspection, including edge-on and rear views, preserves a readable, non-accidentally-flat silhouette. A deliberate planar feature may remain planar when the *whole object* still communicates its depth honestly.
3. **One native camera:** The Gallery's isolated glyph uses `installTriangleIsolatedView()` in [component-isolated-view.js](../src/component-isolated-view.js), passes its camera to `reviewedTerminalGlyph()`, and does **not** apply the planar canvas transform to glyphs. The [component bridge](../src/component-native-bridge.js) selects `glyph:<identity>` in isolated mode; [component-gallery-adapter.js](../src/component-gallery-adapter.js) forwards camera, timeline and identity. No duplicate Gallery painter.
4. **Holographic readability:** Thin luminous strokes, controlled transparency, selective faces, legible near/far overlap and restrained glow. Do not inflate geometry into heavy opaque solids merely to claim 3D.
5. **Explanatory motion:** Animation reveals the intended psychological process; pause, restart, reduced motion and a static frame preserve the core meaning.
6. **Individual inspection and publication:** The card and Inspect view display the named object, not its enclosing Triangle; drag, yaw, pitch and time controls act on that object. Verify the actual qualified live Gallery and standalone renderer after publication. A green workflow proves build success, not a human-observed 360° appearance.

**Apply to the full inventory:** Use the existing inventory above as the exact coverage list. For each identity, inspect its current `case` and closest contrast, exercise front/side/rear yaw and a tilted view in the *individual* Gallery inspector, inspect reduced motion and the native standalone renderer, and repair only evidenced failures in the owning canonical source. Distinguish code inspection, executable checks and observed live visuals in the final report. Reuse existing tests; do not add a test for every glyph or create a separate status ledger. A common camera fix applies to all glyphs, but it does not certify every glyph's geometry. No blanket A grade without actual visual evidence.

**Reference behaviour:** Value's faceted directional crystal demonstrates a stable guiding principle amid changing choices. Felt's inner sensation, surrounding awareness and connecting direction demonstrate depth without a faceted solid. Both use the shared camera and individual-object renderer. Other concepts require their own semantic geometry, not copies of either reference.

## Five-part object design contract

For every new or revised terminal object, record these five decisions in the implementation or focused tests, not a new tracking document:

1. **Concept:** One sentence defining the idea being taught.
2. **Contrast:** The closest misleading neighbour and the visible distinction (for example, possibility has multiple open futures; choice commits to one).
3. **Geometry:** Explicit world-space objects, relationships, camera-dependent depth and the silhouette that carries meaning. Distinguish world coordinates from local glyph coordinates and screen pixels.
4. **Motion:** The semantic event over time, with a meaningful static or reduced-motion state; avoid movement solely for decoration.
5. **Evidence:** A focused executable assertion for geometry/selection/animation and a native integration check in both standalone Triangles and Gallery. Aesthetic screenshots may refine quality, but are not a universal prerequisite.

**Camera integration design:** The native Gallery camera path forwards the isolated camera to the canonical painter rather than applying a glyph-only planar transform. Verify this against the current adapter, isolated view and qualified release before asserting a particular deployment is live; full visual inspection of all 27 identities is a separate task. The glyph-local `spatial()` now uses native `projectCameraVector(v3,hostCamera,anchor,scale)` instead of an independent yaw/pitch or perspective equation. This integration is part of the qualified public source; visual acceptance remains an individual-object review. Route world-space terminal points through the application's authoritative camera convention and native Canvas projection, using the component's actual camera state. Preserve the component's screen-space anchor and scale without creating a second camera model. Validate that changing host camera orientation changes projected terminal geometry consistently in standalone and Gallery. The obsolete experimental projector and its isolated test were retired; use the single canonical projection implementation.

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
- `object-definitions.js`: identity contracts and artwork dispatch.
- `object-geometry.js`: shared spatial models, motion parameters and painter.
- `object-rendering.js`: shared composition, motion context and fallback.
- `semantic-geometry.js`: four-peer Ought group layout, hit targets and sixteen research illustrations; semantic dive transitions live in `navigation.js`.
- `animation.js`: native phase and frame timing, `RELATION_MOTION`, `relationMotion()` and `relationGlyphFrame()` choreography.
- `visual-definitions.js`: authored `RELATION_GLYPH_PATHS` silhouettes consumed by animation and geometry.
- `navigation.js`: `semanticDiveCamera()`, `semanticDiveSource()` and `semanticZoom()` transition ownership.
- `component-gallery-adapter.js`: Gallery camera, timeline and identity forwarding.
- `presentation-display.js`: optional OBS glow.
- `object-registry.js`: existing hierarchical detail records and source companions.

Inspect front and oblique poses, motion and reduced-motion state using the native component. Pixel changes establish rendering activity, not instructional quality; actual appearance must be reviewed in the deployed application. The release receipt identifies the qualified source.
