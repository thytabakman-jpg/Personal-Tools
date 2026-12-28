# Drawing Library reorganization

Status: artwork and supporting-file layout merged into `main`. The current release state is determined by the latest successful Pages workflow, not by this document. Remaining phases cover documentation reconciliation, integration testing and cleanup.

## Authority
- Current live source: `main:/docs`.
- Live site: https://thytabakman-jpg.github.io/Personal-Tools/
- Existing `docs/AGENTS.md`, `docs/README.md`, and `CLAUDE.md` remain authoritative until migration tests pass.
- Do not remove original files or forwarding SVGs until every reference and deployed path is reconciled.

## Current layout
- Canonical public artwork: `docs/Feedback/` (5,520 SVGs) and `docs/Drawings/` (770 SVGs).
- Organized, byte-identical artwork mirrors: `docs/Artwork/` (6,290 SVGs).
- Canonical app, catalogues, scripts, mappings, workshop and templates remain at their original `docs/` paths.
- Organized support mirrors: `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Workshops/`, `docs/Templates/`.
- Edit canonical files, then run `python3 "docs/Prepare Library v1.py" --write` followed by `python3 "docs/Prepare Library v1.py" --check` before committing. The separate `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py` scripts remain targeted diagnostic utilities. Review the diff and verify publication separately.

## Folder layout and future categories
- `docs/Artwork/People/`
- `docs/Artwork/Theory and Concepts/`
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
4. Migrate in a dedicated branch; preserve existing content hashes and use an explicit compatibility strategy for externally consumed URLs.
5. Verify every catalogue record, all composed live slots, and every referenced SVG; run `docs/Check Library v1.py`, JavaScript syntax tests, browser checks and regression tests.
6. Compare the existing and candidate library rendering, tab counts, question mappings, and People/Feedback/All Answers views. Confirm no accepted card disappeared.
7. Inspect workflow triggers and `runs-on` before merge. For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. See [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) and [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners).
8. Merge only after validation. Verify GitHub Pages publication separately and compare served assets to the merged commit. Do not claim live success from a merge alone.

## Scope guard
The organized folders exist, but canonical paths remain deliberately available. `docs/Artwork/Theory and Concepts/` remains a prospective refinement. The six job plans, seven contexts and two integration guides now reside in their Documentation folders. Do not perform mass path changes without the gates above. See [dependency audit](../Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md) for verified consumers and unresolved external risks.
