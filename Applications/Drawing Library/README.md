# Drawing Library application

This folder owns the editable Drawing Library site build entry point. The canonical educational SVGs remain in [docs/Drawings](../../docs/Drawings/) and [docs/Feedback](../../docs/Feedback/); canonical Library runtime and catalogue files still reside directly in [docs](../../docs/README.md) until their consumers and generated mirrors have been fully traced.

- [Build Library Site.py](Build%20Library%20Site.py) builds the complete site into a new isolated output directory. It does not modify canonical artwork or the source checkout.
- [docs/Build Library Site.py](../../docs/Build%20Library%20Site.py) is a compatibility command wrapper for existing workflows, tests and local commands; it is not a second editable builder.
- [Publish Drawing Library](../../.github/workflows/publish-drawing-library.yml) retains the existing public URLs and publication pipeline.
- [Living architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md) records the remaining source grouping and release-isolation work.

Use `python3 "docs/Build Library Site.py" --output _library-stage` from repository root. Do not edit generated `docs/App/`, `docs/Catalogues/` or `docs/Artwork/` copies as competing sources.

## Source ownership and publication boundary

The Library runtime and catalogue originals still live at the root of `docs/` because `docs/Prepare Library v1.py`, `docs/Check Library v1.py`, `docs/Regression Library v1.py`, the pre-commit hook and the mirror synchroniser resolve those original paths directly. Moving only the files, without changing those consumers and the staged-site contract atomically, would create competing authorities or break preparation. The published `App/`, `Catalogues/` and `Mappings/` paths are generated compatibility copies, not editable originals.

The Gallery is a **separate qualified consumer**, not Library source. The Library builder currently validates the Triangle receipt and template hash on every site build. An invalid Gallery candidate therefore blocks the whole site publication. Do not silently fall back to unverified HTML, bypass receipt checks, or represent this as an independent Library-only release. Completing isolation requires a separately retained, immutable, previously qualified Gallery artifact with provenance, exact hashes and a negative regression proving that an invalid new Gallery is never published. This work remains open in the living plan.
