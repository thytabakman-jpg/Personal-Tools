# Triangle Gallery application source

**For agents entering through this document:**

## Starting Point

This directory owns the **editable public Gallery presentation source**, not the canonical Triangle renderer or educational SVG artwork. The [Triangles README](../Triangles/README.md) owns public native renderer and standalone publication. The [Visual Sites Living Plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) owns migration state.

**Choose the repair owner:** If the object geometry or motion is wrong in both standalone Triangles and Gallery, repair the [Triangles renderer](../Triangles/README.md). If only Gallery controls, layout or inspection are wrong, repair this directory's template, interface script or CSS. Verify the shared renderer's output before assuming a Gallery-only fix can change native 3D behaviour.

## Ownership and Authority

- [Triangle Gallery.template](Triangle%20Gallery.template): page markup and assembly markers. Its pinned Git blob is checked against the qualified Triangle release receipt.
- [Triangle Gallery Catalogue.js](Triangle%20Gallery%20Catalogue.js): authoritative ordered object records and category definitions. Change this file to change Gallery card order; dynamic groups retain source order.
- [Triangle Gallery Review.js](Triangle%20Gallery%20Review.js): review status, persistence, controls and JSON export, embedded into the interface by the native preview builder.
- [Triangle Gallery Interface.js](Triangle%20Gallery%20Interface.js): review state, cards, filters, inspector and animation loop. The preview builder injects the catalogue before embedding the interface. The native preview builder embeds it into the template before connecting the shared renderer. UI changes trigger Triangles qualification.
- [Triangle Gallery Base.css](Triangle%20Gallery%20Base.css): shared base styles and native component host sizing, embedded into each qualified native Gallery page by the native preview builder. Changes trigger Triangles qualification.
- [Triangle Gallery Presentation.css](Triangle%20Gallery%20Presentation.css): Gallery-only presentation CSS, copied unchanged to the existing public root URL by the [site builder](../../docs/Build%20Library%20Site.py).
- [Build Triangle Gallery.py](Build%20Triangle%20Gallery.py): validates `docs/Triangles/release.json`, the three qualified Triangle artifacts, template hash and component endpoint, then produces the existing `Triangle Gallery.html` public route.
- [build_native_gallery_preview.py](../Triangles/tools/build_native_gallery_preview.py): assembles the shared Gallery page for local previews and the Triangles release candidate. The builder embeds the authored native component interface through explicit markers rather than rewriting its implementation.

## Navigation

