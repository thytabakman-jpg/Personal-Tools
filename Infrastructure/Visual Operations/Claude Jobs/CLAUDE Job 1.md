# Job 1: Individual study cards

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Starting Point


### Start here

**Goal:** Finish the three existing educational card families, then evaluate shared teaching design and verify Study Guide integration. **Work in order.**

| Stage | Work | Checkboxes | Output |
|---|---|---:|---|
| [Phase 1A](#1a-theory--concepts-7-jobs) | Theory & Concepts | 7 | 1,100-question concept coverage and verified SVGs |
| [Phase 1B](#1b-people-5-jobs) | People | 5 | Verified individual People SVGs |
| [Phase 1C](#1c-feedback-5-jobs) | Feedback | 5 | Verified individual Feedback SVGs |
| [Phase 2](#phase-2-system-wide-improvement-gate) | Cross-family Pedagogy | 1 gate | Implemented system improvements |
| [Phase 3](#phase-3-integration-and-verification-gate) | GitHub/Study Guide alignment | 1 gate | Reconciled references and handoff |

**Workflow:** Open the next unchecked item below → follow **Do** → create the named **Deliver** output in its linked destination → confirm **Complete when** → record evidence in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) → change `[ ]` to `[x]` → commit the evidence and checkbox update with the verified output. A report alone does not replace actual SVG/catalogue/mapping changes. If blocked, leave unchecked, record the blocker and continue independent work.

**Primary links:** [Make Cards procedure](../../../.claude/skills/make-cards/SKILL.md) · [Evidence/output register](../../../docs/Job%201%20Evidence%20v1.md) · [Card Standards](../../../docs/Card%20Standards%20v1.md) · [Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md) · [Detailed context](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md) · [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)

## Ownership and Authority


### Drawing Library connection: individual card ownership

As part of the existing individual-card coverage, registration and rendering tasks, verify that each in-scope People, Feedback and Theory & Concepts card has an accurate stable catalogue identity, question/answer association where applicable, canonical SVG path and relevant catalogue/mapping references. Correct errors in Job 1's owned files and record the source revision and evidence in the existing Job 1 register. Provide these verified identities and references to the Job 5 connection; do not create a competing card registry. When the owner requests a change to an individual card, Job 1 owns the content and artwork repair, relevant source checks and rendered verification; Job 5 owns the connection used to request or retrieve it. The shared release process owns publication and live verification. Existing Job 1 checkboxes and completion requirements remain in force.


### Reference: Drawing Library repository layout and source ownership

For Drawing Library work in [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](../../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain [docs/Drawings/](../../../docs/Drawings/), [docs/Feedback/](../../../docs/Feedback/), and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized [docs/Artwork/](../../../docs/Artwork/), [docs/App/](../../../docs/App/), [docs/Catalogues/](../../../docs/Catalogues/), [docs/Mappings/](../../../docs/Mappings/), [docs/Scripts/](../../../docs/Scripts/), [docs/Templates/](../../../docs/Templates/), and [docs/Workshops/](../../../docs/Workshops/) are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using [Sync Library](../../../docs/Sync%20Library%20v1.py): `python3 "docs/Sync Library v1.py" --write` and [Sync Artwork](../../../docs/Sync%20Artwork%20v1.py): `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and [Check Library](../../../docs/Check%20Library%20v1.py): `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

## Operating Instructions


### Assignment and checklist

**Production order:** Theory & Concepts → People → Feedback. Use existing catalogues and SVGs; check the 1,100-question source for omissions. Run individual Pedagogy reviews within each family. Cross-family Pedagogy and integration remain later gates.

#### Phase 1. Produce and verify the three card families

**Scope:** 17 production tasks (7 Theory & Concepts, 5 People, 5 Feedback), followed by 2 system gates. These checkboxes track workflow, not individual cards. Existing catalogues and mappings remain the card-level inventory.

#### 1A. Theory & Concepts: 7 jobs

- [ ] **1A.1 Corpus coverage:**
  - **Do:** Review all **1,100 [Purple Book questions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json)**, including stems, choices and explanations; identify every distinct theory, concept, comparison and relevant application using the [educational specification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md).
  - **Deliver:** Complete the `1A.1 Question-to-concept coverage` table in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md), with one row per question ID and links to extracted concepts.
  - **Complete when:** 1,100/1,100 question IDs checked, coverage evidence linked.
- [ ] **1A.2 Match existing assets:**
  - **Do:** Resolve required concepts against existing [Drawings](../../../docs/Drawings/), [Library catalogue](../../../docs/Library%20Catalogue%20v1.js) and [question map](../../../docs/Question%20Card%20Map%20v1.json); identify real gaps, duplicates and inaccurate mappings without rebuilding the inventory.
  - **Deliver:** Complete the `1A.2 Concept-to-asset resolution` table in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md), listing each distinct concept, canonical SVG/catalogue ID, gap or justified exception.
  - **Complete when:** every identified concept mapped to an existing card, a missing-card task or an explained exception.
- [ ] **1A.3 Research and fact-check:**
  - **Do:** Verify theory attribution, definitions, mechanisms, contrasts, examples and diagrams against appropriate sources; correct inaccuracies.
  - **Deliver:** Update factually incorrect canonical SVGs in [Drawings](../../../docs/Drawings/) and fill the `1A.3 Research and factual corrections` evidence table with source links, findings and commit SHAs.
  - **Complete when:** every in-scope concept has a recorded factual review and any discovered errors are repaired.
- [ ] **1A.4 Finish artwork:**
  - **Do:** Create missing required cards and repair incomplete, inaccurate, unreadable or duplicate concept SVGs under [Drawings](../../../docs/Drawings/) using [Card Standards](../../../docs/Card%20Standards%20v1.md).
  - **Deliver:** Commit every required missing or repaired concept SVG to [Drawings](../../../docs/Drawings/), update the [Library catalogue](../../../docs/Library%20Catalogue%20v1.js), and list added/changed SVG paths and commit SHAs under `1A.4 Artwork output` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md).
  - **Complete when:** each required concept has usable editable artwork or an explicit unresolved exception.
- [ ] **1A.5 Individual Pedagogy:**
  - **Do:** Run applicable native [Pedagogy](../../../Reasoning/Tools/pedagogy.py) reviews on every relevant concept card; implement actionable recommendations and recheck.
  - **Deliver:** Fill the `1A.5 Concept Pedagogy` table in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with each card's tool output, accepted/rejected recommendations, actual SVG repair SHA and recheck result.
  - **Complete when:** revision-linked per-card findings, repairs and rechecks.
- [ ] **1A.6 Registration and rendering:**
  - **Do:** Update canonical catalogue/question mappings, run [Check Library](../../../docs/Check%20Library%20v1.py) and inspect actual rendered cards.
  - **Deliver:** Commit corrected [Library catalogue](../../../docs/Library%20Catalogue%20v1.js) and [question map](../../../docs/Question%20Card%20Map%20v1.json) entries; record [Check Library](../../../docs/Check%20Library%20v1.py) output and rendered examples in `1A.6 Registration and rendering`.
  - **Complete when:** verified identity, discoverability, legibility and no known broken references.
- [ ] **1A.7 Close Theory & Concepts:**
  - **Do:** Record reviewed/required/verified counts, remaining exceptions and source evidence.
  - **Deliver:** Fill `1A.7 Theory & Concepts closure` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with totals, remaining exceptions, verified SHAs and a link to each completed 1A task; tick the 1A boxes in this file.
  - **Complete when:** all prior 1A boxes complete and no unreported gaps; mark **1A DONE**.

#### 1B. People: 5 jobs

- [ ] **1B.1 Coverage:**
  - **Do:** Walk the existing [People catalogue](../../../docs/People%20Catalogue%20v1.js) and [People artwork](../../../docs/Drawings/) and compare relevant names against the original question corpus.
  - **Deliver:** Fill `1B.1 People coverage` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with each existing catalogue ID, original-question associations, missing people and disposition.
  - **Complete when:** all catalogue records and required people accounted for, with missing entries identified.
- [ ] **1B.2 Accuracy and artwork:**
  - **Do:** Repair missing, duplicated, inaccurate, incomplete or unreadable profiles, including names, dates, contributions, portraits, labels and approved template.
  - **Deliver:** Commit repaired/new People SVGs to [Drawings](../../../docs/Drawings/), correct the [People catalogue](../../../docs/People%20Catalogue%20v1.js), and list every changed file and source SHA in `1B.2 People repairs`.
  - **Complete when:** all required People cards fact-checked and corrected.
- [ ] **1B.3 Individual Pedagogy:**
  - **Do:** Run native [Pedagogy](../../../Reasoning/Tools/pedagogy.py) on every relevant People card; implement actionable recommendations and recheck.
  - **Deliver:** Fill `1B.3 People Pedagogy` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with per-card tool results, implemented changes, SVG SHAs and recheck results.
  - **Complete when:** revision-linked per-card findings and repairs.
- [ ] **1B.4 Registration and rendering:**
  - **Do:** Verify catalogue IDs, aliases, mappings, SVG rendering and display in [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/).
  - **Deliver:** Commit corrected People catalogue/mapping references and record tested SVG IDs, render examples and [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) display results in `1B.4 People registration and rendering`.
  - **Complete when:** no known missing/broken relevant card references.
- [ ] **1B.5 Close People:**
  - **Do:** Record coverage, verification and unresolved exceptions.
  - **Deliver:** Complete `1B.5 People closure` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md), including total, repaired, verified and blocked counts with evidence links; tick the 1B boxes.
  - **Complete when:** prior 1B boxes complete; mark **1B DONE**.

#### 1C. Feedback: 5 jobs

- [ ] **1C.1 Coverage and identity:**
  - **Do:** Walk the existing [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js) and [Feedback SVGs](../../../docs/Feedback/), check original question/answer/variation identities and distinguish placeholders from finished cards.
  - **Deliver:** Complete `1C.1 Feedback coverage` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md), recording existing feedback IDs, original question/answer/variation IDs and placeholder/missing-art disposition.
  - **Complete when:** all applicable records checked and required gaps identified.
