# Organized Drawing Library folders

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run `Prepare Library v1.py --write` and `--check` on source; commit only canonical edits and updated browse indexes.

| Git editing location | Generated public URL family |
| --- | --- |
| `docs/Drawings/`, `docs/Feedback/` | `Artwork/<category>/` |
| `docs/Library App v1.js`, `docs/Library Styles v1.css` | `App/` |
| Canonical `docs/*Catalogue v1.js` | `Catalogues/` |
| `docs/Question Card Map v1.json` | `Mappings/` |
| Original `docs/*.py` | `Scripts/` |
| `docs/Composition Templates/`, `docs/Feedback Templates/` | `Templates/` |
| `Applications/Exposure Therapy Workshop/Exposure Therapy Workshop v1.2.html` (canonical; staged at `docs/Exposure Therapy Workshop v1.2.html`) | `Workshops/` |
| [Artwork Index](Artwork%20Index/README.md) | Browse-only canonical SVG links |

The source folders retain all canonical file names, catalogue IDs, composition links and public original URLs. GitHub directory guides in the generated URL families point back to source. To browse the category hierarchy, use the Artwork Index instead of opening a huge folder. The original GitHub mirror-file URLs are historical Git paths; use the original canonical file or the equivalent existing Pages URL.

## Development and publication

1. Edit the original files and check their consumers. Run `python3 "docs/Prepare Library v1.py" --write` and `--check`; reinstall an existing managed pre-commit hook with `--install-hook` to stage only indexes.
2. Build for local previews: `python3 "docs/Build Library Site.py" --output _library-stage`. Choose a new directory per build; serve it through a local HTTP server. The source checkout is never modified by this builder.
3. Commit canonical files and generated browse indexes only. Never commit staged public assets. The source workflow checks that no generated compatibility files are tracked, and tests byte parity, catalogue references and stale-copy rejection in staging.
4. On `main`, [Publish Drawing Library](../.github/workflows/publish-drawing-library.yml) stages all previously public paths, builds using the existing Jekyll pipeline, verifies unchanged static resource bytes and publishes to the existing Pages site. Check the run, the deployed revision and relevant live artwork. No second site or deployment branch is needed.

For targeted generated-site diagnostics, use `python3 "docs/Sync Library v1.py" --check --root _library-stage` and `python3 "docs/Sync Artwork v1.py" --check --root _library-stage`. The write mode requires an explicit isolated staging root; use the build entry point instead. See [AGENTS](AGENTS.md), [README](README.md) and [release instructions](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md) for source ownership and verification.

The Study Guide retains its canonical `Drawings/` and `Feedback/` references. Legacy generated Pages URLs are materialized at build time; no redirects or symlinks are used.