**For a full terminal-object grade or pedagogical repair:** begin with the [Triangles terminal assessment route](../Triangles/README.md#terminal-object-assessment-find-the-right-tools-first), which links the verified native Pedagogy specification, 27-identity audit and shared renderer. Gallery presentation alone cannot establish the object's semantic 3D quality.

**Navigation for a Gallery glyph defect:** [native glyph dispatch](../Triangles/src/components/runtime/object-definitions.js) → [native projection](../Triangles/src/components/runtime/geometry.js) → [adapter camera forwarding](../Triangles/src/component-gallery-adapter.js) → [Gallery build](Build%20Triangle%20Gallery.py). For relationship glyphs, use [authored silhouettes](../Triangles/src/components/model/visual-definitions.js) → [motion choreography](../Triangles/src/components/runtime/animation.js) → [Canvas painter](../Triangles/src/components/runtime/geometry.js). For semantic dive navigation, use [navigation.js](../Triangles/src/components/runtime/navigation.js). Edit the owning source, not the generated Gallery page.

**Source order:** The template and styles follow page order (header, controls, grid/cards, inspector, footer, responsive overrides). The interface owns control behaviour, native host creation and disposal; the adapter owns component transport. For terminal semantics follow the [Terminal Object Audit](../Triangles/Documentation/Terminal%20Object%20Audit.md).

## AI maintenance and responsibility boundaries

For Gallery-only maintenance, inspect `Triangle Gallery Interface.js` in execution order: catalogue and display order, record defaults, card lifecycle, filters and URL state, inspector lifecycle, then animation/paint requests. Its records and saved review IDs are Gallery UI identities, **not** the native renderer's component IDs. `component-gallery-adapter.js` alone converts Gallery records to native IDs and rejects malformed identity fields; `component-transport.js` owns iframe lifecycle and protocol; `component-native-bridge.js` validates and applies received native identity; `component-isolated-view.js` paints the requested isolated component. The shared runtime is the only authority for artwork and geometry. When adding a Gallery record, verify the adapter mapping and bridge-supported identity before publication; do not introduce a fallback to another component.

Refactor a large module only when the extracted concern has a clear independent owner and the existing manifest, build assembly and browser contracts can be retained. Comments, function groups and targeted tests are preferable to a cosmetic file split. Structural grades alone do not establish rendered correctness.

## Gallery classification contract

The Gallery has **one geometric form per record** and **independent semantic role tags**. This is a classification of native components, not a second renderer or duplicate catalogue.

- **Triangles & Layers:** triangle-based structural frames and hierarchical levels (currently Psychology and Thoughts). Membership is based on the rendered form, not the name of a graph space.
- **Other 3D Objects:** standalone spatial compositions that are not triangle frames or standalone axes (currently Is gyroscope, The Four tetrahedral group, Feelings PAD model and the terminal concept glyphs). A tetrahedral object is classified here because this category is for independent compositions, not for every shape containing triangular faces.
- **Lines & Relationships:** standalone PAD axes and relationship paths. A line drawn inside a larger composition does not make the whole composition a line object.
- **Terminal concepts:** optional semantic role filter for objects representing an individual terminal concept; it does not define geometry. This filter intersects with the selected geometric form.
- **Labels & Colours:** optional inspection role for records that expose labels or colour-coded meaning; it does not imply a separate rendered component.
- **Transitions:** not offered as a category until the Gallery can enumerate actual native transition identities. Playback controls on existing cards are not transition objects.

Each record in `recs` carries exactly one `cats` geometric form and zero or more `roles`. The `All` view is a single catalogue; combining a form and role filter never duplicates cards. Category query parameters from the former filter set are mapped to a current form for navigation compatibility, and `role` is a separate URL parameter. Legacy `Transitions` links fall back to All rather than implying supported transition playback. The renderer's native component IDs and the saved review IDs remain unchanged.

**Classification maintenance:** First decide whether the identity is a structural triangle frame, a standalone non-line composition, or a standalone line/relationship. Then assign semantic roles separately. Do not categorise an entire PAD model as a line merely because it contains axes, and do not categorise all terminal concepts as endpoints. When adding actual transition identities, verify transport and renderer support before adding a dedicated filter.

## Gallery Order Contract

The Gallery Interface owns presentation order in `recs`: foundational shapes, PAD dimensions, terminal concepts, then relationship artwork. Terminal concepts follow a depth-first traversal of canonical `data[space].nodes` from `root`; unknown identities remain visible at the end, alphabetically. Relationship artwork follows its parent graph space, then label. The graph owns conceptual hierarchy, named object files own artwork, and the Gallery owns display order. Cards, geometric form filters, conceptual role filters and previous/next inspector navigation all consume the same ordered records. Do not duplicate terminal identity definitions or change graph order solely to adjust gallery presentation.

## Operating Instructions

**Inspector code navigation:** `Triangle Gallery.template` owns inspector element IDs, primary actions and the native expandable Advanced controls; `Triangle Gallery Interface.js` owns card and inspector lifecycle, including the shared `inspectorStateControls` ID-to-record mapping, timeline and gestures. `Triangle Gallery Base.css` owns the shared dialog, progressive-control layout and iframe-host sizing; `Triangle Gallery Presentation.css` owns public-site mobile overrides. `../Triangles/src/component-gallery-adapter.js` owns transport lifecycle and `../Triangles/src/component-isolated-view.js` owns isolated camera/time projection. For a control change, trace markup ID → shared binding → adapter → isolated state; never introduce a second camera.

**Build and publish:** Run `python3 "docs/Build Library Site.py" --output _library-stage` from repository root, inspect `_library-stage/Triangle Gallery.html` and `_library-stage/Triangle Gallery Presentation.css`, then use the existing [Pages workflow](../../.github/workflows/publish-drawing-library.yml). Check the [Gallery live URL](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), object inspection, rotation, mobile layout, Library navigation and OBS/standalone Triangles regressions. Never edit staged output or release receipts to bypass qualification.

## Verification and Completion

**Library navigation and compatibility:** The Library uses direct category links to the Gallery rather than an embedded object view. Verify Library-to-Gallery navigation, Gallery-to-Library return navigation and standalone mobile Gallery after publication. The unused compatibility file [`Triangle Animated Gallery.js`](../../docs/App/Triangle%20Animated%20Gallery.js) is not an active entry point; retain it until consumers are traced. Gallery presentation CSS does not modify the qualified `docs/Triangles/gallery.html` or `release.json`.


## Gallery source navigation

- `Triangle Gallery Interface.js`: `galleryConceptOrder` and `recs` own catalogue order; `createGalleryCard` owns card DOM, controls and observer registration; `syncInspector` and `openInspector` own the enlarged view; `tick` owns shared animation scheduling. It does not paint native geometry.
- `../Triangles/src/component-gallery-adapter.js`: `nativeId`, `mount`, `render` and `dispose` translate records to native component instances.
- `../Triangles/src/component-native-bridge.js`: `applyIdentity` validates component IDs; `receive` owns the transport protocol.
- `../Triangles/src/component-isolated-view.js`: `paintComponent` selects the canonical painter, `paint` owns the isolated canvas lifecycle, and `setState`/`seek`/`step` own external controls.
- `../Triangles/src/components/runtime/semantic-geometry.js`: `semanticRendererFor` selects the canonical semantic painter; `drawAny` invokes it. Semantic geometry remains in this runtime module.

## Native object identity and failure handling

The Gallery Interface owns record ordering and filters, not geometry. The gallery adapter maps each record to a native component ID; the native bridge validates its identity before initializing the isolated view. The isolated view dispatches to the canonical native painter. Unknown stages, malformed identities and unsupported component kinds fail explicitly rather than rendering a substitute triangle. A successful GitHub Pages deployment verifies publication, not the visual correctness of every geometric category card. Review the card and inspector for each native identity before declaring visual qualification.

**Inspector UX contract:** Object viewport, Previous/Next, Pause, Reset view and Zoom remain immediately available. Advanced controls use the native `details` disclosure inside the existing inspector and retain the original control IDs and camera-state binding. Restart animation is distinct from Reset view. Review fields remain available only in review mode. Do not add a second inspector, duplicate control state or a new renderer.
