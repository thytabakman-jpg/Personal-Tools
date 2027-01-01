# Job 2: Study compositions

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Role and Scope

### Reference: purpose and learning outcome

Build and improve educational compositions in [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) that help learners understand **relationships between concepts, answers and people**. [All Answers](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1b-educational-composition-procedures-and-standards) combines relevant [Feedback](../../../docs/Feedback/) and [Theory & Concepts artwork](../../../docs/Drawings/); Combined People arranges approved [People cards](../../../docs/People%20Catalogue%20v1.js) to explain accurate historical and conceptual relationships. [Job 1](CLAUDE%20Job%201.md) owns individual cards; [Job 3](CLAUDE%20Job%203.md) owns technical Study Guide integration and adaptive width. Use [shared release](../CLAUDE%20Release.md) for publication.


## Starting Point


### Start here

**Learning outcome:** A learner can identify the relevant people or answer concepts, explain their supported relationships, and distinguish the correct idea from plausible alternatives using the composition rather than merely recognising familiar artwork.

**Goal:** Build and verify **Combined People** and **All Answers** compositions from existing canonical individual cards, establish evidence-based standards, evaluate and repair the compositions, then align their GitHub references and hand off native integration. **Work in order.**

| Stage | Work | Checkboxes | Output |
| --- | --- | ---: | --- |
| [Phase 2A](#2a-combined-people-5-jobs) | Combined People | 5 | Owner-reviewed first-six People compositions |
| [Phase 2B](#2b-all-answers-5-jobs) | All Answers | 5 | Owner-reviewed first-six answer compositions |
| [Phase 2C](#2c-composition-standards-4-jobs) | Standards | 4 | Validated, adaptable design grammar |
| [Phase 2D](#2d-pedagogy-and-visual-qa-4-jobs) | Pedagogy and visual QA | 4 | Repaired, rechecked compositions |
| [Phase 2E](#2e-github-alignment-and-handoff-2-jobs) | Alignment and handoff | 2 | Revision-pinned integration contract |

**Design and embedded-SVG implementation directive (owner, 2026-12-28):** Before designing, inspect the **actual** [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/), [Library App source-slot renderer](../../../docs/Library%20App%20v1.js), [source-slot example](../../../docs/Composition%20Templates/Reuse%20Example%20v1.svg), canonical [People](../../../docs/People%20Catalogue%20v1.js), [Feedback](../../../docs/Feedback%20Catalogue%20v1.js), [Theory & Concepts](../../../docs/Library%20Catalogue%20v1.js) and existing Combined People / All Answers versions. **Build compositions using the Library's live embedded SVG source-slot system:** `<svg data-source="Drawings/..." x="..." y="..." width="..." height="..."/>` (or `Feedback/...`), with optional `data-view` and `data-label`; the Library renderer resolves current source artwork and namespaces embedded IDs. Preserve stable source identities and editability; do **not** substitute flattened images, copied standalone `<g>` snapshots or an unrelated embedding mechanism for reusable cards. Source slots currently do not support nesting: verify dependencies and actual rendered output. Inspect the existing **Question 1 Professional Boundaries / Combined Front Runner** and **Question 3 Therapeutic Approaches / Original Tidied** variants as promising but imperfect design references; locate the actual version records rather than guessing filenames or treating them as owner-approved. Use native [Pedagogy](../../../Reasoning/Tools/pedagogy.py) and its [specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md), question-specific educational reasoning, and the wider Library's visual vocabulary to choose and improve layouts that best teach relationships and distinctions. Do not mechanically copy one layout across questions. Record the source-slot and Pedagogy evidence in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md), and keep relevant documentation current as repairs are made.

**Teaching check for every composition:** Record (1) the precise learner question, (2) the relationship or distinction represented, (3) how visual positioning, labels and connections communicate it, (4) the likely misconception and how the design corrects it, and (5) what evidence supports the teaching claim. A composition that only displays cards without communicating a relationship does not pass.

**Workflow:** Read the next unchecked task → perform **Do** → produce **Deliver** → verify **Complete when** → record source SHA and evidence in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md) → change `[ ]` to `[x]` in this document → commit the output, evidence and checked status. Keep checked boxes; do not replace them with narrative claims. An existing SVG or a successful commit does not independently establish owner approval or a live release.

**Primary links:** [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md) · [Detailed context](../Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md) · [Historical composition design decisions](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence) · [Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md) · [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)


### Reference: direct task routes

| Task | Source and instructions | Completion evidence |
|---|---|---|
| All Answers | [Composition procedures](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#composition-reference-procedures-owned-by-job-2), [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js), [Feedback SVGs](../../../docs/Feedback/), [Drawings](../../../docs/Drawings/), [question map](../../../docs/Question%20Card%20Map%20v1.json) | Accurate question/variation associations, supported conceptual relationships, readable rendered result |
| Combined People | [Owner-led design sequence](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence), [People catalogue](../../../docs/People%20Catalogue%20v1.js), [People drawings](../../../docs/Drawings/), [Q1 example](../../../docs/Drawings/professional-boundaries-people.svg) | Correct identities, chronology, supported relationships, owner-reviewed layout |
| Composition standards | [Design criteria and reference examples](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#composition-reference-procedures-owned-by-job-2), [Kinds of Information](../../../docs/Drawings/all-answers-q4-kinds-of-information.svg), [Parenting Styles](../../../docs/Drawings/all-answers-q5-parenting-styles.svg), [colour contract](../../../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) | Tested design alternatives and intentional variants, readable at target sizes |
| Pedagogy evaluation | [Pedagogy specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md), [implementation](../../../Reasoning/Tools/pedagogy.py), [evaluation procedure](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#composition-reference-procedures-owned-by-job-2) | Objective-to-visual alignment, comparison of alternatives, independent rendering and factual review |
| GitHub alignment | [Library App](../../../docs/Library%20App%20v1.js), [catalogues](../../../docs/Catalogues/), [Study Guide project](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide), [Job 3](CLAUDE%20Job%203.md) | Revision-pinned source IDs, slot dependencies, variation mappings and integration handoff |

The [Job 2 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md) explains source-slot technology and integration boundaries. Detailed composition decisions remain in [Job 1 extended context](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md), where they were originally recorded; [Job 2](CLAUDE%20Job%202.md) is their active owner.

## Ownership and Authority


### Drawing Library connection: composition ownership

As part of the existing Combined People and All Answers identity, source-link, registration and verification tasks, verify each in-scope composition's stable catalogue identity, original question and variation where applicable, canonical SVG path, source-card slots and relevant catalogue/mapping references. Correct errors in Job 2's owned files and record source revision and evidence in the existing Job 2 register. Provide verified identities and dependencies to the Job 5 connection; do not create a competing composition registry. When the owner requests a composition change, Job 2 owns its design and source repair, relevant checks and rendered verification; Job 5 owns the connection used to request or retrieve it. Preserve accepted versions and owner choices. The shared release process owns publication and live verification. Existing Job 2 checkboxes and completion requirements remain in force.


### Drawing Library repository layout and source ownership

For Drawing Library work in [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](../../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain [docs/Drawings/](../../../docs/Drawings/), [docs/Feedback/](../../../docs/Feedback/), and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized [docs/Artwork/](../../../docs/Artwork/), [docs/App/](../../../docs/App/), [docs/Catalogues/](../../../docs/Catalogues/), [docs/Mappings/](../../../docs/Mappings/), [docs/Scripts/](../../../docs/Scripts/), [docs/Templates/](../../../docs/Templates/), and [docs/Workshops/](../../../docs/Workshops/) are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using [Sync Library](../../../docs/Sync%20Library%20v1.py): `python3 "docs/Sync Library v1.py" --write` and [Sync Artwork](../../../docs/Sync%20Artwork%20v1.py): `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and [Check Library](../../../docs/Check%20Library%20v1.py): `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

## Operating Instructions


### Assignment and checklist

**First-six original question IDs, in study order:** **1046, 169, 361, 679, 1051, 1095**. Begin with Combined People, then All Answers. Preserve existing candidates and source cards. Inspect the actual Purple Book [original question data](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json); distinguish original answers and variations by stable identity, never by A/B/C/D. Record candidate, reviewed, owner-approved and released states separately. Do not publish an unapproved candidate as if it were accepted. **Not every question necessarily has meaningful People content:** confirm the educational relevance before building a Combined People composition. A documented no-People-content exception needs an owner disposition; do not invent people to fill six slots.

#### Phase 1. Produce and verify both composition families

#### 2A. Combined People: 5 jobs

- [ ] **2A.1 Inventory and identity**
  - **Do:** For each first-six question, inspect original question context, [People catalogue](../../../docs/People%20Catalogue%20v1.js), existing [Drawings](../../../docs/Drawings/), combined candidates, version slots and owner decisions. Distinguish candidate, accepted and absent compositions; trace canonical SVG and question identity.
  - **Deliver:** Six-question People candidate/coverage register in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md), with links and SHAs, including an explicit meaningful-People-content decision per question.
  - **Complete when:** All six are accounted for, including missing or disputed candidates; no guessed approval.
- [ ] **2A.2 Relationship and chronology accuracy**
  - **Do:** Check names, dates, theory contributions, chronology, intellectual influence, disagreements and direct versus inferred relationships against source evidence. Preserve the Freud–Lazarus disagreement and meaningful labels for Question 1; do not reduce the diagram to a gallery.
  - **Deliver:** Corrected relationship annotations and source-backed People composition plan for all six, with any disputed assertions logged.
  - **Complete when:** Every displayed historical/conceptual link has an evidence-backed meaning or has been removed.
- [ ] **2A.3 Compose and repair**
  - **Do:** Reuse approved whole [People cards](../../../docs/People%20Catalogue%20v1.js) in coherent layouts; compare existing versions, keep strong features, and repair weak ones. Maintain source-slot fidelity and preserve editable [canonical SVGs](../../../docs/Drawings/).
  - **Deliver:** One working candidate per first-six original question (or a documented evidence-based no-People-content exception), with source IDs and render previews.
  - **Complete when:** Each applicable composition opens in the Library and teaches an explicit supported relationship without altering the source cards.
- [ ] **2A.4 Owner review and refinements**
  - **Do:** Record actual owner preferences, rejected versions and accepted choices. For Question 1, preserve the requested Freud–Lazarus distinction; do not assume any earlier version was approved. Implement concrete requested changes and re-render.
  - **Deliver:** Per-question owner-review disposition and changed SVGs where necessary.
  - **Complete when:** Each applicable first-six composition has explicit approval or a documented owner decision resolving its scope; unresolved choices remain unchecked.
- [ ] **2A.5 People family verification**
  - **Do:** Inspect labels, source fidelity, mobile/desktop readability, clipping, layout and catalogue discoverability. Check source-slot references using [Check Library](../../../docs/Check%20Library%20v1.py) plus actual browser rendering.
  - **Deliver:** Revision-bound People render and integrity evidence for all six.
  - **Complete when:** Every applicable People composition passes relevant checks and the family is recorded as verified, not merely authored.

#### 2B. All Answers: 5 jobs

- [ ] **2B.1 Question and answer identity audit**
  - **Do:** Read each first-six original question, options, correct answer, explanations and available variations. Compare existing [Feedback](../../../docs/Feedback%20Catalogue%20v1.js), [Theory & Concepts](../../../docs/Library%20Catalogue%20v1.js), [question map](../../../docs/Question%20Card%20Map%20v1.json) and candidate All Answers SVGs.
  - **Deliver:** Six-question answer/concept/source coverage and candidate register in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md).
  - **Complete when:** Every original answer identity and relevant concept is accounted for without assuming displayed letters are stable IDs.
- [ ] **2B.2 Educational design**
  - **Do:** For each question, define the intended learning distinction, meaningful comparison and selected source cards. Use multiple layouts where helpful; avoid mechanically displaying all options as separate boxes.
  - **Deliver:** Six evidence-backed composition briefs identifying selected and deliberately omitted components, the learner's likely misconception, and the exact visual relationship that resolves it.
  - **Complete when:** Every proposed relationship advances the actual question learning goal and can be traced to the original content.
- [ ] **2B.3 Compose and repair**
  - **Do:** Reuse canonical [Feedback SVGs](../../../docs/Feedback/) and [Theory & Concepts drawings](../../../docs/Drawings/), repair existing candidates and preserve source-slot links. Keep educational layouts visually distinct where the content warrants it.
  - **Deliver:** Six working All Answers compositions in canonical [Drawings](../../../docs/Drawings/) with Library-visible catalogue records.
  - **Complete when:** Each renders correctly, explains its question and retains reusable source-card identity.
- [ ] **2B.4 Owner review and refinements**
  - **Do:** Present actual rendered alternatives, record owner choices and implement specific changes; preserve preferred useful features from earlier versions. Do not infer approval from a published candidate.
  - **Deliver:** Per-question review disposition and revision-pinned repaired compositions.
  - **Complete when:** Each first-six All Answers composition has explicit owner approval and all requested in-scope repairs are verified.
- [ ] **2B.5 All Answers family verification**
  - **Do:** Independently check facts, titles, labels, answer identity, source references, visual hierarchy, desktop/mobile legibility and browser loading; verify no stale catalogue or old candidate takes precedence.
  - **Deliver:** Six-question render/integrity matrix with exact source SHAs.
  - **Complete when:** All six applicable compositions pass relevant checks and exceptions are resolved or explicitly owner-dispositioned.

#### Phase 2. Validate standards and improve the system

#### 2C. Composition standards: 4 jobs

- [ ] **2C.1 Compare representative designs**
  - **Do:** Compare approved and rejected first-six examples from both families, including timeline versus network, compact versus wide, and different source densities.
  - **Deliver:** Revision-pinned rendered comparisons and observed strengths/weaknesses.
  - **Complete when:** Standards derive from actual comparisons rather than arbitrary legacy examples.
- [ ] **2C.2 Define Combined People grammar**
  - **Do:** Document chronology, supported relationships, labels, connectors, source-card fidelity, card scale, spacing and justified timeline/network variants.
  - **Deliver:** Combined People section in [Job 2 Extended Context](../Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md).
  - **Complete when:** Another worker can reproduce the approved approach without erasing question-specific differences.
- [ ] **2C.3 Define All Answers grammar**
  - **Do:** Document source selection, answer/concept relationships, emphasis, comparative labels, flexible layouts, meaningful omissions and responsive readability.
  - **Deliver:** All Answers section in [Job 2 Extended Context](../Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md).
  - **Complete when:** Standards explain when to use each composition pattern and its educational purpose.
- [ ] **2C.4 Qualify the expansion contract**
  - **Do:** Identify the bounded first-six acceptance result and define how a separately assigned priority-120 or wider-bank batch is inventoried, reviewed and counted.
  - **Deliver:** Expansion protocol and batch template linked from [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md).
  - **Complete when:** New batches have explicit scope, owner-review requirements, revision evidence and independent completion counts without falsely expanding the current milestone.

#### 2D. Pedagogy and visual QA: 4 jobs

- [ ] **2D.1 Factual and educational QA**
  - **Do:** Verify that all first-six compositions teach correct distinctions, causal claims, chronology and historical relationships, with the right question/answer context.
  - **Deliver:** Per-composition findings and repairs in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md).
  - **Complete when:** All actionable factual defects are corrected and independently rechecked.
- [ ] **2D.2 Native Pedagogy evaluation**
  - **Do:** Begin with the native `review_task` entry point when executable; supply actual revision-bound text, source/visual evidence and dimension dispositions. If native execution is unavailable, explicitly record that limitation, keep the native-review task open and perform a separately labelled editorial/factual review without claiming a native pass. Apply relevant [Pedagogy Specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [implementation](../../../Reasoning/Tools/pedagogy.py) checks with revision-bound inputs; assess instructional alignment and cognitive load. Distinguish tool limits from verified educational outcomes.
  - **Deliver:** Recorded outputs, dispositions and implemented changes.
  - **Complete when:** Every applicable composition has a recorded native run with input basis, outputs, missing-evidence dispositions and repairs/rechecks; a manual review alone cannot close this native-run task.
- [ ] **2D.3 Browser and responsive QA**
  - **Do:** Test actual Library rendering on representative wide/narrow viewports, including clipping, slot placement, labels, legibility and refresh. Report Companion width defects to Job 3, not as completed Job 2 work.
  - **Deliver:** Before/after visual evidence and regression results.
  - **Complete when:** First-six compositions pass applicable Library checks and known layout limitations are explicitly recorded.
- [ ] **2D.4 Cross-family repair and recheck**
  - **Do:** Compare shared colour meaning, source fidelity, labels, hierarchy and connector grammar across Combined People and All Answers; apply beneficial repairs without flattening intentional differences.
  - **Deliver:** Revision-pinned improvement and recheck report.
  - **Complete when:** System-wide defects are resolved and both families pass the revised shared criteria.

#### Phase 3. GitHub alignment and handoff

#### 2E. GitHub alignment and handoff: 2 jobs

- [ ] **2E.1 Canonical source and dependency alignment**
  - **Do:** Reconcile [Drawings](../../../docs/Drawings/), root-level [catalogues](../../../docs/Library%20Catalogue%20v1.js), [question map](../../../docs/Question%20Card%20Map%20v1.json), source-slot IDs and published mirrors. Run [Prepare Library](../../../docs/Prepare%20Library%20v1.py) `--write` and `--check`, plus independent browser verification; preserve compatibility URLs and saved edits.
  - **Deliver:** Corrected canonical compositions, catalogues, mirrored files, dependency evidence and verified commit SHA.
  - **Complete when:** All applicable first-six references resolve consistently, no stale duplicate wins and validation evidence is recorded.
- [ ] **2E.2 Integration and release handoff**
  - **Do:** Supply [Job 3](CLAUDE%20Job%203.md) with approved composition IDs, original/variation identity, answer IDs, source-slot dependencies, intended destinations, unresolved technical constraints and source revisions. Supply [shared release](../CLAUDE%20Release.md) with qualified subset, tests, rollback and publication requirements.
  - **Deliver:** Revision-pinned handoff entries in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md).
  - **Complete when:** Job 3 and release can act without rediscovering source identity; unfinished native integration or deployment is not falsely counted as Job 2 work.


### Reference: pedagogy-led design sequence

1. **Choose a question:** Confirm the original [Purple Book source](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json), answer identities and relevant variations.
2. **State the learning goal:** Identify the distinction, comparison, chronology or relationship the learner needs to understand.
3. **Select canonical components:** Reuse approved [Feedback](../../../docs/Feedback/), [People](../../../docs/People%20Catalogue%20v1.js) and [Theory & Concepts](../../../docs/Drawings/) visuals; verify source IDs and meaning.
4. **Compare layouts:** Develop appropriate alternatives, explain how each teaches, and inspect actual rendering, labels, visual hierarchy and responsive behaviour.
5. **Review and refine:** Record the owner's preferences and decisions; preserve useful differences between questions and revisit the [Pedagogy specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md).
6. **Verify and hand off:** Record approved composition, source revision, dependencies, test evidence and outstanding defects. Route [card repairs to Job 1](CLAUDE%20Job%201.md), [technical integration to Job 3](CLAUDE%20Job%203.md), and [publication to shared release](../CLAUDE%20Release.md).

### Reference: execution and six-job orchestration

**Blockers remain unfinished work.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Count only verified completed work. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; mark completed Job 2 boxes checked in the authoritative tracker without erasing their evidence or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 3 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. Use authorized free compute for this public repository; paid or limited allowances require explicit task-specific permission.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

[Detailed composition procedures and owner decisions](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence) · [Individual cards](CLAUDE%20Job%201.md) · [Study Guide integration](CLAUDE%20Job%203.md) · [Release process](../CLAUDE%20Release.md)


### Latest owner direction

For Combined People, group options by question and refine the first six with the owner before extending to 120 and the full bank. For Question 1 preserve the meaningful distinction between Freud and Lazarus, including Lazarus's disagreement. Explore a central timeline with people connected to it, drawing on the legibility and larger cards of the timeline-to-scale option. The owner's current choice and source revisions require verification; do not assume a candidate is approved. Apply the same owner-led first-six, guidance, then expansion process to All Answers.

## Verification and Completion


### Completion and handoff

1. **Close a task only on evidence.** Verify its exact deliverable and acceptance condition, record canonical path, source revision, relevant question/variation identity, test results and owner-review state in [Job 2 Evidence](../../../docs/Job%202%20Evidence%20v1.md), then tick its box. Verified no-change work needs an inspected SHA and test result.
2. **Close a stage** when all its boxes are checked and its evidence row says DONE. A pending owner choice remains REVIEW REQUIRED and does not become approval by inference; complete all independent tasks while waiting.
3. **Close Job 2** when **all 20 boxes are checked**, all five stages are DONE, the first-six milestone is accounted for in both families, all required owner decisions are documented and the Job 3/release handoffs are revision-pinned. Record **Job 2 status: DONE** in the evidence register.
4. **If incomplete**, retain unchecked IDs and blockers, record the verified completed count out of 20 and proceed to other independent work. The priority 120 and full 1,100 are **subsequent explicitly bounded expansion batches**, not silently required for closing the first-six design milestone; track their scope separately when assigned.
5. **Boundaries:** [Job 1](CLAUDE%20Job%201.md) owns original People, Feedback and Theory & Concepts cards. Job 2 owns their educational arrangement and composition approval. [Job 3](CLAUDE%20Job%203.md) owns native Study Guide selection, responsive width and integration. [Shared release](../CLAUDE%20Release.md) owns publication. Source commits, published Library assets and deployed Study Guide revisions are distinct states.

## Exceptions and Boundaries


### Legacy task labels and detailed reference

Older notes refer to `2A.1 All Answers`, `2A.2 Combined People`, `2A.3 Standards`, `2A.4 Evaluation` and `2A.5 Alignment`. These labels are **historical only**. The authoritative 20-task tracker above uses **2A Combined People**, **2B All Answers**, **2C Standards**, **2D Pedagogy/QA**, and **2E Alignment/handoff**. Preserve historical design procedures in the [extended context](../Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md); do not maintain a competing active table here.


### Shared standards and operating rules

- **Labels:** Independently audit all applicable titles, subtitles, person and concept names, dates, question IDs, answer identities, filenames, catalogue entries, diagram annotations, relationship labels, category tags and displayed wording. Verify semantics and placement, not only spelling.
- **Templates:** Individual People, Feedback and Theory & Concepts cards each follow their own approved standardized template and permitted variants. Compositions need **design standards**, not an arbitrary rigid one-size-fits-all arrangement. Preserve meaningful differences.
- **Educational design:** State what the learner needs to understand before selecting visuals. All Answers need not show every Feedback card or one box per option. Combined People is not a gallery or an arbitrary timeline. Show supported connections, comparisons and distinctions, not invented historical influence.
- **Canonical reuse:** Do not alter individual source cards merely to make a composition fit. Preserve their internal content, geometry, colours and proportions; change surrounding arrangement, whole-card scale, connectors, composition labels and context. Route actual card defects to [Job 1](CLAUDE%20Job%201.md).
- **Pedagogy:** Follow [Pedagogy Specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [Pedagogy implementation](../../../Reasoning/Tools/pedagogy.py). Automated checks do not establish factual truth, good browser rendering, owner approval or measured learning.
- **Evidence:** Record scope, canonical IDs/paths, source and destination revisions, learning objective, relevant question/variation, chosen sources, template/standard, labels, rendered evidence, pedagogy result, defects, repair and owner-review status. Distinguish not reviewed, blocked, needs repair, verified and approved.
- **Completion:** Close each bounded, revision-pinned audit/design scope when its checks, repairs and evidence are complete. Future additions or regressions are new work, not an infinite completion condition. Do not block family audits while waiting for system-wide evaluation.
- **Legacy:** Earlier queues, example compositions, named flagship questions, historical completion counts and former composition execution orders are provenance, not current mandates. Preserve useful examples and specifications in the extended context without letting them govern scope.


The educational layout is Job 2; technical mapping and width are Job 3. Keep accepted individual source artwork intact.
