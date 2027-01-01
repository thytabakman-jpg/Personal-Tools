# Job 3: Study Guide integration

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Starting Point


### Start here

**Learning and technical outcome:** Learners see the **correct approved composition for the original question or variation**, can interpret its intended educational relationship alongside readable question text, and receive verified updates to accepted cards without silently substituting experimental Library artwork. **Success evidence:** stable answer identity, correct composition-to-question alignment, readable visual meaning in the actual target, and source-to-target revision fidelity.

| Stage | Work | Evidence |
| --- | --- | --- |
| [3A](#active-checklist) | Variation-aware composition selection | Exact question/answer identities, deterministic mappings, fallback and target tests |
| [3B](#active-checklist) | Adaptive Learning Companion width | Real desktop/mobile render, tab switching, readable question and regressions |
| [3C](#active-checklist) | Accepted card update propagation | Source-to-target revision, refresh/deploy behaviour, conflict recovery and readback |

**Workflow:** Use [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md) for approved composition inputs, then execute the next unchecked task's **Do / Deliver / Complete when**. Record exact source/target SHAs and observed behaviour in [Job 3 Evidence](../../../docs/Job%203%20Evidence%20v1.md); tick its box only after tests pass and commit implementation plus evidence. Work on independent tasks while waiting for an owner decision. Do not infer that a candidate is approved or that a source commit is deployed.

**Primary references:** [Extended technical context](../Claude%20Extended%20Context/CLAUDE%20Job%203%20Extended%20Context.md) · [Evidence register](../../../docs/Job%203%20Evidence%20v1.md) · [Job 2 compositions](CLAUDE%20Job%202.md) · [Study Guide source map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Knowledge%20Web.md) · [Shared release](../CLAUDE%20Release.md).

## Ownership and Authority


### Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](../../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Prepare Library v1.py" --write`; verify with `python3 "docs/Prepare Library v1.py" --check`, which runs the underlying library, artwork and reference checks. Keep `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py` available for targeted diagnosis. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

## Navigation


### Relevant links

- **SVG component reference:** [SVG Repair (private ChatGPT plugin)](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) is useful for source-level grouping and visual review when qualifying reusable SVG slots. Claude may not have access to the plugin; follow [Library instructions](../../../docs/AGENTS.md) and preserve source references, transforms and definitions. This does not replace runtime integration tests.
- **Library source slots:** [Library app](../../../docs/Library%20App%20v1.js), [Library guidance](../../../docs/README.md), [card link and dependency tool](../../../docs/Card%20Links%20v1.py), [reuse example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg) and [Library validator](../../../docs/Check%20Library%20v1.py).
- **3A:** [question and answer data](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json), [question mappings](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/bookMappings.json), [content editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) and [Companion rendering](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/scripts/39-modules-companion-development.js).
- **3B:** [Companion editing and layout contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) and [Study Guide source map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Knowledge%20Web.md).
- **Related interactive visuals:** [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/README.md), [Triangle editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md) and [Job 5](CLAUDE%20Job%205.md).
- **Source boundary:** [Study Guide instructions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md); keep private question data and source out of the public repository.

## Operating Instructions


### Active checklist

- [ ] **3A. Variation-aware composition selection**
  - **Do:** Audit the private original-question and variation records, stable answer/concept IDs, Job 2-approved compositions, native target records and source-slot dependencies. Confirm that each selected composition teaches the intended distinction for the active variation, not merely that its asset ID exists. Implement deterministic selection by stable identity, not displayed A/B/C/D; prevent an unapproved composition from entering an accepted target. Handle missing sources, reorderings, partial mappings and explicit fallback without substituting unrelated artwork.
  - **Deliver:** Versioned selection/mapping implementation in the authoritative Study Guide source plus [Job 3 Evidence](../../../docs/Job%203%20Evidence%20v1.md) mapping matrix and original/variation test results for first-six IDs **1046, 169, 361, 679, 1051, 1095**.
  - **Complete when:** All six original families and representative available variations are accounted for; answer reordering, missing assets, tab switching, reload, conflicting revisions and fallback have observed target tests, with no silent incorrect composition. Test a deliberately mismatched composition to verify the system rejects it; record the expected and observed learner-facing result.
- [ ] **3B. Adaptive Learning Companion layout**
  - **Do:** Inspect actual target panel, breakpoints, SVG dimensions, question area and tab state. Implement content-aware width for wide compositions without changing ordinary tabs; preserve readability, keyboard behaviour, mobile scrolling and stable aspect ratio. Verify the learner can still follow chronology, comparison or relationship connectors at each representative viewport, not just read individual labels.
  - **Deliver:** Native Study Guide layout changes and before/after wide/narrow render evidence in [Job 3 Evidence](../../../docs/Job%203%20Evidence%20v1.md).
  - **Complete when:** Real desktop/mobile target tests show wide compositions readable, ordinary tabs restored on switch, no clipping/distortion and question text remains usable; the instructional relationship remains interpretable, and regressions and limits are documented.
- [ ] **3C. Accepted card updates**
  - **Do:** Trace the complete accepted-card path from canonical Library SVG/catalogue and approval through source-slot or snapshot transport to native Study Guide target, caching, overrides and deployed revision. Compare before/after teaching content and meaning, not only file hashes. Implement a safe repeatable refresh/update path only for accepted linked assets. Prevent experimental/unsaved artwork and stale fallback from overwriting accepted target state.
  - **Deliver:** Documented and implemented revision-aware update mechanism, reconciliation/rollback record, and observed immediate/refresh/deploy behaviour in [Job 3 Evidence](../../../docs/Job%203%20Evidence%20v1.md).
  - **Complete when:** Changing an accepted test card propagates by the documented trigger to the correct target and survives reload/redeploy, while unapproved edits, missing sources, concurrent target edits and stale revisions fail safely; actual browser readback confirms the result and the accepted teaching meaning is preserved.

Detailed work, safeguards and acceptance tests are in [Job 3 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%203%20Extended%20Context.md). Use existing verified static SVG infrastructure and do not repeat completed work unless a regression or changed contract requires it.


### Interactive visuals boundary

Shared interactive Triangle renderer and adapter work now belongs to Job 5, including its source identity and compatibility contract. Job 3 focuses on Study Guide educational content, accepted card updates, selection and width. The linked extended context retains the former 2C specification for use by Job 5.

## Verification and Completion


### Completion and handoff rules

1. **Close 3A, 3B or 3C** only after its named deliverable, original/variation identity coverage, revision-pinned implementation, negative-path checks and observed target rendering are documented. Record a verified no-change outcome with inspected source and target SHAs.
2. **Declare Job 3 DONE** only when all **3 boxes** are checked, the evidence register shows each stage DONE, and source-to-target mappings, fallback, width and accepted-update behaviour have passed relevant regressions. Commit the evidence and checklist.
3. **If incomplete**, retain unchecked IDs, record the verified completion count out of 3, actual blockers and unaffected completed work. Do not treat missing Job 2 approval as permission to install a candidate; test selection logic with fixtures until approved inputs are available.
4. **Ownership:** Job 1 owns individual card content, Job 2 owns composition design and owner approval, Job 3 owns native Study Guide mapping, selection, layout and accepted-card updates, Job 5 owns shared interactive runtime. Shared release owns publication and live verification. No paid or limited Actions allowances without explicit task-specific permission.


### Reference: implementation and release handoff

For each active task record the exact source and integration SHA, changes, mapping or interface contract, tests and limitations. Check actual rendering and preserve existing behaviour, safe conflict handling and recoverable fallback. Job 2 owns educational approval. Hand verified implementation to [the shared release process](../CLAUDE%20Release.md); publication and live verification are separate. No unauthorised paid or limited compute or publication.

## Exceptions and Boundaries


### Reference: six-job orchestration rules

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; retain checked Job 3 boxes and their revision-pinned evidence; remove only obsolete duplicate queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 4 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. Use authorized free compute; paid or limited allowances require explicit task-specific permission.

[Shared context](../Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md) · [Job 3 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%203%20Extended%20Context.md)

Job 3 owns Study Guide selection, layout, identity, mapping, accepted-asset updates and integration. [Job 2](CLAUDE%20Job%202.md) owns educational composition decisions and records approved composition IDs, source revisions, dependencies and owner review in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md); Job 4 owns production Triangle choreography, Job 5 owns Drawing Library features, and the shared release process owns release. Execute only assigned work and follow [CLAUDE.md](../../../CLAUDE.md).
