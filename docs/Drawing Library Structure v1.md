# Drawing Library reorganization

Status: historical reorganization specification. The artwork and supporting-file layout was merged into `main` when this record was written. The current file inventory, release state and remaining work require a fresh check against `main` and the deployed site; this document is not a live completion tracker.

## Authority
- Canonical publishing source: `main:/docs`; verify the exact deployed revision separately.
- Live site: https://thytabakman-jpg.github.io/Personal-Tools/
- Existing `docs/AGENTS.md`, `docs/README.md`, and `CLAUDE.md` remain authoritative until migration tests pass.
- Do not remove original files or forwarding SVGs until every reference and deployed path is reconciled.

## Documented layout (revalidate against current `main`)
- Canonical public artwork: `docs/Feedback/` and `docs/Drawings/`. Historical snapshot counts were 5,520 and 770 SVGs respectively; re-count the current `main` checkout before relying on those numbers.
- Organized artwork mirrors: `docs/Artwork/`. The historical snapshot counted 6,290 SVG copies; verify the current inventory and byte parity with `python3 "docs/Prepare Library v1.py" --check` before claiming those counts or parity remain current.
- Canonical app, catalogues, scripts, mappings, workshop and templates remain at their original `docs/` paths.
- Organized support mirrors: `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Workshops/`, `docs/Templates/`.
- Edit canonical files, then run `python3 "docs/Prepare Library v1.py" --write` followed by `python3 "docs/Prepare Library v1.py" --check` before committing. The separate `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py` scripts remain targeted diagnostic utilities. Review the diff and verify publication separately.

## Documented and proposed folder categories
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
4. For any future mass migration, preserve existing content hashes and use an explicit compatibility strategy for externally consumed URLs. Choose the integration route based on current repository protections and the owner's assignment; this historical plan does not require creating an unnecessary long-lived branch.
5. Verify every catalogue record, all composed live slots, and every referenced SVG; run `docs/Check Library v1.py`, JavaScript syntax tests, browser checks and regression tests.
6. Compare the existing and candidate library rendering, tab counts, question mappings, and People/Feedback/All Answers views. Confirm no accepted card disappeared.
7. Inspect workflow triggers and `runs-on` before merge. For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. See [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) and [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners).
8. Merge only after validation. Verify GitHub Pages publication separately and compare served assets to the merged commit. Do not claim live success from a merge alone.

## Scope guard
The organized folders exist, but canonical paths remain deliberately available. Verify whether `docs/Artwork/Theory and Concepts/` exists in the current checkout before treating that category as implemented; its listing above is a planned layout, not verified current inventory. The six job plans, seven contexts and two integration guides now reside in their Documentation folders. Do not perform mass path changes without the gates above. See [current dependency refresh instructions](README.md) for verified consumers and unresolved external risks.
