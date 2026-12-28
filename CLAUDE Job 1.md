# Job 1: Individual study cards

## Execution, documentation and handoff

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; remove finished work from active queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 2 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. GitHub-hosted runner minutes still require explicit task-specific permission; use authorised alternatives.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

[Detailed card procedures and sources](CLAUDE%20Job%201%20Extended%20Context.md) · [Composition job](CLAUDE%20Job%202.md) · [Shared release process](CLAUDE%20Release.md)

## 1A. Individual Educational Cards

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
- **Pedagogy:** Follow [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and `Tools/pedagogy.py`. Automated checks do not establish factual truth, good browser rendering, owner approval or measured learning.
- **Evidence:** Record scope, canonical IDs/paths, source and destination revisions, learning objective, relevant question/variation, chosen sources, template/standard, labels, rendered evidence, pedagogy result, defects, repair and owner-review status. Distinguish not reviewed, blocked, needs repair, verified and approved.
- **Completion:** Close each bounded, revision-pinned audit/design scope when its checks, repairs and evidence are complete. Future additions or regressions are new work, not an infinite completion condition. Do not block family audits while waiting for system-wide evaluation.
- **Legacy:** Earlier queues, example compositions, named flagship questions, historical completion counts and former composition execution orders are provenance, not current mandates. Preserve useful examples and specifications in the extended context without letting them govern scope.


Job 1 owns the educational quality of individual cards. Job 2 owns arrangements; Job 3 owns Study Guide integration. Each verified scope can be released independently.

## Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](docs/Organized%20Folders%20v1.md) and [the dependency audit](Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.
