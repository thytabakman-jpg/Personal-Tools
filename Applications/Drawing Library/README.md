# Drawing Library application

**For agents entering through this document:**

This folder owns the editable Drawing Library site build entry point. The canonical educational SVGs remain in [docs/Drawings](../../docs/Drawings/) and [docs/Feedback](../../docs/Feedback/); canonical Library runtime and catalogue files still reside directly in [docs](../../docs/README.md) until their consumers and generated mirrors have been fully traced.

- [Build Library Site.py](Build%20Library%20Site.py) builds the complete site into a new isolated output directory. It does not modify canonical artwork or the source checkout.
- [docs/Build Library Site.py](../../docs/Build%20Library%20Site.py) is a compatibility command wrapper for existing workflows, tests and local commands; it is not a second editable builder.
- [Publish Drawing Library](../../.github/workflows/publish-drawing-library.yml) retains the existing public URLs and publication pipeline.
- The read-only [Inventory Library tool](tools/Inventory%20Library%20v1.py) is now application-owned; the former `docs/Inventory Library v1.py` command remains a compatibility entry point. Other development tools have not yet moved.
- [Machine-readable source ownership](source-ownership.json) records current canonical locations, published URL contracts, proposed destinations and migration status. Its pending entries are a plan, not permission to edit future paths or evidence of a completed move.
- [Living architecture plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) records the remaining source grouping and release-isolation work.

**Before editing:** Decide whether the request concerns the site builder, canonical SVG artwork, runtime/catalogue source, or Gallery presentation. Follow the owner links above. A successful staged build verifies generated output, not that GitHub Pages is live; use the existing publisher and read back the affected public URL when publication is part of the task.

Use `python3 "docs/Build Library Site.py" --output _library-stage` from repository root. Do not edit generated `docs/App/`, `docs/Catalogues/` or `docs/Artwork/` copies as competing sources.

## Ownership and Authority

### Source ownership and publication boundary

The Library runtime and catalogue originals still live at the root of `docs/` because `docs/Prepare Library v1.py`, `docs/Check Library v1.py`, `docs/Regression Library v1.py`, the pre-commit hook and the mirror synchroniser resolve those original paths directly. Moving only the files, without changing those consumers and the staged-site contract atomically, would create competing authorities or break preparation. The published `App/`, `Catalogues/` and `Mappings/` paths are generated compatibility copies, not editable originals.

The Gallery is a **separate qualified consumer**, not Library source. The builder first validates the current Triangle release receipt, exact artifact hashes and Gallery template. If the candidate fails, it reconstructs the last qualified Gallery from the immutable Git commit `18fe4ba5741497ef619258559f7142383b487010`, validates that historical receipt and template using the same Gallery builder, and copies the historical presentation CSS with the historical Gallery HTML. A missing, corrupt or unqualified fallback aborts the publication. The [canonical-source workflow](../../.github/workflows/verify-library-sources.yml) includes a deliberate invalid-template rejection fixture. This prevents unrelated Gallery source changes from blocking a Library-only site build without permitting unqualified Gallery output. A future qualified Gallery release can update the fallback pin after qualification and live readback.

## Development tools (Step 3)

All canonical Drawing Library development scripts, including the artwork index generator, are owned by [`tools/`](tools/). The established `docs/*.py` and `docs/Artwork Index/Refresh Index.py` command paths remain compatibility entry points for existing workflows and isolated site staging. The builder is owned separately by `Build Library Site.py`. These tools still operate on the current canonical `docs/` runtime, catalogue, template and artwork sources until their respective migrations.

## Step 4: runtime and catalogue source ownership

Canonical editable HTML, JS and CSS, including `Library Sidebar v1.js`, live in [`src/`](src/). Canonical catalogue and mapping data live in [`catalogues/`](catalogues/). The isolated builder stages these files at their unchanged public root paths, then regenerates `App/`, `Catalogues/` and `Mappings/` compatibility mirrors. Never edit generated URLs as a second source. `docs/Drawings/`, `docs/Feedback/` and the two template source folders remain canonical until their own migration steps. Preserve HTML script order, catalogue identities, localStorage keys and Gallery boundaries. Use the existing Pages, integrity, regression and browser workflows to qualify and verify the published result.

## Step 5: template ownership

Canonical composition and feedback template SVGs live in [`templates/`](templates/) under their original category subfolders. `docs/Composition Templates/` and `docs/Feedback Templates/` are compatibility symlinks for historical references; the builder stages the original public URLs and regenerates `Templates/` mirrors. Never treat these published paths as independent editable sources. `docs/Drawings/` and `docs/Feedback/` remain canonical and are not part of this migration.
