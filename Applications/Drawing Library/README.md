# Drawing Library application

This folder owns the editable Drawing Library site build entry point. The canonical educational SVGs remain in [docs/Drawings](../../docs/Drawings/) and [docs/Feedback](../../docs/Feedback/); canonical Library runtime and catalogue files still reside directly in [docs](../../docs/README.md) until their consumers and generated mirrors have been fully traced.

- [Build Library Site.py](Build%20Library%20Site.py) builds the complete site into a new isolated output directory. It does not modify canonical artwork or the source checkout.
- [docs/Build Library Site.py](../../docs/Build%20Library%20Site.py) is a compatibility command wrapper for existing workflows, tests and local commands; it is not a second editable builder.
- [Publish Drawing Library](../../.github/workflows/publish-drawing-library.yml) retains the existing public URLs and publication pipeline.
- [Living architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md) records the remaining source grouping and release-isolation work.

Use `python3 "docs/Build Library Site.py" --output _library-stage` from repository root. Do not edit generated `docs/App/`, `docs/Catalogues/` or `docs/Artwork/` copies as competing sources.
