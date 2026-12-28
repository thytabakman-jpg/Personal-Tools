# Job 3: Study Guide integration

## Execution, documentation and handoff

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; remove finished work from active queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 4 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. GitHub-hosted runner minutes still require explicit task-specific permission; use authorised alternatives.

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 3 extended context](CLAUDE%20Job%203%20Extended%20Context.md)

Job 3 owns Study Guide selection, layout, identity, mapping, accepted-asset updates and integration. Job 2 owns educational composition decisions, Job 4 owns production Triangle choreography, Job 5 owns Drawing Library features, and the shared release process owns release. Execute only assigned work and follow [CLAUDE.md](CLAUDE.md).

## Active checklist

- [ ] **3A. Variation-aware composition selection:** Map original questions and variations to the correct approved composition or reusable parts using stable answer identity. Handle reordered answers, missing assets and explicit fallback.
- [ ] **3B. Adaptive Learning Companion layout:** Give wide compositions sufficient room while retaining question readability, normal widths for ordinary tabs, responsive behaviour and tab switching.
- [ ] **3C. Accepted card updates:** Investigate and implement an appropriate update path for already accepted linked Library assets in the Study Guide. Prefer changes visible immediately or on refresh when technically possible; if deployment is required, document the reason and process. Library experiments and unaccepted assets must not be added automatically. Check caching, source identity, failure fallback, existing overrides, security and private/public boundaries. Prove the actual behaviour in the target system.

Detailed work, safeguards and acceptance tests are in [Job 3 extended context](CLAUDE%20Job%203%20Extended%20Context.md). Use existing verified static SVG infrastructure and do not repeat completed work unless a regression or changed contract requires it.

## Relevant links

- **SVG component reference:** [SVG Repair (private ChatGPT plugin)](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) is useful for source-level grouping and visual review when qualifying reusable SVG slots. Claude may not have access to the plugin; follow [Library instructions](docs/AGENTS.md) and preserve source references, transforms and definitions. This does not replace runtime integration tests.
- **Library source slots:** [Library app](docs/Library%20App%20v1.js), [Library guidance](docs/README.md), [card link and dependency tool](docs/Card%20Links%20v1.py), [reuse example](docs/Composition%20Templates/Reuse%20Example%20v1.svg) and [Library validator](docs/Check%20Library%20v1.py).
- **2A:** [question and answer data](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json), [question mappings](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/bookMappings.json), [content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) and [Companion rendering](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/scripts/39-modules-companion-development.js).
- **2B:** [Companion editing and layout contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) and [Study Guide source map](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md).
- **Related interactive visuals:** [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), [Triangle editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md) and [Job 5](CLAUDE%20Job%205.md).
- **Source boundary:** [Study Guide instructions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md); keep private question data and source out of the public repository.

## Completion and handoff

For each active task record the exact source and integration SHA, changes, mapping or interface contract, tests and limitations. Check actual rendering and preserve existing behaviour, safe conflict handling and recoverable fallback. Job 2 owns educational approval. Hand verified implementation to [the shared release process](CLAUDE%20Release.md); publication and live verification are separate. No unauthorised GitHub-hosted runner minutes or publication.

## Interactive visuals boundary

Shared interactive Triangle renderer and adapter work now belongs to Job 5, including its source identity and compatibility contract. Job 3 focuses on Study Guide educational content, accepted card updates, selection and width. The linked extended context retains the former 2C specification for use by Job 5.
