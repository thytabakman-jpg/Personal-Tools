# Job 1: Individual study cards

## Purpose and learning outcome

Improve the accuracy, completeness, readability and teaching value of **individual** [People cards](docs/People%20Catalogue%20v1.js), [Feedback cards](docs/Feedback%20Catalogue%20v1.js) and [Theory & Concepts artwork](docs/Drawings/) in [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/). A successful card helps a learner identify, distinguish or apply its concept, has accurate labels and source mappings, follows the appropriate visual standard, and renders correctly. [Job 2](CLAUDE%20Job%202.md) arranges approved cards into compositions; [Job 3](CLAUDE%20Job%203.md) integrates accepted material into the [Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide).

## Start here: direct task routes

| Task | Source and instructions | Evidence |
|---|---|---|
| People | [People catalogue](docs/People%20Catalogue%20v1.js), [canonical Drawings](docs/Drawings/), [People review procedure](CLAUDE%20Job%201%20Extended%20Context.md#1a1-people-card-review) | Verified identity, claims, portrait, labels, mapping and rendering |
| Feedback | [Feedback catalogue](docs/Feedback%20Catalogue%20v1.js), [canonical Feedback SVGs](docs/Feedback/), [Feedback review procedure](CLAUDE%20Job%201%20Extended%20Context.md#1a2-feedback-card-review), [stop-sign template](docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg) | Verified answer identity, explanation, variant, labels and rendering |
| Theory & Concepts | [canonical Drawings](docs/Drawings/), [concept review procedure](CLAUDE%20Job%201%20Extended%20Context.md#1a3-theory--concepts-card-review), [card colour contract](Study%20Guide%20Card%20Colour%20System%20v1.1.md) | Verified concept, distinctions, artwork, labels and rendering |
| Pedagogy evaluation | [Pedagogy specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md), [native implementation](Tools/pedagogy.py), [campaign review](Maintenance/pedagogy_campaign.py), [evaluation procedure](CLAUDE%20Job%201%20Extended%20Context.md#1a4-educational-system-evaluation) | Revision-bound findings, independent judgement and recheck |
| Cross-repository alignment | [Question Card Map](docs/Question%20Card%20Map%20v1.json), [catalogues](docs/Catalogues/), [Study Guide source](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide), [alignment procedure](CLAUDE%20Job%201%20Extended%20Context.md#1a5-cross-repository-github-alignment) | Exact source/destination IDs, revisions, differences and resolutions |

For any assigned question, follow the [question-to-card handoff](CLAUDE%20Job%201%20Extended%20Context.md#operational-handoff-from-question-to-approved-canonical-card). For the established visual exceptions and paired-answer logic, use [Feedback design decisions](CLAUDE%20Job%201%20Extended%20Context.md#feedback-card-design-decisions). For source editing and publication rules, use [Drawing Library AGENTS](docs/AGENTS.md), [Drawing Library README](docs/README.md) and [shared release process](CLAUDE%20Release.md).

## Review sequence

1. **Identify:** Establish the canonical [SVG](docs/Drawings/) or [Feedback SVG](docs/Feedback/), catalogue ID, original question and relevant [mapping](docs/Question%20Card%20Map%20v1.json).
2. **Define:** State the intended learner action: identify, explain, distinguish or apply. Select the relevant [Pedagogy review](Documentation/Tool%20Specifications/Pedagogy%20Specification.md).
3. **Inspect:** Verify facts, exact labels, source identity, approved template, SVG editability and actual rendered appearance.
4. **Repair:** Make bounded source changes, preserve accepted artwork, and synchronise documented mirrors using [Sync Library](docs/Sync%20Library%20v1.py) and [Sync Artwork](docs/Sync%20Artwork%20v1.py) when relevant.
5. **Verify:** Run the applicable [library check](docs/Check%20Library%20v1.py), synchronisation checks and Pedagogy review; record source revision, observed evidence, remaining uncertainty and reviewer status.
6. **Handoff:** Record completed and unresolved scope in [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md), route compositions to [Job 2](CLAUDE%20Job%202.md), integration to [Job 3](CLAUDE%20Job%203.md) and publication to [shared release](CLAUDE%20Release.md).

## Execution, documentation and handoff

**Blockers remain unfinished work.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Count only verified completed work. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; remove finished work from active queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 2 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. GitHub-hosted runner minutes still require explicit task-specific permission; use authorised alternatives.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

[Detailed card procedures and sources](CLAUDE%20Job%201%20Extended%20Context.md) · [Composition job](CLAUDE%20Job%202.md) · [Shared release process](CLAUDE%20Release.md)

## 1A. Individual Educational Cards

**Evaluation objective:** Each family has a declared inventory, a learning objective for reviewed cards, verified content and labels, appropriate design, rendered evidence and revision-pinned repairs. The [Pedagogy specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md) distinguishes structural review from independently demonstrated learning.

Each family audit independently includes inventory and coverage, factual and educational quality, standardized template and variants, **all labels and metadata**, visual/rendered checks, Pedagogy assessment, verified repairs and revision-pinned evidence.

| Subjob | Work | Completion evidence |
|---|---|---|
| **1A.1 People** | All canonical People cards: identities, portrait fidelity, history, defining contributions, concepts, names/dates/titles/labels, mappings, template compliance and teaching value. | Scoped inventory; identity/coverage and factual checks; actual rendering; defects repaired or explicitly dispositioned. |
| **1A.2 Feedback** | All canonical Feedback cards: question/answer identity, explanations, instructional artwork, labels, approved template/variants, coverage and pedagogy. | Answer and variation mappings, educational and rendered review, verified fixes and exceptions. |
| **1A.3 Theory & Concepts** | All canonical concept cards: accuracy, distinctions, conceptual coverage, diagrams, titles/axes/annotations, approved template/variants and pedagogy. | Concept/source checks, rendered and educational review, verified fixes and exceptions. |
| **1A.4 Evaluation** | Apply existing Pedagogy tools and independent expert/visual review across the individual card system; identify systemic weaknesses and measure changes where evidence permits. | Reproducible revision-pinned findings, prioritised remedies and re-evaluation. |
| **1A.5 GitHub Alignment** | Reconcile individual-card canonical assets, labels, identities, catalogues, mappings and active references between Personal-Tools and ICC-System. | Exact cross-repository discrepancies, resolutions, tested revisions and remaining technical owners. |

## Shared standards and operating rules

- **Labels:** Independently audit all applicable titles, subtitles, person and concept names, dates, question IDs, answer identities, filenames, catalogue entries, diagram annotations, relationship labels, category tags and displayed wording. Verify semantics and placement, not only spelling.
- **Templates:** Individual People, Feedback and Theory & Concepts cards each follow their own approved standardized template and permitted variants. Compositions need **design standards**, not an arbitrary rigid one-size-fits-all arrangement. Preserve meaningful differences.
- **Educational design:** State what the learner needs to understand before selecting visuals. All Answers need not show every Feedback card or one box per option. Combined People is not a gallery or an arbitrary timeline. Show supported connections, comparisons and distinctions, not invented historical influence.
- **Canonical reuse:** Do not alter individual source cards merely to make a composition fit. Preserve their internal content, geometry, colours and proportions; change surrounding arrangement, whole-card scale, connectors, composition labels and context. Route actual card defects to 1A.
- **Pedagogy:** Follow [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [Pedagogy implementation](Tools/pedagogy.py). Automated checks do not establish factual truth, good browser rendering, owner approval or measured learning.
- **Evidence:** Record scope, canonical IDs/paths, source and destination revisions, learning objective, relevant question/variation, chosen sources, template/standard, labels, rendered evidence, pedagogy result, defects, repair and owner-review status. Distinguish not reviewed, blocked, needs repair, verified and approved.
- **Completion:** Close each bounded, revision-pinned audit/design scope when its checks, repairs and evidence are complete. Future additions or regressions are new work, not an infinite completion condition. Do not block family audits while waiting for system-wide evaluation.
- **Legacy:** Earlier queues, example compositions, named flagship questions, historical completion counts and former composition execution orders are provenance, not current mandates. Preserve useful examples and specifications in the extended context without letting them govern scope.


[Job 1](CLAUDE%20Job%201.md) owns the educational quality of individual cards. [Job 2](CLAUDE%20Job%202.md) owns arrangements; [Job 3](CLAUDE%20Job%203.md) owns Study Guide integration. Each verified scope can be released independently.

## Drawing Library repository layout and source ownership

For Drawing Library work in [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](docs/Organized%20Folders%20v1.md) and [the dependency audit](Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain [docs/Drawings/](docs/Drawings/), [docs/Feedback/](docs/Feedback/), and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized [docs/Artwork/](docs/Artwork/), [docs/App/](docs/App/), [docs/Catalogues/](docs/Catalogues/), [docs/Mappings/](docs/Mappings/), [docs/Scripts/](docs/Scripts/), [docs/Templates/](docs/Templates/), and [docs/Workshops/](docs/Workshops/) are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using [Sync Library](docs/Sync%20Library%20v1.py): `python3 "docs/Sync Library v1.py" --write` and [Sync Artwork](docs/Sync%20Artwork%20v1.py): `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and [Check Library](docs/Check%20Library%20v1.py): `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.
