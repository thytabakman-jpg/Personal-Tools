# Archived README evidence

Source: `docs/README.md` on main, preserved during the 2027-01-01 active-document cleanup. Historical evidence only; not current operating instructions.

## Historical case study: Triangle Defence delivery gate (2026-12-30)

**Not live-verified.** The six-response Defence source was committed in ICC-System at `89df74a85bb4d4e8e612c4dcd65a3db5539237db`, after the current Drawing Library animated-gallery integration (`9c51d0d48833e50ffb8872dfe30fbae4b52bf420`). Source implementation is not a Drawing Library delivery.

The dependency direction is **Personal-Tools canonical Triangle renderer -> qualified public `Triangles/index.html` and `Triangles/component.html` -> native Drawing Library gallery -> Pages live verification**. `docs/Triangles/` contains only generated, qualified public release artifacts with `release.json` recording their exact hashes and canonical source revision. `Applications/Triangle Gallery/Build Triangle Gallery.py` verifies the matching source revision, UI template and artifact bytes, then installs the gallery at the existing `Triangle Gallery.html` URL. The Study Guide remains a separate consumer; the gallery no longer extracts its HTML. Regenerate the complete qualified release in Personal-Tools after changing the renderer or the public UI template; do not edit generated artifacts or copy private source wholesale.

Completion evidence requires all of the following, recorded with exact source and deployed revisions: (1) six distinct Fight, Flight, Freeze, Submission, Avoidance and Guarding animations pass full integrated application qualification; (2) authorised standalone Triangles release is live and its public geometry includes the six-response renderer, with Study Guide regression preserved; (3) regenerated Triangle Gallery selects the matching revision-pinned native component; (4) Drawing Library Pages is published; (5) a live browser check opens **Triangle Gallery > Terminal Objects > Defence**, confirms all six are simultaneously visible, independently moving locally within the shared floating frame, and verifies rotation, pause, reset and reduced-motion behaviour. A successful commit, unit test, build, queued workflow or stale gallery is not a substitute for the final live check.

If publication or verification is blocked, record the specific blocker and keep status **NOT DELIVERED**. This cross-repository delivery gate supplements the shared release ledger in [Shared release instructions](../Documentation/Integration/CLAUDE%20Release.md).

---

## Historical case study: Drawing Library asset replacement and cache regression (2026-12-28)

The verified Question 2 Combined People repair is on `main` at commit `cb5dacce4d113357db43e54b8dad305b418a9e0d` (PR #24). The user confirmed the replacement became visible. Preserve this working mechanism when modifying catalogue, app, or SVG files:

1. `docs/index.html` loads `Catalogues/Library Catalogue v1.js` and `App/Library App v1.js` with explicit static versioned query strings, in that order. Do not restore runtime `document.write` with `Date.now()` or introduce ad hoc Q2 visibility overrides.
2. When replacing an existing SVG without renaming it, update that card's `sourceUrl` in `docs/Library Catalogue v1.js` with a NEW stable version query (for example `Drawings/example.svg?v=revision-2`). Replacing file bytes alone can leave a cached old preview.
3. When adding or changing catalogue entries, verify unique numeric IDs, correct category and question, source URL, search/status behaviour and the normal Combined People view. Avoid overriding user filters or localStorage deletion state to force a card visible.
4. Bump the static catalogue script version when catalogue contents change, and the app script version when app code changes. Keep both tags valid and loadable; validate JavaScript syntax and referenced SVG paths.
5. Confirm the actual GitHub Pages build for the merged `main` commit completes successfully, then compare the published page, scripts and SVG against the commit and check the normal UI. A successful merge alone is not publication. Run the applicable Actions workflow using authorized free computing.
6. When the live view disagrees with GitHub, inspect HTML, catalogue, app script, SVG URL and browser cache separately before changing artwork, removing entries or adding special-case rendering logic. Retain unrelated working code and documentation.

This is a preventive regression procedure, not proof that every future cache or deployment problem is impossible.
