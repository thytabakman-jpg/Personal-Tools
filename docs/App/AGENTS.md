# App: generated publication paths and legacy source exception

**For agents entering through this document:**

## Ownership and Authority

This directory primarily reserves the `App/` **public URL namespace**. The [Library site builder](../Build%20Library%20Site.py) generates current Library application assets into an isolated staging directory. Edit the canonical [Library application](../Library%20App%20v1.js), [Library styles](../Library%20Styles%20v1.css), and [index](../index.html), not staged copies.

**Tracked exception:** [Triangle Animated Gallery.js](Triangle%20Animated%20Gallery.js) is a legacy JavaScript adapter still tracked in this folder. It wraps `window.renderTriangle3DObjects` and is **not** the canonical standalone Triangle renderer or the current [Triangle Gallery](../../Applications/Triangle%20Gallery/Triangle%20Gallery.template). The current [Library HTML](../index.html) loads the generated `App/Library App v1.js`, not this legacy adapter. Its remaining external consumers have **not** been established, so do not assume it is safe to delete or move merely because it is absent from the current Library HTML.

**Cleanup gate:** Before retiring or relocating the legacy adapter, search actual imports, published URL requests, historical references and release tests. If there are no supported consumers, remove it as a separate verified cleanup with updated documentation. Do not merge it into the new standalone Triangle source simply because its name contains `Triangle`.

See the [Drawing Library router](../README.md), [folder authority map](../Organized%20Folders%20v1.md), and [migration plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md). Preserve existing public URL contracts until their consumers are verified.
