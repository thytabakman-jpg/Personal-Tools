# Job 3 extended context: Study Guide integration

**For agents entering through this document:**

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

**Current routing:** 3A selection, 3B adaptive width and 3C accepted-card updates. The former 2C runtime contract belongs to Job 5. Source-slot lifecycle, transfer records, regression checks and safeguards below remain applicable to Job 3 where relevant. For accepted existing assets investigate immediate, refresh and deployment paths without treating Library experiments as accepted content.

## Ownership and Authority


### Operational source map

| Source or owner | Purpose | Edit boundary |
|---|---|---|
| [Library App](../../../docs/Library%20App%20v1.js), `fillSlots` | Library-only runtime slot resolution | Job 5 Library runtime; Job 3 verifies integration |
| [Library Catalogue](../../../docs/Library%20Catalogue%20v1.js), [People Catalogue](../../../docs/People%20Catalogue%20v1.js), [Feedback Catalogue](../../../docs/Feedback%20Catalogue%20v1.js) | Registered canonical artwork paths | Preserve IDs and references; migration requires reverse dependency scan |
| [Feedback SVGs](../../../docs/Feedback/), [Drawings](../../../docs/Drawings/) | Individual canonical artwork and compositions | Job 1 approves originals; Job 2 approves composition layouts |
| [Reuse Example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg) | Technical source-slot fixture | Not an approved teaching composition |
| [Library validator](../../../docs/Check%20Library%20v1.py) | Catalogue, SVG syntax and non-nested slot validation | Existing check, not a cross-repo test |
| [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Knowledge%20Web.md) | Private target navigation | Verify current authoritative branch; no private data in this public repo |
| [Content editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) | Original-answer rich SVG and question-family batches | Exact original answer identity, revisioned native edit |
| [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) | Authored tabs and independent blocks | Select `replace_tab_svg`, `replace_tab_content` or `set_tab_svg` by target |
| [Companion source](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/shared/data/companion-tabs.json) | Deployable Companion default/override state | Reconcile exact target, never overwrite unrelated entries |
| [Static resources](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md) | Static SVG literals owned by modules | Staging/export path, not native Companion or Feedback editor |

### System lifecycle and ownership

| Object | Authority | Minimum traceability |
|---|---|---|
| Canonical artwork | Committed Drawing Library SVG and catalogue; Job 1 approval | Stable asset ID/path, type, revision, approval |
| Composition | Drawing Library composition SVG/manifest; Job 2 approval | Ordered source slots, placement and labels, dependency IDs |
| Question/answer mapping | Existing Study Guide original dataset and mapping records | Original question ID, exact original answer identity, concept, variation, destination |
| Target content | Study Guide native revisioned editor or documented static source | Target type/ID, stored revision, last source revision, effective precedence |
| Sync evidence | Small tracking ledger linked to existing source, not competing content | Last verified source/target, result, conflict, render and reconciliation state |

Resolve rename/deletion dependencies, repeated slots, ID collisions, nested references (currently unsupported), accessibility, colour/fidelity, viewBox and clipping before promising generality. Test local browser source edits separately from published revisions. A downloadable flattened SVG can be a valid transport but is not a live dependency; record it as materialised and regenerate deterministically on approved source changes.


## Navigation


### Historical technical reference: shared infrastructure

[Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) · [Shared context](CLAUDE%20Extended%20Context.md)


### Historical 2C: Shared interactive visual infrastructure (Job 5 reference only)

**Historical 2C requirements, executed by Job 5:** Job 5A–5B inventories authoritative ICC-System runtime dependencies; Job 5E establishes the shared renderer or thin versioned adapter, stable object identity, source revisions, dependency/version requirements, update/invalidation and compatibility contract. Job 5 verifies source-update propagation, rendering fidelity, geometry, semantic colours, transparency, glow, labels, state, input, resource lifecycle and revision consistency, while preserving private/public boundaries and preventing a parallel drifting engine. Where reuse is infeasible, Job 5 records the constraint and accurate fallback. **Job 3 consumes the versioned interface and verifies native Study Guide compatibility**, supplying its target-side requirements and regression results to Job 5; it does not own or reimplement the shared renderer. Job 4 owns production choreography. Preserve existing verified static SVG contracts.


### Repository layout cross-reference (current)

For Drawing Library assets, the canonical editable files are under `docs/Drawings/`, `docs/Feedback/` and the original files in `docs/`. The categorized `docs/Artwork/` and organized `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` folders are synchronized copies, not alternative editing sources. Consult [Organized Folders v1](../../../docs/Organized%20Folders%20v1.md) and [Drawing Library Dependency Audit v1.0](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). After canonical edits, run `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`, then check both mirrors and catalogue integrity. Preserve legacy public artwork URLs and saved browser edits. This cross-reference supplements, rather than supersedes, the task-specific requirements and links above.

## Operating Instructions


### 3A. Variation-aware composition selection

