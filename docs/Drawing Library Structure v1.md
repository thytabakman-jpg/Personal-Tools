# Drawing Library reorganization

Status: migration branch, NOT deployed. Main and the live GitHub Pages site remain unchanged.

## Authority
- Current live source: `main:/docs`.
- Live site: https://thytabakman-jpg.github.io/Personal-Tools/
- Existing `docs/AGENTS.md`, `docs/README.md`, and `CLAUDE.md` remain authoritative until migration tests pass.
- Do not remove original files or forwarding SVGs until every reference and deployed path is reconciled.

## Current inventory (main at a2faf06413839682a72827c7b17272e27debb432)
- 6,548 Git tree entries; 20 directories and 6,528 files.
- `docs/Feedback/`: 5,520 SVG files; 3,920 Option A-D files.
- `docs/Drawings/`: 770 SVG files; 262 People-prefixed files.
- `docs/`: four catalogues plus blank catalogue, application, stylesheet, HTML, mapping, checks, workshop and instructions.

## Proposed target
- `docs/Artwork/People/`
- `docs/Artwork/Theory and Concepts/`
- `docs/Artwork/All Answers/`
- `docs/Artwork/Combined People/`
- `docs/Artwork/Etymology/`
- `docs/Artwork/Feedback/`
- `docs/Artwork/Other/`
- `docs/App/`, `docs/Catalogues/`, `docs/Templates/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Workshops/`
- `Documentation/Claude Jobs/` for non-entrypoint job plans, after all links are updated.

## Required migration gates
1. Build a complete, deterministic old-to-new file map from a fresh main checkout. Preserve distinct versions and canonical originals.
2. Audit `sourceUrl`, `data-source`, dynamic path assembly, filename-based tab classification, browser local-storage migrations, forwarding SVGs, Study Guide external references, and relative URL resolution.
3. Resolve every dynamic path producer and every affected internal/external consumer. Never assume a textual search is complete evidence.
4. Migrate in a dedicated branch; preserve existing content hashes and use an explicit compatibility strategy for externally consumed URLs.
5. Verify every catalogue record, all composed live slots, and every referenced SVG; run `docs/Check Library v1.py`, JavaScript syntax tests, browser checks and regression tests.
6. Compare the existing and candidate library rendering, tab counts, question mappings, and People/Feedback/All Answers views. Confirm no accepted card disappeared.
7. Inspect workflow triggers before merge. No GitHub-hosted runner minutes without explicit task-specific permission.
8. Merge only after validation. Verify GitHub Pages publication separately and compare served assets to the merged commit. Do not claim live success from a merge alone.

## Scope guard
This file is a migration specification, not a claim that files have moved or the site is deployed. Do not perform mass path changes without the gates above.