- [ ] **1C.2 Explanation and artwork:**
  - **Do:** Finish missing educational illustrations and repair incorrect explanations, labels, paired cards and always-wrong variants.
  - **Deliver:** Commit corrected/new SVGs to [Feedback](../../../docs/Feedback/) and corrected entries to [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js); list exact paths, answer IDs and commit SHAs in `1C.2 Feedback repairs`.
  - **Complete when:** every required Feedback card contains meaningful, accurate teaching artwork or a documented exception.
- [ ] **1C.3 Individual Pedagogy:**
  - **Do:** Run native [Pedagogy](../../../Reasoning/Tools/pedagogy.py) on every relevant Feedback card; implement actionable recommendations and recheck.
  - **Deliver:** Complete `1C.3 Feedback Pedagogy` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with per-card tool findings, accepted changes, repair SHAs and recheck results.
  - **Complete when:** revision-linked per-card findings and repairs.
- [ ] **1C.4 Registration and rendering:**
  - **Do:** Verify answer/question mappings, catalogue IDs, templates and actual rendered readability.
  - **Deliver:** Commit corrected Feedback catalogue/question mappings; record tested answer identities, template checks and browser-render evidence in `1C.4 Feedback registration and rendering`.
  - **Complete when:** verified correct answer associations and no known broken relevant links.
