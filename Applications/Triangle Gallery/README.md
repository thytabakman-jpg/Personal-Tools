# Triangle Gallery application source

This directory owns the **editable public Gallery presentation source**, not the canonical Triangle renderer or educational SVG artwork.

- [Triangle Gallery.template](Triangle%20Gallery.template): qualified Gallery UI template. Its Git blob is checked against the native Triangle release receipt; any template change requires a newly qualified release from ICC-System.
- [Triangle Gallery Presentation.css](Triangle%20Gallery%20Presentation.css): Gallery-only presentation CSS, copied unchanged to the existing public root URL by the [site builder](../../docs/Build%20Library%20Site.py).
- [Build Triangle Gallery.py](Build%20Triangle%20Gallery.py): validates `docs/Triangles/release.json`, the three qualified Triangle artifacts, template hash and component endpoint, then produces the existing `Triangle Gallery.html` public route.

**Canonical renderer:** [ICC-System Triangle resources](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle), until the separately planned transfer. The [ICC native release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) uses a historical pinned template commit; relocating the current source does not alter that immutable URL.

For the active source transfer (distinct from production release instructions), follow the [Visual Sites Architecture Living Plan](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md). The public candidate has passed its independent build and initial browser qualification; production ownership remains in ICC-System until controlled cutover.

**Build and publish:** Run `python3 "docs/Build Library Site.py" --output _library-stage` from repository root, inspect `_library-stage/Triangle Gallery.html` and `_library-stage/Triangle Gallery Presentation.css`, then use the existing [Pages workflow](../../.github/workflows/publish-drawing-library.yml). Check the [Gallery live URL](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), object inspection, rotation, mobile layout, Library navigation and OBS/standalone Triangles regressions. Never edit staged output or release receipts to bypass qualification.

**Ownership:** [Living architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md) · [Library task router](../../docs/README.md).
