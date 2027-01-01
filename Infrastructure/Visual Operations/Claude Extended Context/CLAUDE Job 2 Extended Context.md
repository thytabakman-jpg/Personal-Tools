# Job 2 extended context: Educational compositions and integration references

**For agents entering through this document:**

[Job 2 main](../Claude%20Jobs/CLAUDE%20Job%202.md) · [Composition design and owner decisions](CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence) · [Shared context](CLAUDE%20Extended%20Context.md) · [Job 3 technical integration](../Claude%20Jobs/CLAUDE%20Job%203.md) · [Release](../CLAUDE%20Release.md)

## Role and Scope


### Purpose and ownership

[Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) owns **All Answers, Combined People, composition standards, educational evaluation and composition-source alignment**. Its task is to turn approved individual [People](../../../docs/People%20Catalogue%20v1.js), [Feedback](../../../docs/Feedback%20Catalogue%20v1.js) and [Theory & Concepts](../../../docs/Drawings/) assets into meaningful teaching arrangements. The detailed [composition procedures](CLAUDE%20Job%201%20Extended%20Context.md#composition-reference-procedures-owned-by-job-2), [owner-led first-six decisions](CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence) and [Pedagogy specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) guide this work.

The technical material retained below documents dependencies and handoff requirements. **[Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md)** owns variation-aware target selection, Study Guide adaptive width, native transfer, revision reconciliation and cross-repository integration. **[Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md)** owns interactive library and inspector capabilities. **[Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md)** owns production Triangle behaviour. This file is a technical reference for Job 2 and its downstream handoffs, rather than an additional implementation queue.

## Starting Point


### Current task routing and evidence

The authoritative [Job 2 checklist](../Claude%20Jobs/CLAUDE%20Job%202.md#assignment-and-checklist) has **20 checkboxes**. Its [evidence register](../../../docs/Job%202%20Evidence%20v1.md) tracks deliverables, owner review, source revisions and completion: **2A Combined People (5), 2B All Answers (5), 2C Standards (4), 2D Pedagogy/visual QA (4), 2E source alignment/handoff (2)**. Keep checked tasks and evidence instead of deleting them from the tracker. Do not interpret legacy `2A.1 All Answers` or `2A.2 Combined People` labels as current task IDs. Preserve older source/slot technical material as references, not a competing task queue.

**Current milestone:** First six Purple Book originals 1046, 169, 361, 679, 1051, 1095; Combined People first, then All Answers. The priority 120 and full 1,100 are subsequent, separately bounded expansion scopes, not automatically complete or automatically required for the first-six milestone. Do not assume an existing candidate is owner-approved. Record all owner decisions and explicit exceptions with a revision. Historical review links and procedures below remain available.

#### Combined People design standards (2C.2 output location)

Derive the eventual approved standards from first-six actual rendered examples and owner choices. Record supported chronology, contribution, influence versus disagreement, source-card fidelity, timeline/network alternatives, spacing, connectors, legibility and exception criteria. **Do not treat this placeholder as completed standards or owner approval.** Preserve the Question 1 Freud–Lazarus disagreement and any verified owner preferences.

#### All Answers design standards (2C.3 output location)

Derive the eventual approved standards from first-six rendered examples and owner choices. Record question-specific learning goals, original answer identity, relevant Feedback/Theory source selection, meaningful comparisons, omissions, alternative layouts, source-slot integrity, legibility and exception criteria. **Do not treat this placeholder as completed standards or owner approval.**

#### Expansion batch contract (2C.4 output location)

For each separately assigned batch, record question IDs, original/variation scope, candidate/approved/released state, source IDs and SHAs, learning goal, rendered review, owner decisions, QA, canonical files, handoff and a distinct completion denominator. Preserve first-six evidence as its own milestone; never infer that approval or completion automatically extends to other questions.


### Task-to-source navigation

| Need | Direct source |
|---|---|
| Composition purpose and standards | [Job 2 main](../Claude%20Jobs/CLAUDE%20Job%202.md), [composition procedures](CLAUDE%20Job%201%20Extended%20Context.md#composition-reference-procedures-owned-by-job-2), [Pedagogy implementation](../../../Reasoning/Tools/pedagogy.py) |
| Canonical individual assets | [People catalogue](../../../docs/People%20Catalogue%20v1.js), [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js), [Drawings](../../../docs/Drawings/), [Feedback SVGs](../../../docs/Feedback/) |
| Composition slots and browser rendering | [Library App](../../../docs/Library%20App%20v1.js), [reuse example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg), [library validator](../../../docs/Check%20Library%20v1.py) |
| Original questions and variations | [Purple Book data](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json), [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Knowledge%20Web.md) |
| Study Guide destination and transfer | [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md), [content editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) |
| Publishing and verification | [Shared release](../CLAUDE%20Release.md), [Drawing Library README](../../../docs/README.md), [source layout guide](../../../docs/Organized%20Folders%20v1.md) |

## Ownership and Authority


### Operational source map

| Source or owner | Purpose | Edit boundary |
|---|---|---|
| [Library App](../../../docs/Library%20App%20v1.js), `fillSlots` | Library-only runtime slot resolution | [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) owns cross-system integration; [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) verifies composition presentation |
| [Library Catalogue](../../../docs/Library%20Catalogue%20v1.js), [People Catalogue](../../../docs/People%20Catalogue%20v1.js), [Feedback Catalogue](../../../docs/Feedback%20Catalogue%20v1.js) | Registered canonical artwork paths | Preserve IDs and references; migration requires reverse dependency scan |
| [Feedback SVGs](../../../docs/Feedback/), [Drawings](../../../docs/Drawings/) | Individual canonical artwork and compositions | Job 1 approves originals; [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) owns composition layouts |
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
| Composition | Drawing Library composition SVG/manifest; [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) approval | Ordered source slots, placement and labels, dependency IDs |
| Question/answer mapping | Existing Study Guide original dataset and mapping records | Original question ID, exact original answer identity, concept, variation, destination |
| Target content | Study Guide native revisioned editor or documented static source | Target type/ID, stored revision, last source revision, effective precedence |
| Sync evidence | Small tracking ledger linked to existing source, not competing content | Last verified source/target, result, conflict, render and reconciliation state |

Resolve rename/deletion dependencies, repeated slots, ID collisions, nested references (currently unsupported), accessibility, colour/fidelity, viewBox and clipping before promising generality. Test local browser source edits separately from published revisions. A downloadable flattened SVG can be a valid transport but is not a live dependency; record it as materialised and regenerate deterministically on approved source changes.


## Navigation


### Variation-aware composition selection (technical reference for [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md))

Inspect actual original/variation question data, stable question and answer IDs, existing destination mapping and available composition source slots. Implement deterministic selection of the appropriate **approved** composition or reusable parts for the current original or variation context; preserve identity when answers are shuffled and do not map by A/B/C/D. Distinguish technical selection from [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md)'s educational decision about what a variation teaches. If a variant has no approved composition, use an explicit documented missing/unavailable state rather than unrelated artwork. Test all six flagship original families (1046, 169, 361, 679, 1051, 1095) and representative available variations, including reordered answers, missing assets, tab switching, reload and source revisions. Verify both Library and Study Guide display where supported. Record mappings, exceptions, tested revisions, live state and regression evidence.

### Adaptive Learning Companion layout (technical reference for [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md))

Inspect actual Study Guide panel CSS, container dimensions, SVG sizing, selected-tab state and breakpoints before editing. Provide additional usable width when a wide educational composition needs it, especially Combined People; restore normal width for ordinary tabs. Preserve readable question area, keyboard/tab behaviour, narrow-screen layout, aspect ratios and existing visuals. Prefer simple tab/content-aware sizing without continuous measurement loops. Test representative first-six questions, switching People/Combined People and ordinary tabs, wide and narrow compositions, desktop/mobile viewports, clipping, distortion, scroll and resize. Coordinate composition-specific width needs with Job 2A, but retain implementation and regression ownership here. Record source revision, screenshots or measured evidence, deployment status and unresolved limits. Do not treat documentation as implementation or authorization to publish.

### Shared interactive visual infrastructure (technical reference for [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md))

Inventory authoritative ICC-System runtime dependencies with [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md); establish a shared renderer or thin versioned adapter, stable object identity, source revisions, dependency/version requirements, update/invalidation and compatibility contract. Verify actual source-update propagation, rendering fidelity, geometry, semantic colours, transparency, glow, labels, state, supported input and revision consistency. Preserve private/public boundaries; no private source or credentials in public artifacts. Where runtime reuse is infeasible, document the exact constraint and supported fallback. Test shared renderer compatibility, resource lifecycle and regressions; do not create a parallel drifting engine. [Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) owns production choreography; [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md) owns catalogue, preview UI, inspector, library-specific profiling and end-user acceptance. Provide Job 5 with a tested interface and limitations. Reuse existing verified static SVG infrastructure and preserve its contracts.


### Repository layout cross-reference (current)

For Drawing Library assets, the canonical editable files are under [docs/Drawings/](../../../docs/Drawings/), [docs/Feedback/](../../../docs/Feedback/) and the original files in `docs/`. The categorised [docs/Artwork/](../../../docs/Artwork/) and organized [docs/App/](../../../docs/App/), [docs/Catalogues/](../../../docs/Catalogues/), [docs/Mappings/](../../../docs/Mappings/), [docs/Scripts/](../../../docs/Scripts/), [docs/Templates/](../../../docs/Templates/) and [docs/Workshops/](../../../docs/Workshops/) folders are synchronized copies, not alternative editing sources. Consult [Organized Folders v1](../../../docs/Organized%20Folders%20v1.md) and [Drawing Library Dependency Audit v1.0](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). After canonical edits, run [Sync Library](../../../docs/Sync%20Library%20v1.py): `python3 "docs/Sync Library v1.py" --write` and [Sync Artwork](../../../docs/Sync%20Artwork%20v1.py): `python3 "docs/Sync Artwork v1.py" --write`, then check both mirrors and catalogue integrity. Preserve legacy public artwork URLs and saved browser edits. This cross-reference supplements, rather than supersedes, the task-specific requirements and links above.

## Operating Instructions


### Technical contracts and regression checks

**Architecture boundary:** [Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md) owns the original card; Job 2A owns the arrangement of cards; [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) owns IDs, source-slot resolution, target mapping, transfer, revision checks and reconciliation. Source-slot SVG composition in [Library App](../../../docs/Library%20App%20v1.js) is a library runtime feature, **not** native SVG nesting, and not automatic cross-repository synchronization. An exported/flattened SVG is a snapshot. Keep these three states separate in the UI, ledger and tests.

**Current authoritative references:** [Library App](../../../docs/Library%20App%20v1.js), [library guidance](../../../docs/README.md), [library validator](../../../docs/Check%20Library%20v1.py), [composition example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg), [Study Guide content editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [SVG resources](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md), and [question packages](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md). Check current source before selecting an editor route or interpreting revision precedence.

**Minimum transfer record:** `canonical_asset_id | canonical_path | source_sha | approved_state | composition_id | original_question_id | original_answer_text_or_concept_id | target_kind | target_id | target_revision_before | target_revision_after | transfer_mode(live-slot/snapshot/native) | validation_state | live_readback_state | visual_state | git_reconciled_sha | failure_or_conflict`. One source may feed many targets; one target may depend on multiple sources. Never use displayed answer letter as a durable key.

**Dry-run-first protocol:** enumerate dependencies and affected targets; identify blanks, missing catalogue records, ambiguous mappings, unsupported nested slots, name collisions, target edit permissions, and current target revisions. Show exact intended replacements and deletions. A failed check blocks the affected target without overwriting it. On apply, use the documented native Study Guide editor for the target type; read back the resulting revision, reload the actual view, check shuffled answers and variations, and reconcile to deployable source. Retain rollback metadata. A repeated operation on the same source/target revision is a no-op.

**Regression matrix:** (1) one source in two compositions; (2) one composition with multiple sources; (3) same source repeated in a composition; (4) source changed after publication; (5) browser-only unsaved edit; (6) exported snapshot remains unchanged; (7) invalid/missing source; (8) rename/delete; (9) colour and inherited font fidelity; (10) ID collisions; (11) original versus shuffled answer; (12) original versus variation; (13) conflict/partial failure; (14) stale fallback after reload and subsequent deployment. Record source commit, target revision, browser/runtime and expected/observed results. Do not call the entire bridge complete based on the existing Chromium library-only test.

**Integration decisions:** Verify the existing stable ID, rename migration, target format, update trigger, revision authority, reconciliation, collision handling, rollback, fallback precedence and owner-visible status in current source before changing them.


Keep canonical artwork in the Drawing Library and question/answer data in the private Study Guide. Library source slots, flattened snapshots and native target content are different representations; verify their actual update and reconciliation paths. Prevent stale fallbacks from overwriting newer content. Confirm reverse dependencies before removal or renaming. Avoid copying private source, question data or credentials into the public repository.

## Verification and Completion


### Completion and release handoff

For each applicable task record the source and integration SHA, affected identities, source and target revisions, test results, rendered checks, failures, recovery and known limits. Preserve approved cards, established behaviours and the single-source-of-truth boundary. Hand a qualified implementation or independently testable subset to [shared release](../CLAUDE%20Release.md); [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) owns Study Guide integration and revision reconciliation. Do not treat a source commit as a live release.