- [ ] **1C.5 Close Feedback:**
  - **Do:** Record coverage, verification and unresolved exceptions.
  - **Deliver:** Complete `1C.5 Feedback closure` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with totals, unresolved exceptions and source evidence; tick the 1C boxes.
  - **Complete when:** prior 1C boxes complete; mark **1C DONE**.

#### Phase 2. System-wide improvement gate

- [ ] **1D Cross-family Pedagogy (method, not card family):**
  - **Do:** Once 1A–1C are verified, evaluate the three families **together** using the [Pedagogy specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and [implementation](../../../Reasoning/Tools/pedagogy.py). Compare semantic colours, hierarchy, terminology, accessibility, consistent teaching patterns and appropriate exceptions. **Implement** useful recommendations in affected cards and shared standards; repeat family-specific checks where changes occurred. Deliver a revision-linked cross-family decisions and repairs record.
  - **Deliver:** Complete `1D Cross-family decisions and implementation` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md), update [Card Standards](../../../docs/Card%20Standards%20v1.md) where warranted, commit actual cross-family SVG fixes and record before/after Pedagogy evidence.
  - **Complete when:** **Check only after all cross-family recommendations selected for implementation are applied and rechecked.**

#### Phase 3. Integration and verification gate

- [ ] **1E GitHub and Study Guide alignment (verification, not card family):**
  - **Do:** After 1D, reconcile the final [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) cards, catalogues and [question mappings](../../../docs/Question%20Card%20Map%20v1.json) with [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide). Fix discrepancies within Job 1's ownership; hand native destination changes to [Job 3](CLAUDE%20Job%203.md). Deliver verified IDs, source/target revisions, resolved discrepancies and exact remaining integration tasks.
  - **Deliver:** Complete `1E GitHub and Study Guide reconciliation` in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md) with exact source/target SHAs, verified mappings, repaired file paths and [Job 3](CLAUDE%20Job%203.md) handoff references.
  - **Complete when:** **Check only after source and destination references have been reconciled and the remaining Job 3 handoff is recorded.**

