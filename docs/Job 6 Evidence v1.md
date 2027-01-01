# Job 6 Evidence v1

The [Job 6 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md#active-checklist) owns eight task checkboxes. This file records source-linked scientific, editability, browser and completion evidence, not a second checklist. Existing assets and previous work must be inspected before receiving credit.

## Completion register

**Job 6 status:** REVIEW REQUIRED (existing artwork and implementation not yet reconciled)  
**Verified task completion:** 0/8 in this register  
**Last verification:** Not performed  
**Canonical Personal-Tools source SHA:** Not recorded  
**Publication state:** Not independently verified

| Task | Status | Source revision and evidence | Observed test / scientific finding | Blocker |
| --- | --- | --- | --- | --- |
| 6A Asset and reference inventory | REVIEW REQUIRED | | | |
| 6B Editable SVG anatomy schema | REVIEW REQUIRED | | | |
| 6C Dinosaur catalogue and navigation | REVIEW REQUIRED | | | |
| 6D Microraptor bone-level demonstration | REVIEW REQUIRED | | | |
| 6E Skull import/separation demonstration | REVIEW REQUIRED | | | |
| 6F Anatomy and pedagogy QA | REVIEW REQUIRED | | | |
| 6G Real browser/edit regression | REVIEW REQUIRED | | | |
| 6H Source and release handoff | REVIEW REQUIRED | | | |

Zero verified tasks does **not** mean zero existing assets or completed work. Use NOT STARTED, IN PROGRESS, REVIEW REQUIRED, BLOCKED or DONE. Record verified source SHAs and actual observed results before changing statuses.

## 6A. Source-confirmed dinosaur inventory

| Species or specimen | Canonical asset path and SHA | Confirmed asset / reference only / not located | Skull/skeleton/other | Provenance and reference | SVG structure and completeness | Fossil-supported / inferred / uncertain | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Microraptor | | REVIEW REQUIRED | | | | | |
| Wendiceratops | | REVIEW REQUIRED | | | | | |
| Daspletosaurus | | REVIEW REQUIRED | | | | | |

Add inventory-confirmed species only. Do not infer that named candidates exist as editable assets or that source bones are independently selectable.

## 6B. Editable anatomy and provenance contract

| Species/specimen and source SHA | Stable semantic SVG ID | Bone/tooth/suture/fenestra/landmark | Original DOM element/path | Evidence for boundary | Confidence/uncertainty | Independent selection/edit test | Original version and rollback |
| --- | --- | --- | --- | --- | --- | --- | --- |

**Minimum record:** specimen or species attribution; reference and reconstruction source; anatomical orientation; original art geometry; stable per-structure IDs; meaningful parent grouping; source-supported versus inferred segmentation; uncertain or occluded boundaries; non-destructive edits; preservation of adjacent geometry and original source. An SVG wrapper around a raster image is not a segmented anatomical SVG.

## 6C. Catalogue and user-facing teaching contract

| Dinosaur entry ID | Source/asset revision | User-visible species/specimen and status | Skull/skeleton preview | Editable parts and limits | Evidence/inference labels | Actual Library discovery test |
| --- | --- | --- | --- | --- | --- | --- |

Do not overstate anatomical certainty or functional editability. Preserve Feedback, People, All Answers and Triangle tabs and public artwork references.

## 6D–6E. Targeted anatomy demonstrations

| Case and specimen | Original SVG SHA | Structure and intended correction/import | Anatomical source and confidence | Changed IDs / before-after art | Selection/edit/reversal observed | Adjacent structure preservation | Result / limitations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Microraptor bone-level correction | | | | | | | |
| Source-confirmed skull separation | | | | | | | |

For each case record the actual original path/structure, exact operation, expected scientific meaning, observed SVG DOM change, rendering, uncertainty, undo/rollback and resulting SHA. If the source is unsuitable, record why and leave the task open; do not manufacture a successful demonstration.

## 6F. Scientific and pedagogy review

| Asset and source SHA | Learning objective | Label-to-structure evidence | Fossil support versus inference | Likely misconception / cognitive load | Review findings and scientific references | Repair and post-repair evidence |
| --- | --- | --- | --- | --- | --- | --- |

**Review order:** (1) specimen attribution and provenance; (2) scientifically defensible structure boundaries and naming; (3) exact label/element alignment; (4) visual relationship and hierarchy; (5) evidence/inference/uncertainty legibility; (6) reversible editing and source fidelity; (7) browser rendering and learner-facing clarity. A native Pedagogy result is not a substitute for anatomical source review.

If native [Pedagogy](../Reasoning/Tools/pedagogy.py) `review_task` executes, record `basis`, `kind`, `full`, coverage, results, missing evidence and revisions. Otherwise label the review manual/editorial and do not claim a native run.

## 6G. Real Library regression and editability

| Test | Expected | Actual environment/source SHA | Observed result | Repaired and rechecked |
| --- | --- | --- | --- | --- |
| Catalogue entry navigation and source identity | | | | |
| Desktop and narrow/mobile layout | | | | |
| SVG selection of a supported structure | | | | |
| Targeted edit and adjacent-element preservation | | | | |
| Undo/redo or reversible restore | | | | |
| Reload and saved state | | | | |
| Missing/uncertain anatomical boundaries | | | | |
| Canonical-to-organized mirror parity | | | | |
| Feedback/People/All Answers/Triangle regressions | | | | |

## 6H. Final reconciliation and handoff

**Verified tasks:** __ / 8; outstanding task IDs and blockers: __.  
**Confirmed catalogue assets:** __; reference-only: __; not located: __.  
**Source-confirmed editable bones/structures:** __; inferred/uncertain: __.  
**Microraptor correction and skull demonstration evidence:** __.  
**Canonical Library source SHA, mirrors and catalogue checks:** __.  
**Browser/scientific review results and limitations:** __.  
**Rollback and independently qualified release subset:** __.  
**Live publication:** Separately owned and verified by [shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md), not inferred from a GitHub commit.

No GitHub-hosted Actions runner minutes without explicit task-specific permission. Preserve original assets and public IDs; never copy unsupported scientific assertions into the teaching catalogue.
