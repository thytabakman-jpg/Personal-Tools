# Organized Drawing Library folders

The site loads `docs/index.html`, which imports the organized `App/` and `Catalogues/` files. These folders are **published mirrors**, not independent editing locations. The canonical sources remain the existing files directly under `docs/` and the SVGs in `Drawings/` and `Feedback/`.

| Folder | Contents | Canonical editing location |
| --- | --- | --- |
| `App/` | Library application JavaScript and CSS | `docs/Library App v1.js`, `docs/Library Styles v1.css` |
| `Catalogues/` | Library, People, Feedback, Blank Feedback catalogues | `docs/*Catalogue v1.js` |
| `Mappings/` | Question-to-card mapping | `docs/Question Card Map v1.json` |
| `Scripts/` | Card Links, integrity checks, inventories, audits, synchronizers | Original `docs/*.py` paths |
| `Templates/Composition/` | Composition SVG template | `docs/Composition Templates/` |
| `Templates/Feedback/` | Stop-sign SVG template | `docs/Feedback Templates/` |
| `Workshops/` | Exposure Therapy workshop HTML | `docs/Exposure Therapy Workshop v1.2.html` |
| `Artwork/` | Categorized SVG copies | `docs/Drawings/`, `docs/Feedback/` |

The scripts under `Scripts/` are navigation copies, **not standalone command-line entrypoints**. Execute the canonical scripts from the repository root. Some canonical utilities rely on their location under `docs/`.

## Publish workflow

1. Edit only canonical files.
2. Run `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`.
3. Run both synchronizers with `--check` and run `python3 "docs/Check Library v1.py"`.
4. Commit the canonical edits and generated mirrors together; the pull-request workflows enforce parity.
5. Merge into `main`, wait for GitHub Pages deployment, then verify the live page.

No symlinks, redirects or automatic background commits are assumed. Existing public SVG addresses and saved browser identities remain unchanged.

See [dependency audit](../../Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md), [structure specification](Drawing%20Library%20Structure%20v1.md) and [Drawing Library README](../README.md).

## Current editing and verification entry point

For ordinary canonical changes, use [Prepare Library v1.py](Prepare%20Library%20v1.py) with `--write` followed by `--check`; it invokes the underlying library synchronisation, artwork synchronisation and reference validation. Individual commands listed above remain available for targeted diagnosis. Follow [AGENTS.md](AGENTS.md) for task routing, [README.md](README.md) for GitHub Pages publication and live verification, and [CLAUDE Release.md](../Documentation/Integration/CLAUDE%20Release.md) for cross-job release handoff. Mirrors are navigation/publishing copies, not independent editing authorities.