**Evidence location:** Update [Job 1 Evidence v1](../../../docs/Job%201%20Evidence%20v1.md) sections for each checklist item. A checkbox cannot be marked complete merely because a report exists: the specified source files, mapping changes, checks and evidence must also exist. If no changes are necessary, document a verified no-change result with a source revision.

**DONE rule:** Mark **DONE** for a family only after all of its boxes are checked and its entire applicable scope has accurate, registered and rendered cards, individual Pedagogy findings implemented/rechecked, and source-linked evidence. Mark **DONE** for 1D only after cross-family improvements are implemented and rechecked. Mark **DONE** for 1E only after alignment evidence and handoffs are recorded. Otherwise use NOT STARTED, IN PROGRESS, BLOCKED or REVIEW REQUIRED. Track totals, reviewed, repaired and verified counts per family, without treating an inventory report as production.

**Technical destinations and source contracts:** Follow [master card standards](../../../docs/Card%20Standards%20v1.md), [card-making skill](../../../.claude/skills/make-cards/SKILL.md) and [Drawing Library instructions](../../../docs/AGENTS.md). Commit editable cards to [Drawings](../../../docs/Drawings/) and [Feedback](../../../docs/Feedback/), update the canonical root-level [Library](../../../docs/Library%20Catalogue%20v1.js), [People](../../../docs/People%20Catalogue%20v1.js) and [Feedback](../../../docs/Feedback%20Catalogue%20v1.js) catalogues as applicable and [question map](../../../docs/Question%20Card%20Map%20v1.json), synchronise [published mirrors](../../../docs/Artwork/) using [Sync Library](../../../docs/Sync%20Library%20v1.py) and [Sync Artwork](../../../docs/Sync%20Artwork%20v1.py), verify with [Check Library](../../../docs/Check%20Library%20v1.py) and browser rendering, and use [shared release](../CLAUDE%20Release.md) for publication.

## Verification and Completion


### Completion and handoff

**This section controls how Claude marks Job 1 finished.** Do not equate a commit, a generated report or a handoff with completed work.

