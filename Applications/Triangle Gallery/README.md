# Triangle Gallery application source

This directory owns the **editable public Gallery presentation source**, not the canonical Triangle renderer or educational SVG artwork.

- [Triangle Gallery.template](Triangle%20Gallery.template): qualified Gallery UI template. Its Git blob is checked against the native Triangle release receipt; any template change requires the current [Triangles release qualification](../Triangles/README.md#start-here-change--live-website), not an assumption that a historical ICC-System publisher remains authoritative.
- [Triangle Gallery Presentation.css](Triangle%20Gallery%20Presentation.css): Gallery-only presentation CSS, copied unchanged to the existing public root URL by the [site builder](../../docs/Build%20Library%20Site.py).
- [Build Triangle Gallery.py](Build%20Triangle%20Gallery.py): validates `docs/Triangles/release.json`, the three qualified Triangle artifacts, template hash and component endpoint, then produces the existing `Triangle Gallery.html` public route.

**Navigation for a Gallery glyph defect:** [native glyph dispatch](../Triangles/staged/components/runtime/geometry.js#L367) → [native projection](../Triangles/staged/components/runtime/geometry.js#L59) → [adapter camera forwarding](../Triangles/staged/component-gallery-adapter.js#L23-L38) → [Gallery build](Build%20Triangle%20Gallery.py). Edit the owning source, not the generated Gallery page.

**Canonical public renderer:** [Personal-Tools standalone Triangles](../Triangles/README.md), specifically [native geometry and camera projection](../Triangles/staged/components/runtime/geometry.js) and [shared Gallery transport](../Triangles/staged/component-gallery-adapter.js). [ICC-System Triangle resources](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle) remain a separate private Study Guide compatibility and publication concern. Historical ICC release workflows and pinned templates are provenance, not current public renderer ownership.

The public source transfer is complete. For current ownership and remaining private Study Guide reconciliation, consult the [Visual Sites Architecture Living Plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md). For terminal glyph semantics, follow the [Terminal Object Architecture](../Triangles/Documentation/Terminal%20Object%20Audit.md). Public Gallery presentation and public Triangle renderer have separate source owners but share the native renderer.

**Build and publish:** Run `python3 "docs/Build Library Site.py" --output _library-stage` from repository root, inspect `_library-stage/Triangle Gallery.html` and `_library-stage/Triangle Gallery Presentation.css`, then use the existing [Pages workflow](../../.github/workflows/publish-drawing-library.yml). Check the [Gallery live URL](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), object inspection, rotation, mobile layout, Library navigation and OBS/standalone Triangles regressions. Never edit staged output or release receipts to bypass qualification.

**Ownership:** [Living architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md) · [Library task router](../../docs/README.md).
