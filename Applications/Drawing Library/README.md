# Drawing Library application

**For agents entering through this document:**

This folder owns the editable Drawing Library site build entry point. The canonical educational SVGs remain in [docs/Drawings](../../docs/Drawings/) and [docs/Feedback](../../docs/Feedback/); canonical Library runtime and catalogue files still reside directly in [docs](../../docs/README.md) until their consumers and generated mirrors have been fully traced.

- [Build Library Site.py](Build%20Library%20Site.py) builds the complete site into a new isolated output directory. It does not modify canonical artwork or the source checkout.
- [docs/Build Library Site.py](../../docs/Build%20Library%20Site.py) is a compatibility command wrapper for existing workflows, tests and local commands; it is not a second editable builder.
- [Publish Drawing Library](../../.github/workflows/publish-drawing-library.yml) retains the existing public URLs and publication pipeline.
- All ten canonical [development and maintenance tools](tools/) now live in this application. Existing `docs/*.py` and `docs/Artwork Index/Refresh Index.py` commands are compatibility wrappers, not independent implementations.
- [Machine-readable source ownership](source-ownership.json) records current canonical locations, published URL contracts, proposed destinations and migration status. Its pending entries are a plan, not permission to edit future paths or evidence of a completed move.
- [Living architecture plan](../../Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) records the remaining source grouping and release-isolation work.

**Before editing:** Decide whether the request concerns the site builder, canonical SVG artwork, runtime/catalogue source, or Gallery presentation. Follow the owner links above. A successful staged build verifies generated output, not that GitHub Pages is live; use the existing publisher and read back the affected public URL when publication is part of the task.

Use `python3 "docs/Build Library Site.py" --output _library-stage` from repository root. Do not edit generated `docs/App/`, `docs/Catalogues/` or `docs/Artwork/` copies as competing sources.

## Ownership and Authority

### Source ownership and publication boundary

The Library runtime and catalogue originals still live at the root of `docs/` because `docs/Prepare Library v1.py`, `docs/Check Library v1.py`, `docs/Regression Library v1.py`, the pre-commit hook and the mirror synchroniser resolve those original paths directly. Moving only the files, without changing those consumers and the staged-site contract atomically, would create competing authorities or break preparation. The published `App/`, `Catalogues/` and `Mappings/` paths are generated compatibility copies, not editable originals.

The Gallery is a **separate qualified consumer**, not Library source. The builder first validates the current Triangle release receipt, exact artifact hashes and Gallery template. If the candidate fails, it reconstructs the last qualified Gallery from the immutable Git commit `18fe4ba5741497ef619258559f7142383b487010`, validates that historical receipt and template using the same Gallery builder, and copies the historical presentation CSS with the historical Gallery HTML. A missing, corrupt or unqualified fallback aborts the publication. The [canonical-source workflow](../../.github/workflows/verify-library-sources.yml) includes a deliberate invalid-template rejection fixture. This prevents unrelated Gallery source changes from blocking a Library-only site build without permitting unqualified Gallery output. A future qualified Gallery release can update the fallback pin after qualification and live readback.

## Completed source migration: Steps 1–3

1. **Step 1, ownership:** [`source-ownership.json`](source-ownership.json) identifies canonical editable sources, existing public URL contracts, target locations and migration state. Pending entries are not completed moves.
2. **Step 2, builder:** [`Build Library Site.py`](Build%20Library%20Site.py) assembles a separate staging tree, regenerates compatibility mirrors, checks source parity and preserves published URLs. [`docs/Build Library Site.py`](../../docs/Build%20Library%20Site.py) remains a compatibility command. GitHub Pages publication and live verification are separate outcomes.
3. **Step 3, tools:** All ten canonical development tools, including `Refresh Index.py`, are in [`tools/`](tools/). Legacy `docs/` command paths remain wrappers for current consumers and staging. Their continued existence does not imply duplicate editing authority.

**Next source work (not yet performed):** runtime, sidebar, catalogues, mappings and templates still have originals in `docs/`; artwork remains in `docs/Drawings/` and `docs/Feedback/`. Any later move must update the builder, consumers and manifest atomically. No SVG relocation is implied by Steps 1–3.

## Development tools (Step 3)

All canonical Drawing Library development scripts, including the artwork index generator, are owned by [`tools/`](tools/). The established `docs/*.py` and `docs/Artwork Index/Refresh Index.py` command paths remain compatibility entry points for existing workflows and isolated site staging. The builder is owned separately by `Build Library Site.py`. These tools still operate on the current canonical `docs/` runtime, catalogue, template and artwork sources until their respective migrations.
