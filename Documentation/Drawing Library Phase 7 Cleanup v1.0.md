# Drawing Library Phase 7 Cleanup v1.0

> **Historical branch-review snapshot.** The candidate and retained-branch lists below describe the review point when this report was written, not the current remote branch inventory. Recheck actual remote refs, ahead commits, open PRs, protections and active workflows against the latest `main` before any deletion. Do not use this report alone as deletion authorization or proof that a listed branch still exists.

## Safe branch retirement

The cleanup workflow `.github/workflows/clean-integrated-branches.yml` now includes nine Drawing Library reorganization branches proven to have **zero commits ahead of main** at the review point. The workflow verifies each exact branch SHA, no open PR, no protection, no active workflow and zero ahead commits against the *current* main before deleting it. It stops without deleting a changed or unmerged branch.

Approved branch candidates: `drawing-library-browser-regression`, `drawing-library-dependency-audit`, `drawing-library-doc-reconciliation`, `drawing-library-regression-phase6`, `drawing-library-runtime-layout`, `drawing-library-single-source`, `drawing-library-structure-migration`, `drawing-library-support-layout-completion`, `drawing-library-automation-guardrails`.

**Retain** `drawing-library-physical-layout`: it has one commit ahead of main. Also retain all other branches with unmerged commits, including `docs/drawing-library-asset-regression`, `cleanup/feedback-obsolete-filenames`, `fix/drawing-library-asset-loading`, `fix/q2-front-runner-catalogue-order`, `fix/q2-replace-v3-with-front-runner`, `repair/library-publish-idempotency`, `repair/q2-front-runner-catalogue-id` and `review/combined-people-three-compositions`. An older branch being behind main does not prove it can be deleted if it has unique commits.

## Compatibility files

No SVG files in `docs/Drawings/` or `docs/Feedback/` may be deleted as redundant: the public paths remain authoritative and are consumed by the Drawing Library and Study Guide. Organized `docs/Artwork/` copies are generated mirrors and provide categorized navigation. Likewise, original support files in `docs/` are canonical; organized `App/`, `Catalogues/`, `Scripts/`, `Mappings/`, `Templates/` and `Workshops/` are synchronized mirrors or runtime compatibility paths. Deleting either side now breaks a tested consumer or the documented one-source workflow.

The no-dual-editing rule, source/mirror check, regression checks and browser tests replace the need to delete compatibility paths. Only an individually demonstrated orphan with no catalogue, HTML, composition, external Study Guide or stored-edit dependency qualifies for future physical deletion. No such orphan has been proven by the Phase 6 coverage.

## Verification and publication

After the cleanup workflow runs, verify the nine branches are absent and `main` remains present. Verify the Pages deployment for the latest main commit separately. A successful source merge or cancelled Pages run is not a live deployment. See [Phase 6 Verification](Drawing%20Library%20Phase%206%20Verification%20v1.0.md).