1. **Close each task:** Produce the linked **Deliver** output, verify **Complete when**, and record the relevant paths, source revisions, tests and any exceptions in [Job 1 Evidence](../../../docs/Job%201%20Evidence%20v1.md). Change that task's `- [ ]` to `- [x]` **in this document** only after verification. If no edits were necessary, record the inspected revision and verified no-change result.
2. **Close each family:** After every 1A item is checked, record **1A DONE** in the [completion register](../../../docs/Job%201%20Evidence%20v1.md#completion-register); repeat for 1B and 1C. An unfinished task or unresolved required exception means the family remains **IN PROGRESS** or **BLOCKED**, not DONE.
3. **Close the gates:** Check **1D** only after cross-family repairs and rechecks are recorded. Check **1E** only after reconciliation and any explicit Job 3 handoff are documented. Handed-off tasks remain owned by Job 3; do not count unfinished Job 1 work as completed merely because it was handed off.
4. **Declare Job 1 DONE:** Confirm **all 19 boxes checked** (17 production plus 1D and 1E), all five stage statuses DONE, and the completion register contains the source revision, evidence links and verification results. Set **Job 1 status: DONE** in that register and commit both files together or in sequential traceable commits.
5. **If incomplete:** Set **Job 1 status: IN PROGRESS** or **BLOCKED**, list each unchecked ID and its exact blocker, keep the boxes unchecked and report a verified completion count (checked/19), not an unsupported percentage. Continue independent work according to the six-job execution rules.

**Completion authority:** This document owns the checkboxes; the [evidence register](../../../docs/Job%201%20Evidence%20v1.md#completion-register) owns the recorded stage and overall status. Neither replaces the other. Publication is handled separately through the [shared release process](../CLAUDE%20Release.md); never label a release live without verifying it, and never use paid or limited Actions allowances without explicit task-specific permission.


### Reference: execution, documentation and handoff

**Blockers remain unfinished work.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Count only verified completed work. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; **retain completed checkboxes as durable evidence** and remove only duplicate obsolete queue entries without erasing procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job 2 even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. Use authorized free compute; paid or limited allowances require explicit task-specific permission.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

[Detailed card procedures and sources](../Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md) · [Composition job](CLAUDE%20Job%202.md) · [Shared release process](../CLAUDE%20Release.md)

## Exceptions and Boundaries


### Reference: shared standards and operating rules

The [master card standards](../../../docs/Card%20Standards%20v1.md) define each card family and its Pedagogy and DONE requirements. The [assignment](#assignment-and-checklist) governs sequence and measurable outputs.

- **Labels:** Independently audit all applicable titles, subtitles, person and concept names, dates, question IDs, answer identities, filenames, catalogue entries, diagram annotations, relationship labels, category tags and displayed wording. Verify semantics and placement, not only spelling.
- **Templates:** Individual People, Feedback and Theory & Concepts cards each follow their own approved standardized template and permitted variants. Compositions need **design standards**, not an arbitrary rigid one-size-fits-all arrangement. Preserve meaningful differences.
- **Educational design:** State what the learner needs to understand before selecting visuals. All Answers need not show every Feedback card or one box per option. Combined People is not a gallery or an arbitrary timeline. Show supported connections, comparisons and distinctions, not invented historical influence.
- **Canonical reuse:** Do not alter individual source cards merely to make a composition fit. Preserve their internal content, geometry, colours and proportions; change surrounding arrangement, whole-card scale, connectors, composition labels and context. Route actual card defects to the relevant Phase 1 family (1A, 1B or 1C).
- **Pedagogy:** Apply the [native Pedagogy implementation](../../../Reasoning/Tools/pedagogy.py) using the [specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) to each family, then across all three in Phase 2 (1D). Automated checks do not establish factual truth, good browser rendering, owner approval or measured learning.
- **Evidence:** Record scope, canonical IDs/paths, source and destination revisions, learning objective, relevant question/variation, chosen sources, template/standard, labels, rendered evidence, pedagogy result, defects, repair and owner-review status. Distinguish not reviewed, blocked, needs repair, verified and approved.
- **Completion:** Tick an item only when its named output and verification exist; track partial scopes separately. Future additions or regressions are new work, not an infinite completion condition. Do not block family audits while waiting for system-wide evaluation.
- **Legacy:** Earlier queues, example compositions, named flagship questions, historical completion counts and former composition execution orders are provenance, not current mandates. Preserve useful examples and specifications in the extended context without letting them govern scope.


[Job 1](CLAUDE%20Job%201.md) owns the educational quality of individual cards. [Job 2](CLAUDE%20Job%202.md) owns arrangements; [Job 3](CLAUDE%20Job%203.md) owns Study Guide integration. Each verified scope can be released independently.
