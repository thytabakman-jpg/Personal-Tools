# Drawing Library structure and migration safeguards

**Completed Steps 1–3:** [`source-ownership.json`](../Applications/Drawing%20Library/source-ownership.json) defines canonical ownership and pending migration targets; the [application builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) produces an isolated, URL-compatible Pages artifact; all ten canonical Python development tools live in [`Applications/Drawing Library/tools/`](../Applications/Drawing%20Library/tools/). Existing `docs/` Python commands are compatibility wrappers, not second implementations. Runtime, catalogues, mappings, templates and SVG originals have not moved. See the [application README](../Applications/Drawing%20Library/README.md).

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run `Prepare Library v1.py --write` and `--check` on source; commit only canonical edits and updated browse indexes.

This is the standing layout and migration contract. For current paths and counts, use the [generated artwork index](Artwork%20Index/README.md) and [folder authority guide](Organized%20Folders%20v1.md), not a historical inventory.

## Authority
- Canonical publishing source: `main:/docs`; verify the exact deployed revision separately.
- Live site: https://thytabakman-jpg.github.io/Personal-Tools/
- Existing `docs/AGENTS.md`, `docs/README.md`, and `CLAUDE.md` remain authoritative until migration tests pass.
- Do not remove original files or forwarding SVGs until every reference and deployed path is reconciled.

## Current layout
- Canonical public artwork: `docs/Feedback/` and `docs/Drawings/`. Browse [direct canonical paths](Artwork%20Index/README.md); regenerate indexes when names change.
- Generated artwork mirror URLs: `Artwork/` in the published site. Verify byte parity in the staged build; they are not tracked SVGs.
- Canonical app, catalogues, scripts, mappings, workshop and templates remain at their original `docs/` paths.
- Generated support URLs: `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Workshops/`, `Templates/` in the published site.
- Edit canonical files, then run `python3 "docs/Prepare Library v1.py" --write` followed by `python3 "docs/Prepare Library v1.py" --check` before committing. The separate `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py` scripts remain targeted diagnostic utilities. Review the diff and verify publication separately.

## Generated public mirror categories
- `docs/Artwork/People/`
- `docs/Artwork/All Answers/`
- `docs/Artwork/Combined People/`
- `docs/Artwork/Etymology/`
- `docs/Artwork/Feedback/`
- `docs/Artwork/Other/`
- `docs/App/`, `docs/Catalogues/`, `docs/Templates/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Workshops/`
- `Documentation/Claude Jobs/` contains the six canonical non-entrypoint job plans.

## Required migration gates
1. Build a complete, deterministic old-to-new file map from a fresh main checkout. Preserve distinct versions and canonical originals.
2. Audit `sourceUrl`, `data-source`, dynamic path assembly, filename-based tab classification, browser local-storage migrations, forwarding SVGs, Study Guide external references, and relative URL resolution.
3. Resolve every dynamic path producer and every affected internal/external consumer. Never assume a textual search is complete evidence.
4. For any future mass migration, preserve existing content hashes and use an explicit compatibility strategy for externally consumed URLs. Choose the integration route based on current repository protections and the owner's assignment; this historical plan does not require creating an unnecessary long-lived branch.
5. Verify every catalogue record, all composed live slots, and every referenced SVG; run `docs/Check Library v1.py`, JavaScript syntax tests, browser checks and regression tests.
6. Compare the existing and candidate library rendering, tab counts, question mappings, and People/Feedback/All Answers views. Confirm no accepted card disappeared.
7. Inspect workflow triggers and `runs-on` before merge. For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. See [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) and [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners).
8. Merge only after validation. Verify GitHub Pages publication separately and compare served assets to the merged commit. Do not claim live success from a merge alone.

## Scope guard
The organized URL families are generated on publication; canonical paths remain deliberately available. There is no separate Theory and Concepts artwork mirror category in this layout; knowledge-prefixed drawings can be browsed in the [Other index](Artwork%20Index/Other/Knowledge.md). Verify catalogue membership before editing. The six job plans, seven contexts and two integration guides now reside in their Documentation folders. Do not perform mass path changes without the gates above. See [current dependency refresh instructions](README.md) for verified consumers and unresolved external risks.
