# Triangle Gallery application source

**For agents entering through this document:**

## Ownership and Authority

This directory owns the **editable public Gallery presentation source**, not the canonical Triangle renderer or educational SVG artwork. The [Triangles README](../Triangles/README.md) owns public native renderer and standalone publication. The [Visual Sites Living Plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) owns migration state.

**Choose the repair owner:** If the object geometry or motion is wrong in both standalone Triangles and Gallery, repair the [Triangles renderer](../Triangles/README.md). If only Gallery controls, layout or inspection are wrong, repair this directory's template or CSS. Verify the shared renderer's output before assuming a Gallery-only fix can change native 3D behaviour.

- [Triangle Gallery.template](Triangle%20Gallery.template): qualified Gallery UI template. Its sections contain page markup, catalogue and state, cards and filters, inspector controls, and the animation loop. The native preview builder replaces exact snippets in this file; keep those boundaries and the pinned template blob in sync. Its Git blob is checked against the native Triangle release receipt; any template change requires the current [Triangles release qualification](../Triangles/README.md#start-here-change--live-website), not an assumption that a different publisher is authoritative.
- [Triangle Gallery Base.css](Triangle%20Gallery%20Base.css): shared base styles embedded into each qualified native Gallery page by the native preview builder. Changes trigger Triangles qualification.
- [Triangle Gallery Presentation.css](Triangle%20Gallery%20Presentation.css): Gallery-only presentation CSS, copied unchanged to the existing public root URL by the [site builder](../../docs/Build%20Library%20Site.py).
- [Build Triangle Gallery.py](Build%20Triangle%20Gallery.py): validates `docs/Triangles/release.json`, the three qualified Triangle artifacts, template hash and component endpoint, then produces the existing `Triangle Gallery.html` public route.

**For a full terminal-object grade or pedagogical repair:** begin with the [Triangles terminal assessment route](../Triangles/README.md#terminal-object-assessment-find-the-right-tools-first), which links the verified native Pedagogy specification, 27-identity audit and shared renderer. Gallery presentation alone cannot establish the object's semantic 3D quality.

**Navigation for a Gallery glyph defect:** [native glyph dispatch](../Triangles/src/components/runtime/terminal-objects.js) → [native projection](../Triangles/src/components/runtime/geometry.js) → [adapter camera forwarding](../Triangles/src/component-gallery-adapter.js) → [Gallery build](Build%20Triangle%20Gallery.py). For relationship glyphs, use [authored silhouettes](../Triangles/src/components/model/visual-definitions.js) → [motion choreography](../Triangles/src/components/runtime/animation.js) → [Canvas painter](../Triangles/src/components/runtime/geometry.js). For semantic dive navigation, use [navigation.js](../Triangles/src/components/runtime/navigation.js). Edit the owning source, not the generated Gallery page.

**Renderer and ownership:** The Gallery uses the [canonical Triangles renderer](../Triangles/README.md) for geometry, terminal artwork and camera projection. [ICC-System Triangle resources](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle) remain a separate private Study Guide compatibility concern. For terminal semantics, use the [Terminal Object Architecture](../Triangles/Documentation/Terminal%20Object%20Audit.md); for migration status, use the [Visual Sites Living Plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md).

**Build and publish:** Run `python3 "docs/Build Library Site.py" --output _library-stage` from repository root, inspect `_library-stage/Triangle Gallery.html` and `_library-stage/Triangle Gallery Presentation.css`, then use the existing [Pages workflow](../../.github/workflows/publish-drawing-library.yml). Check the [Gallery live URL](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), object inspection, rotation, mobile layout, Library navigation and OBS/standalone Triangles regressions. Never edit staged output or release receipts to bypass qualification.

**Ownership:** [Living architecture plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) · [Library task router](../../docs/README.md).

**Library navigation and compatibility:** The Library uses direct category links to the Gallery rather than an embedded object view. Verify Library-to-Gallery navigation, Gallery-to-Library return navigation and standalone mobile Gallery after publication. The unused compatibility file [`Triangle Animated Gallery.js`](../../docs/App/Triangle%20Animated%20Gallery.js) is not an active entry point; retain it until consumers are traced. Gallery presentation CSS does not modify the qualified `docs/Triangles/gallery.html` or `release.json`.