Inspect actual original/variation question data, stable question and answer IDs, existing destination mapping and available composition source slots. Implement deterministic selection of the appropriate **approved** composition or reusable parts for the current original or variation context; preserve identity when answers are shuffled and do not map by A/B/C/D. Distinguish technical selection from Job 2's educational decision about what a variation teaches. If a variant has no approved composition, use an explicit documented missing/unavailable state rather than unrelated artwork. Test all six flagship original families (1046, 169, 361, 679, 1051, 1095) and representative available variations, including reordered answers, missing assets, tab switching, reload and source revisions. Verify both Library and Study Guide display where supported. Record mappings, exceptions, tested revisions, live state and regression evidence.

### 3B. Adaptive Learning Companion layout

Inspect actual Study Guide panel CSS, container dimensions, SVG sizing, selected-tab state and breakpoints before editing. Provide additional usable width when a wide educational composition needs it, especially Combined People; restore normal width for ordinary tabs. Preserve readable question area, keyboard/tab behaviour, narrow-screen layout, aspect ratios and existing visuals. Prefer simple tab/content-aware sizing without continuous measurement loops. Test representative first-six questions, switching People/Combined People and ordinary tabs, wide and narrow compositions, desktop/mobile viewports, clipping, distortion, scroll and resize. Coordinate composition-specific width needs with Job 2, but retain implementation and regression ownership here. Record source revision, screenshots or measured evidence, deployment status and unresolved limits. Do not treat documentation as implementation or authorization to publish.


### 3C. Accepted-card update propagation

An update must preserve the accepted teaching meaning, stable question/answer identity and owner-approved arrangement. A newer Library revision is not automatically accepted Study Guide content. Inspect live-slot, materialised snapshot and native-edit routes; document the actual immediate/refresh/deploy trigger, cache invalidation, source and target revision precedence, conflict detection, rollback and readback. Test source edits, reload, unsaved experiments, target overrides, missing assets and redeploy. Prevent unapproved changes and stale fallback from overwriting accepted content.

**Pedagogy review:** Check that the right approved teaching representation reaches the right learner context, width preserves visual meaning, and accepted updates retain instructional identity. Record real target screenshots and revision-bound observations. Native Pedagogy output, when available, supplements but does not replace factual and target-runtime verification.

### Technical contracts and regression checks

**Architecture boundary:** Job 1 owns the original card; Job 2 owns composition arrangement and approval; Job 3 owns IDs, source-slot resolution, target mapping, transfer, revision checks and reconciliation. Source-slot SVG composition in `docs/Library App v1.js` is a library runtime feature, **not** native SVG nesting, and not automatic cross-repository synchronization. An exported/flattened SVG is a snapshot. Keep these three states separate in the UI, ledger and tests.

**Current authoritative references:** [Library App](../../../docs/Library%20App%20v1.js), [library guidance](../../../docs/README.md), [library validator](../../../docs/Check%20Library%20v1.py), [composition example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg), [Study Guide content editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [SVG resources](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md), and [question packages](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md). Check current source before selecting an editor route or interpreting revision precedence.

**Minimum transfer record:** `canonical_asset_id | canonical_path | source_sha | approved_state | composition_id | original_question_id | original_answer_text_or_concept_id | target_kind | target_id | target_revision_before | target_revision_after | transfer_mode(live-slot/snapshot/native) | validation_state | live_readback_state | visual_state | git_reconciled_sha | failure_or_conflict`. One source may feed many targets; one target may depend on multiple sources. Never use displayed answer letter as a durable key.

**Dry-run-first protocol:** enumerate dependencies and affected targets; identify blanks, missing catalogue records, ambiguous mappings, unsupported nested slots, name collisions, target edit permissions, and current target revisions. Show exact intended replacements and deletions. A failed check blocks the affected target without overwriting it. On apply, use the documented native Study Guide editor for the target type; read back the resulting revision, reload the actual view, check shuffled answers and variations, and reconcile to deployable source. Retain rollback metadata. A repeated operation on the same source/target revision is a no-op.

**Regression matrix:** (1) one source in two compositions; (2) one composition with multiple sources; (3) same source repeated in a composition; (4) source changed after publication; (5) browser-only unsaved edit; (6) exported snapshot remains unchanged; (7) invalid/missing source; (8) rename/delete; (9) colour and inherited font fidelity; (10) ID collisions; (11) original versus shuffled answer; (12) original versus variation; (13) conflict/partial failure; (14) stale fallback after reload and subsequent deployment. Record source commit, target revision, browser/runtime and expected/observed results. Do not call the entire bridge complete based on the existing Chromium library-only test.

**Integration decisions:** Verify the existing stable ID, rename migration, target format, update trigger, revision authority, reconciliation, collision handling, rollback, fallback precedence and owner-visible status in current source before changing them.


Keep canonical artwork in the Drawing Library and question/answer data in the private Study Guide. Library source slots, flattened snapshots and native target content are different representations; verify their actual update and reconciliation paths. Prevent stale fallbacks from overwriting newer content. Confirm reverse dependencies before removal or renaming. Avoid copying private source, question data or credentials into the public repository.

## Verification and Completion


### Completion and release handoff

For each applicable task record the source and integration SHA, affected identities, source and target revisions, test results, rendered checks, failures, recovery and known limits. Preserve approved cards, established behaviours and the single-source-of-truth boundary. Hand a qualified implementation or independently testable subset to [shared release process](../CLAUDE%20Release.md); publication and live verification are separate. Do not treat a source commit as a live release.
