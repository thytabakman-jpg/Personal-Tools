# Claude extended context

Full project background for this repository. [CLAUDE.md](CLAUDE.md) is the short guide that loads in every Claude session; this file is opened only when a task needs more detail.

**Do not read this file from start to end.** List the headings, then read only the section you need:

```bash
grep -n '^#' "CLAUDE Extended Context.md"
```

To find what one linked file is for, search for its name: `grep -n -F 'CONTENT_EDITING' "CLAUDE Extended Context.md"`.

**Origin:** everything below the line is the text of CLAUDE.md at commit `6b9c635` (2026-12-27), moved here unchanged. Where it says "this file", it means that earlier CLAUDE.md. Its rules still apply. Where it says "two jobs", read the Job 1 to Job 5 sections: Jobs 3 to 5 were added later.

**Upkeep:** add new job descriptions, design decisions and history here, under the matching heading. Add a line to CLAUDE.md only if every session needs it.

---

# Claude Code repository guide

**Purpose: persistent orientation only.** This file gives every new Claude conversation the same baseline understanding of the repositories, systems, ongoing workstreams, and where deeper information can be found. **Reading this file is not a task request. Do not follow, open, fetch, search, or read any of its links automatically. Do not open the README, Knowledge Web, AGENTS files, specifications, or other references merely because they are listed here. Do not begin either project job, audit files, run commands or tests, edit anything, commit, deploy, or trigger GitHub Actions on the basis of this file.** Wait for the user's specific request. The user can later direct you to a particular link or task; only then consult the minimum references needed for that request.

The links and descriptions below are **bookmarks with explanations**, not a reading sequence, checklist, kickoff plan, or instruction to expand context. Understand the project from the text already in this file. No additional discovery is required at conversation start.

## Navigation and authority (reference map, not startup instructions)
- [README.md](README.md) describes repository purpose, source status, and operational guidance; **do not open it on startup**.
- [Documentation/Knowledge Web.md](Documentation/Knowledge%20Web.md) maps file ownership and relationships. Its relationship/semantic qualification remains OPEN; it is not a runtime guarantee.
- [Documentation/Tool Documentation Standard.md](Documentation/Tool%20Documentation%20Standard.md), [Documentation/README.md](Documentation/README.md), and [tool specifications](Documentation/Tool%20Specifications/) are optional references for a later tool-specific assignment.
- [docs/AGENTS.md](docs/AGENTS.md) and [docs/README.md](docs/README.md) describe Drawing Library conventions and source ownership. Committed SVGs and catalogues, not browser-local previews, are canonical.
- The combined Study Guide/Triangles application lives in the private [ICC-System project](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide) on `study-guide-source-recovery`, not repository `main`. Its project documentation is available if a later task concerns that application.

## Working method
1. Identify the actual owning repository, branch, file, and applicable contract; use targeted search rather than loading the whole repository.
2. Inspect the relevant source, tests, references, and impact before editing. Do not invent prior decisions, requirements, or test results.
3. Keep changes scoped; preserve visual templates, SVG editability, catalogue references, and established conventions unless the task requires changes.
4. Verify with relevant local checks and inspect resulting diffs. Distinguish verified results from open questions.
5. Do not deploy or publish merely because code was changed. Check the actual source and release path first.
6. Never consume GitHub-hosted Actions runner minutes without explicit task-specific permission. Inspect workflow triggers before committing, pushing, or opening PRs; prefer local checks or an explicitly authorized verified self-hosted route.

## Continuity
This file cannot import prior ChatGPT or Claude conversations. Read tracked decisions and project documentation; ask for a handoff when a decision is missing. Do not copy private ICC-System contents into this public repository.

## SVG systems: direct documentation
- **My Drawing Library v2:** [docs/AGENTS.md](docs/AGENTS.md), [docs/README.md](docs/README.md), [library app](docs/Library%20App%20v1.js), [catalogue](docs/Library%20Catalogue%20v1.js), [Feedback catalogue](docs/Feedback%20Catalogue%20v1.js), [SVG drawings](docs/Drawings/) and [Feedback SVGs](docs/Feedback/). Individual SVG files and catalogue records are committed source; browser-local edits are not publication.
- **Study Guide SVGs:** [Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [answer and question content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) and [static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md). These have distinct storage and editing paths; library assets do not automatically synchronize to the Study Guide.
- **Triangles visuals:** [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md) and [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md).
- **Ma Tovu Teleprompter:** [live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/). Its revisioned SVG document/block editor is a separate live system; no verified GitHub source or renderer contract was located in this repository. Do not treat Drawing Library SVG files as teleprompter source or claim automatic synchronization. For edits, inspect the live teleprompter's document/block IDs and revisioned editing interface first.

## Quick reference: canonical colour, question and SVG sources

Follow the exact source and editing contract before changing anything. Separate systems do not automatically synchronize or publish.

### Triangle colours
- [approved colour contract, including Teleprompter Triangle Visuals](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)
- [runtime palette and named concept colours](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/palettes.js)
- [colour-role test](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tests/test_triangle_colour_roles.mjs)

### Purple Book 1,100 questions
- [canonical imported question dataset](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)
- [data ownership and editing constraints](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/README.md)
- [supported question and answer editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md)
- [separate offline question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md)

### My Drawing Library v2
- [AI instructions](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/AGENTS.md)
- [canonical SVG source and publishing rules](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/README.md)
- [library app implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Library%20App%20v1.js)
- [Feedback record catalogue](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Feedback%20Catalogue%20v1.js)
- [individual drawing SVGs](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs/Drawings)
- [individual Feedback SVGs](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs/Feedback)

### Study Guide SVGs and pedagogy
- [Companion SVG editor](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md)
- [static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md)
- [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md)
- [pedagogy specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [pedagogy implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/pedagogy.py)

### Ma Tovu Teleprompter
- [Live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/). Its revisioned SVG document/block editor is separate. The Triangle colour contract above also governs its Triangle Visuals; the Teleprompter source repository and full editing contract are not verified here. Inspect live block IDs and revisions, and do not infer that edits to another repository publish here.

**Verification:** identify owner and branch → inspect source and IDs → use documented edit operation → run focused tests and read back → separately verify deployed rendering. Do not treat a source link as proof of semantic or visual correctness.

---

## NCE Visual Learning System: Project Orientation

This section is a **context map**, not an active task request, implementation plan, or instruction to read every linked file. It helps Claude understand the Drawing Library work without a second CLAUDE.md. Read a linked source only when the user's **specific next task** requires it. Do not launch audits, bulk generation, tests, or GitHub Actions merely because this file exists.

#### Where this fits

- [Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)
- This root file contains the repository-wide guidance; [Drawing Library AGENTS.md](docs/AGENTS.md) contains the library-specific operating contract.
- [Drawing Library Knowledge Web](Documentation/Knowledge%20Web.md) and [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) locate ownership and relationships.

**Core distinction:** Job 1 creates canonical educational content. Job 2 composes that existing content into question-specific presentations. These are independent jobs; no task is assigned by this file.

#### Job 1: Populate canonical educational cards

#### 1A. People

**People priority work queues (40 mapped identities):**

**Group 1 — artwork present; recheck before marking complete (1):**
- **Albert Ellis** (P015; Purple Book 341, 348.) — populated portrait, theory/concepts and defining contribution; verify accuracy, layout and pedagogical quality.

**Group 2 — artwork/content not complete; finish or resolve the canonical card (39):**
- **Diana Baumrind** (PX213; Purple Book 1051.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Eric Berne** (P022; Purple Book 361, 355.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Marsha M. Linehan** (P054; Purple Book 1095.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Jerzy Neyman** (PX177; Purple Book 721.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Egon Pearson** (PX178; Purple Book 721.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Henry A. Murray** (P065; Purple Book 667.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Hermann Rorschach** (P135; Purple Book 667.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Christina Morgan** (PX180; Purple Book 667.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Jean Piaget** (P005; Purple Book 12.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Erik Erikson** (P002; Purple Book 15, 78.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **John Bowlby** (P012; Purple Book 25, 70.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Alfred Adler** (P009; Purple Book 72, 1100.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Albert Bandura** (P070; Purple Book 108.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Kurt Lewin** (PX174; Purple Book 191.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Fritz Heider** (PX179; Purple Book 1094.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Shirley Ardell Mason** (PX211; Purple Book 1027.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Bruce W. Tuckman** (P152; Purple Book 481.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **B. F. Skinner** (P017; Purple Book 434, 289.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **H. B. Gelatt** (P072; Purple Book 557.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **John L. Holland** (P057; Purple Book 580.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Stephen Rollnick** (P140; Purple Book 1078, 1077.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **William R. Miller** (P139; Purple Book 1078, 1077.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Sigmund Freud** (P001; Purple Book 209, 213, 223, 935.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Anna Freud** (P115; Purple Book 223.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Joseph Wolpe** (P014; Purple Book 305.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Ivan Pavlov** (P040; Purple Book 305.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Steven C. Hayes** (PX233; Purple Book 1097.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Fritz Perls** (P034; Purple Book 369.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Michael White** (P105; Purple Book 978.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Cheryl White** (P106; Purple Book 978.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **David Epston** (P107; Purple Book 978.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Carl Rogers** (P016; Purple Book 1055, 290, 291, 319, 385.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Virginia M. Axline** (P113; Purple Book 1055.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Dibs** (PX238; Purple Book 1055.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Murray Bowen** (P091; Purple Book 961.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Martin Buber** (P044; Purple Book 319.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Allen E. Ivey** (PX216; Purple Book 394, 398.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Nathan W. Ackerman** (P092; Purple Book 935.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.
- **Irvin D. Yalom** (P035; Purple Book 435.) — fill missing portrait/concepts/contribution, or locate and verify an existing alternate-name card before creating anything.

**People audit basis:** The individual `docs/Drawings/People - ... v1.svg` cards inspected by inventory are mostly name-and-years-only shells with empty `portrait`, `theory-and-concepts` and `defining-contribution` groups. Albert Ellis is a populated exception. Some names have alternate file spellings or no exact-match individual file, so Group 2 means **not yet confirmed complete**, not necessarily nonexistent. Do not confuse existing combined People diagrams with a completed individual People card. This is a source-code inspection, not a live-render or educational sign-off.

**Priority People for the first 120 selected Purple Book questions:** The following **40 unique mapped people/subjects** are linked to that 120-question priority set by the Study Guide's existing `bookMappings.json` `people` field, resolved through `peopleData.json`. These are **priorities for reviewing and filling the existing People cards**, not instructions to create duplicates or a claim that every card is unfinished. Some names differ from the Drawing Library's shorter filenames; match identities rather than literal names. A missing mapping is not proof that a question has no relevant person. Retain the source question references when editing.

- **Diana Baumrind** (PX213): Purple Book 1051.
- **Eric Berne** (P022): Purple Book 361, 355.
- **Marsha M. Linehan** (P054): Purple Book 1095.
- **Jerzy Neyman** (PX177): Purple Book 721.
- **Egon Pearson** (PX178): Purple Book 721.
- **Henry A. Murray** (P065): Purple Book 667.
- **Hermann Rorschach** (P135): Purple Book 667.
- **Christina Morgan** (PX180): Purple Book 667.
- **Jean Piaget** (P005): Purple Book 12.
- **Erik Erikson** (P002): Purple Book 15, 78.
- **John Bowlby** (P012): Purple Book 25, 70.
- **Alfred Adler** (P009): Purple Book 72, 1100.
- **Albert Bandura** (P070): Purple Book 108.
- **Kurt Lewin** (PX174): Purple Book 191.
- **Fritz Heider** (PX179): Purple Book 1094.
- **Shirley Ardell Mason** (PX211): Purple Book 1027.
- **Bruce W. Tuckman** (P152): Purple Book 481.
- **B. F. Skinner** (P017): Purple Book 434, 289.
- **H. B. Gelatt** (P072): Purple Book 557.
- **John L. Holland** (P057): Purple Book 580.
- **Stephen Rollnick** (P140): Purple Book 1078, 1077.
- **William R. Miller** (P139): Purple Book 1078, 1077.
- **Sigmund Freud** (P001): Purple Book 209, 213, 223, 935.
- **Anna Freud** (P115): Purple Book 223.
- **Joseph Wolpe** (P014): Purple Book 305.
- **Ivan Pavlov** (P040): Purple Book 305.
- **Albert Ellis** (P015): Purple Book 341, 348.
- **Steven C. Hayes** (PX233): Purple Book 1097.
- **Fritz Perls** (P034): Purple Book 369.
- **Michael White** (P105): Purple Book 978.
- **Cheryl White** (P106): Purple Book 978.
- **David Epston** (P107): Purple Book 978.
- **Carl Rogers** (P016): Purple Book 1055, 290, 291, 319, 385.
- **Virginia M. Axline** (P113): Purple Book 1055.
- **Dibs** (PX238): Purple Book 1055.
- **Murray Bowen** (P091): Purple Book 961.
- **Martin Buber** (P044): Purple Book 319.
- **Allen E. Ivey** (PX216): Purple Book 394, 398.
- **Nathan W. Ackerman** (P092): Purple Book 935.
- **Irvin D. Yalom** (P035): Purple Book 435.

**Mapping scope:** 43 of the 120 questions have explicit `people` links in the current mapping; the other 77 require a separate content review before declaring the priority list exhaustive. Sources: [Study Guide question-to-people mappings](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/bookMappings.json) and [People identity records](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/peopleData.json).

Existing People cards include completed, partial, and template-only profiles. Future work selects relevant facts about thinkers, theorists, researchers, concepts and contributions from the existing Purple Book question context and verified sources. A person has one canonical card, not one duplicated profile per question. Do not invent information to fill space.

**Reference pointers, not a reading list:**
- [People catalogue](docs/People%20Catalogue%20v1.js)
- [People SVG drawings](docs/Drawings/)
- [Existing thinker template](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg)
- [Original Purple Book questions (1,100), JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)

#### 1B. Feedback

**Feedback priority work queues (120 question families; 491 catalogue cards):**

**Group 1 — artwork appears present on every card; recheck and repair before approval (22 questions):**

1046, 679, 1051, 361, 1095, 169, 707, 811, 12, 15, 25, 70, 78, 72, 87, 108, 115, 116, 112, 666, 355, 398.

**Group 2 — at least one card's artwork is missing or incomplete; finish artwork and then quality-check (98 questions):**

721, 845, 863, 448, 813, 816, 832, 1034, 1036, 825, 826, 827, 838, 857, 886, 451, 862, 140, 408, 423, 610, 619, 621, 631, 634, 660, 667, 676, 687, 692, 498, 696, 985, 866, 1054, 191, 901, 139, 567, 572, 585, 1026, 1029, 1085, 1094, 1027, 455, 1100, 425, 450, 480, 481, 499, 434, 557, 580, 1078, 828, 835, 887, 1037, 1043, 1049, 209, 213, 223, 289, 305, 306, 341, 348, 1097, 369, 978, 1055, 312, 483, 485, 1077, 920, 961, 165, 182, 193, 588, 593, 1039, 290, 291, 313, 319, 385, 328, 394, 396, 935, 435, 500.

**Classification and limitations:** This is a **provisional triage**, not an approved/completed audit. It uses the actual authored Feedback catalogue and Git-tracked SVG inventory, file-size screening (all cards in Group 1 at least 1,250 bytes), and representative source inspection. Source inspection confirmed explicit `Illustration to be added` placeholders in examples from Group 2. File size is only a screening heuristic: Group 1 may still contain thin, inaccurate or incomplete artwork, and Group 2 may contain already illustrated cards. For each of the 491 individual SVGs, confirm artwork exists and communicates the concept, the title/takeaway are correct, the Purple Book answer mapping is exact, and geometry/colour/rendering meet the template. Reclassify only after per-card inspection. Keep the existing working-order question set and do not delete or duplicate cards during triage.

**Priority first 120 Purple Book question families (canonical working order):** These are the 120 selected for Feedback artwork, not printed Purple Book questions 1–120. Preserve this exact membership and order for priority work. The list was derived from the first occurrence of each `bookQuestion` in the [authored Feedback catalogue](docs/Feedback%20Catalogue%20v1.js), excluding blank placeholders. IDs:

1046, 679, 1051, 361, 1095, 169, 707, 721, 845, 863, 448, 811, 813, 816, 832, 1034, 1036, 825, 826, 827, 838, 857, 886, 451, 862, 140, 408, 423, 610, 619, 621, 631, 634, 660, 667, 676, 687, 692, 498, 696, 985, 866, 1054, 12, 15, 25, 70, 78, 72, 87, 108, 191, 901, 139, 567, 572, 585, 1026, 1029, 1085, 1094, 1027, 115, 116, 455, 1100, 425, 450, 480, 481, 499, 434, 557, 580, 1078, 828, 835, 887, 1037, 1043, 1049, 209, 213, 223, 289, 305, 306, 341, 348, 1097, 369, 978, 1055, 312, 483, 485, 1077, 920, 961, 112, 165, 182, 193, 588, 593, 1039, 290, 291, 313, 319, 385, 328, 394, 396, 935, 435, 500, 666, 355, 398.

This work has **two distinct tracks: creating missing teaching content and quality-assuring/repairing already-authored cards**. Neither track begins merely because this file is read.

Existing authored Feedback SVGs coexist with **3,920 intentionally blank** answer-option SVGs covering 980 additional question families. Blank files are not completed artwork. Future work fills them with accurate explanations and teaching visuals grounded in the existing question, correct answer, and distractors. Preserve established templates and completed artwork.

**Existing-card quality audit and repair:** Review completed cards for mathematical and statistical correctness (including formulas, labels, quantities and conceptual claims), accuracy of educational explanations, SVG geometry and viewBox/frame dimensions, object alignment and spacing, legibility, visual hierarchy, title/subtitle/footer layout, colour semantics, and consistency with the established pedagogy specification. Check whether a visual actually teaches the distinction to someone unfamiliar with it, not merely whether it looks attractive. Identify duplicate, stale or misleading artwork and broken catalogue links; fix verified defects without casually replacing sound completed art. Prior examples of targeted repair include Direct Referral sizing, Written Consent circle geometry, and Standard Error of Measurement colour/accuracy issues. Audit findings and fixes are separate from the creation of missing cards; report what was actually checked and verified, and do not claim a full audit from a few examples.

**Reference pointers:**
- [Feedback SVG directory](docs/Feedback/)
- [Authored Feedback catalogue](docs/Feedback%20Catalogue%20v1.js)
- [Blank Feedback catalogue](docs/Blank%20Feedback%20Catalogue%20v1.js)
- [Drawing Library instructions](docs/AGENTS.md)
- [Original Purple Book JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)

The question bank and its mapping already exist. Do not regenerate them as an onboarding step.

#### Job 2: Compose canonical SVGs into question-specific presentations

#### 2A. Feedback / Theory & Concepts → All Answers

All Answers assembles relevant source visuals into a question-level teaching display. The appropriate sources may be Feedback cards or Theory & Concepts drawings. Preserve the quality of existing layouts: some ideas benefit from four separate answer cards; others from one integrated conceptual diagram. The existing six All Answers SVGs are standalone compositions; do not assume they already use live linked assets.

**Reference pointers:**
- [Q4: Kinds of Information](docs/Drawings/all-answers-q4-kinds-of-information.svg)
- [Q5: Parenting Styles](docs/Drawings/all-answers-q5-parenting-styles.svg)
- [Drawings including Theory & Concepts](docs/Drawings/)
- [Feedback assets](docs/Feedback/)
- [Library application](docs/Library%20App%20v1.js)

An existing Claude-created **linked SVG demo** reportedly contains **“Change SVG 1”** and demonstrates nested/linked SVG reuse. Its exact path remains **unverified**. Recover that prior work when a future task requires embedding; do not automatically rebuild the proof of concept.

#### 2B. People → People by Question

The intended Drawing Library has two different People views:
- **People:** canonical individual person cards.
- **People by Question:** a **proposed new tab** for question-specific presentations that reuse canonical People SVGs, adding comparisons, relationships, and context without duplicating the source artwork.

The full standalone People library is not intended to appear wholesale in the Study Guide. Do not describe the proposed tab as implemented until verified.

**Reference pointers:**
- [People catalogue](docs/People%20Catalogue%20v1.js)
- [People template](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg)
- [Library application](docs/Library%20App%20v1.js)
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md)

#### Job 3: Transfer approved Drawing Library artwork into the Study Guide and remove superseded material

**Goal:** Make the Drawing Library the canonical authoring source for educational SVG artwork used by the Study Guide, with a reliable, traceable transfer process and a clean Study Guide that does not accumulate obsolete outlines, duplicate cards, stale catalogue entries or superseded SVG copies. This is a **future workstream description, not authorisation to execute it**. Do not inspect links, transfer assets, delete files, deploy or run workflows merely because this guide was opened.

**3A. Identify and map approved assets.** Select the latest approved, quality-checked canonical SVG from the Drawing Library; exclude unfinished blank placeholders, obsolete revisions and unapproved artwork. Map its stable identity to the original Purple Book question, **exact original answer text** (not shuffled A/B/C/D display position), underlying concept(s), destination and source revision. Paired or combined-answer concepts can legitimately reuse the same accurate individual cards while the question-level composition conveys ordering, relationship and option correctness. Identify whether the target is an original-answer Feedback tile, an All Answers/Companion tab, or a separately owned static SVG resource; these have different editing routes.

**3B. Transfer and maintain synchronisation.** Reuse exact SVG markup rather than redrawing it. Prefer the existing Study Guide native rich-answer and Companion editing routes, their revision checks and validated batch preparation where applicable; do not invent a second competing content store. Maintain a small mapping/status record of canonical asset, target, last transferred source revision, destination revision and verification state, so approved changes can be detected and propagated without blind overwrites. Treat automatic synchronisation as a design goal to evaluate, not an existing verified capability.

**3E. Fast, deployment-free SVG updates through connected tools.** The intended user experience is to select an approved Drawing Library SVG and update its exact Study Guide destination with very little manual effort, ideally using the existing GitHub connection as the familiar entry point. **A GitHub commit alone does not update the live Study Guide**: use the existing revision-aware live content-editing API/connector for supported SVG and rich-answer changes, then reconcile the confirmed live state into authoritative Git-tracked source so a later deployment cannot restore an older copy. Where direct GitHub-triggered editing is technically supported, design a safe bridge that uses the same validated live editor and explicit target mapping, rather than relying on a routine website redeployment or creating a competing data store. Respect the current editing tool's revision checks, exact original answer text, source ownership and renderer restrictions. A change is complete only after live read-back, actual visible rendering and Git reconciliation are verified; never equate a successful GitHub write with live activation. Assess whether a one-click or batch transfer interface is feasible, but do not describe one as already implemented. Do not run GitHub Actions, deploy, or initiate updates without a specific user instruction and the applicable runner authorisation.

**3C. Replace and remove old garbage, not stack copies.** Before writing, inventory the **effective live Study Guide content and the Git-tracked source** for the target, including legacy outlines, bundled fallback artwork, duplicate assets, catalogue/index references and historical overrides. After a replacement is verified, remove or retire superseded active entries, unused old SVG files and stale references so a reload, fallback, rebuild or redeploy cannot resurrect them. Do not merely hide duplicates or leave old garbage active underneath a newer layer. Delete only after a dependency/reference check confirms the material is no longer needed by another question, variation, view or application; preserve protected original questions, assessment data, valid shared resources and necessary provenance. Where a runtime fallback is required, make its precedence explicit and ensure it cannot overwrite newer revisioned content.

**3D. Verify end to end and reconcile.** Check correct question-family and answer-text matching, original-versus-shuffled option behaviour, correct and incorrect Feedback rendering, SVG fidelity, educational content, and Companion layout where applicable. Confirm stored revision/read-back, actual visible rendering after reload, absence of obsolete material in the effective view, and reconciliation back into the authoritative Git source. Verify that the deployment/source path cannot reintroduce retired artwork. Record independently what is storage-verified, visually verified, source-reconciled and still pending; a successful write or Git commit alone does not prove the live study session is current.

**Relevant reference routes (optional, not startup instructions):**
- [Drawing Library Feedback SVGs](docs/Feedback/) and [authored catalogue](docs/Feedback%20Catalogue%20v1.js).
- [Study Guide question/answer editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), including rich-answer overrides and validated batch updates.
- [Study Guide Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md).
- [Study Guide static SVG resource editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md).
- [Study Guide existing rich-answer source](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/feedback-rich-answers.json).

**Definition of done for an assigned transfer:** The approved artwork appears in the intended study-session location with correct mapping and rendering; obsolete replaced material is absent from both effective live content and authoritative deployable source, with no dangling references or reintroduction path; verification results are recorded. No blanket deletion or automatic work is authorised by this definition.

#### Job 4: Audit and improve every Triangle transition

**Goal:** Systematically verify the transition experience for every valid combination of Triangle states and navigation actions, then repair defects without destroying the intentional animation, visual character or interaction model. This is an **assigned-workstream description, not permission to start a scan, edit, deploy or test on entry**.

- **Build the transition matrix when assigned:** Identify the actual state graph and all permitted state-to-state transitions, including navigation between levels, movement among Thoughts/Feelings/Behaviours, Is/Ought/Want, other nested axes or concepts, forward/back depth, rotation, wraparound and direct selection where implemented. Do not assume a simple Cartesian product if some transitions are intentionally disallowed. Include reversals, repeated commands, fast input, starting and ending states, and alternate keyboard shortcuts where applicable.
- **Check function and feel separately:** Verify the correct destination, state consistency, key mapping, uninterrupted navigation, reversibility and infinite wrap where specified. Also inspect continuity, orientation, spatial movement, easing, timing, camera behaviour, object glow, labels and the distinctive animation quality the user values. A transition that merely reaches the correct state is not automatically acceptable.
- **Preserve intentional effects:** Existing 3D movement, spatial staging and per-object glow are design features, not technical debt to flatten, simplify or remove. Avoid full-screen blur, background panels or replacing 3D transitions with abrupt static swaps unless the user explicitly requests such a change.
- **Verify real rendering:** Test the actual Triangle renderer and its keyboard interactions rather than judging solely from static SVGs or code inspection. Record each tested transition, expected versus observed behaviour, visual issues and the exact source/release verified. Distinguish defects from intentional restrictions; do not claim complete coverage without enumerating and checking the full valid matrix.
- **Source boundaries:** The combined Triangle/Study Guide application's active source is in the private ICC-System `study-guide-source-recovery` branch; the Drawing Library and teleprompter have separate editing and rendering contracts. Changes to one do not imply synchronisation to another.

**Optional reference pointers:** [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md), [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), and [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md).

#### Job 5: Add Drawing Library tabs for interactive 3D Triangle visuals

**Goal:** Expand My Drawing Library with dedicated, discoverable tabs and appropriate previews/containers for the user's Triangle 3D visual objects, rather than forcing them into the static educational-card model. This is a **future design and implementation job**, not an instruction to add tabs when this file is read.

- **Inventory and classify when assigned:** Identify each existing Triangle visual/object and its actual runtime source, data/state dependencies and supported interactions. Distinguish static SVG assets from dynamic Canvas, 3D, JavaScript or composite visualisations. Determine meaningful tab categories based on real objects rather than inventing duplicate source art.
- **Design the library experience:** Provide tabs or grouped views that can list, locate, preview and inspect each Triangle visual, with clear identity, state, ownership and source references. Where feasible, offer an interactive preview with the same controls and transition behaviour as its authoritative renderer; where not feasible, label static thumbnails as previews rather than functioning 3D objects.
- **Author once, reuse:** Prefer a shared renderer or source-linked representation over copying 3D implementations into the Drawing Library. If cross-repository runtime reuse is technically unsuitable, specify a versioned adapter or snapshot contract with explicit synchronisation limits. Avoid maintaining two diverging interactive Triangle systems.
- **Keep systems distinct:** The Drawing Library is a catalogue/authoring interface, not automatically the production Triangle runtime. Preserve keyboard interactions, navigation state, geometry, per-object glow, colours and established transition behaviour when integrating interactive previews. Do not disturb existing Feedback, People or All Answers tabs.
- **Verify:** Confirm each intended visual is discoverable in the correct tab, its preview accurately represents the source, interactive controls work where supported, and no obsolete duplicate implementations or stale references are introduced. Document any unsupported behaviours and check both mobile and desktop presentation where relevant.

**Optional reference pointers:** [Drawing Library application](docs/Library%20App%20v1.js), [Drawing Library documentation](docs/README.md), [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), and [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md).

#### Shared visual design authority

Consult only when the assigned task involves educational content or visual design:
- [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md)
- [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)

The first six Study Guide questions are particularly important polished teaching examples. Preserve canonical art and established semantic colours.

#### On entry

This document supplies vocabulary and file locations only. **No work is requested by reading it.** Do not scan the 1,100-question JSON, enumerate thousands of SVGs, audit the repositories, plan every workstream, or modify files just to onboard. Wait for the user's specific task, then open the smallest relevant set of linked sources. Do not consume GitHub Actions runner minutes without explicit, task-specific permission.

#### Feedback card design decisions (context, not a task request)

These are existing design decisions to preserve when the user later assigns Feedback work; **do not start creating or modifying cards on startup**.

- **Canonical source, not duplicate outlines:** Each completed answer/concept card has one authoritative SVG and catalogue reference. An empty frame or generated option placeholder is not a completed card and must not be presented alongside authored artwork as if it were another finished version. Avoid retaining legacy, obsolete, or duplicated cards in the visible teaching catalogue after a verified replacement. Distinguish archival/unfinished source files from published cards.
- **Always-wrong answers:** Use the established [stop-sign SVG template](docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg) when the answer represents a practice that is categorically wrong, rather than forcing it into the normal rectangular Feedback layout. The stop sign is a red octagon with a white border; retain the title, omit the usual middle divider, and use the interior to communicate the prohibition. This is a semantic category, not a blanket treatment of every incorrect multiple-choice option.
- **Concept-pair resolution (confirmed prior decisions):** The problem was not merely that concepts were related: some multiple-choice options contain the *same correct concepts in different orders or combinations*. For Purple Book **#707**, create one Independent Variable card and one Dependent Variable card, then present them side by side in the option's order: **IV → DV** versus **DV → IV**. Both underlying concept cards can be factually correct while only one ordering answers the question correctly. For **#619**, keep Validity and Reliability as distinct reusable concepts and display them together when an option refers to both, rather than fabricating different explanations for each permutation. For **#721**, use reusable Type I and Type II error concepts rather than treating every numeric/letter combination as a new concept. This arrangement can show two correct concept cards beside each other even for an incorrect option; **correctness of the option is judged at the question/relationship level, not by whether an individual concept card is true**. Use the same logic for other genuine pair cases (for example DSM/ICD), but verify each question rather than assuming all pairs follow identical rules.
- **Combined answer options:** Multiple-choice options such as “A and B,” “B and C,” or “all of the above” describe combinations, not independent new concepts. Map the actual concepts and their relationships first; reuse canonical concept cards in the question-level composition rather than inventing duplicate artwork for the combination label.
- **Question-specific versus reusable knowledge:** Feedback cards explain the answer or concept, while All Answers and the proposed People by Question view arrange existing cards around the question's teaching context. A question's four lettered options are not always the correct boundaries for reusable educational visuals. Do not let original answer order dictate card ontology when that would damage clarity.
- **Established frame:** Ordinary Feedback cards use the established 163 × 204 frame proportions and consistent title/subtitle/footer conventions. The stop-sign category is an intentional exception. Existing completed artwork is preserved unless a specific replacement is authorised.
- **Current limitation:** A large batch of generated blank Option A-D placeholders exists in `docs/Feedback/` and the blank catalogue. These are unfinished scaffolds, not teaching artwork. Their presence is not evidence that the corresponding question families have been completed; no claim is made here that all placeholders have been physically deleted.

## Annotated reference directory: one entry per unique destination

This is a **static map for future conversations**, not a task list. Each destination appears once in this directory, even if it is linked elsewhere above. The five sentences under each entry explain its role without requiring Claude to open it. Do not open any link, run a scan, or start either job merely because this document was loaded. The user can select a link or assign a task later; update this briefing only when explicitly working on its maintenance or when an authorised change requires correcting its context.

### Repository entry points and live sites

**[README.md](README.md)**. This README is the entry map for README.md. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/)**. This is the live Ma Tovu Teleprompter application. It is separate from the Drawing Library and Study Guide publication paths. The canonical source repository was not verified in this project context. Triangle visual conventions may be shared without automatic file synchronisation. Inspect its own live revisioned editing surface before any authorised edit.


### Drawing Library sources

**[docs/AGENTS.md](docs/AGENTS.md)**. This is a scoped operating guide for agents working in its project. It describes how to find relevant files and choose bounded editing routes. It is distinct from the repository-wide project briefing in CLAUDE.md. Its instructions apply when work touches the corresponding project. Its presence does not create a new assignment or authorise an action.

**[docs/README.md](docs/README.md)**. This README is the entry map for README.md. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[library app](docs/Library%20App%20v1.js)**. This is part of the Drawing Library's application implementation. It governs how the site presents or manages its source assets. The SVG files and catalogues remain separate canonical content sources. Use it for tasks involving app behaviour or the proposed People by Question view. A code change alone does not prove the live website has updated.

**[catalogue](docs/Library%20Catalogue%20v1.js)**. This catalogue indexes other library drawings. It connects library records with their SVG asset locations and metadata. Use a targeted record search when a task involves a particular question, person, or drawing. The catalogue is an index, not the artwork itself. Check the referenced SVG before concluding what has been completed.

**[Feedback catalogue](docs/Feedback%20Catalogue%20v1.js)**. This catalogue indexes authored Feedback cards. It connects library records with their SVG asset locations and metadata. Use a targeted record search when a task involves a particular question, person, or drawing. The catalogue is an index, not the artwork itself. Check the referenced SVG before concluding what has been completed.

**[SVG drawings](docs/Drawings/)**. This directory contains individual drawing and People SVG assets. Each SVG can be a canonical source for later question-level compositions. Its size makes a complete directory read unsuitable for onboarding. Locate assets by question number, person, or concept when a task calls for them. Preserve completed source artwork when creating compositions that reuse it.

**[Feedback SVGs](docs/Feedback/)**. This directory contains individual Feedback answer-option SVG assets. Each SVG can be a canonical source for later question-level compositions. Its size makes a complete directory read unsuitable for onboarding. Locate assets by question number, person, or concept when a task calls for them. Preserve completed source artwork when creating compositions that reuse it.

**[People catalogue](docs/People%20Catalogue%20v1.js)**. This catalogue indexes People cards. It connects library records with their SVG asset locations and metadata. Use a targeted record search when a task involves a particular question, person, or drawing. The catalogue is an index, not the artwork itself. Check the referenced SVG before concluding what has been completed.

**[Existing thinker template](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg)**. This SVG provides an existing visual starting point for People cards. It belongs to the Drawing Library rather than the Study Guide runtime. Its layout can guide creation of additional thinker profiles. A template-only card is not evidence that its educational content is complete. Preserve the established design while adding verified content for an assigned person.

**[Blank Feedback catalogue](docs/Blank%20Feedback%20Catalogue%20v1.js)**. This catalogue indexes blank Feedback placeholders. It connects library records with their SVG asset locations and metadata. Use a targeted record search when a task involves a particular question, person, or drawing. The catalogue is an index, not the artwork itself. Check the referenced SVG before concluding what has been completed.

**[Q4: Kinds of Information](docs/Drawings/all-answers-q4-kinds-of-information.svg)**. This is an existing All Answers teaching composition for one of the first six questions. It is a concrete visual example, not a general template mandate. Its current artwork is standalone rather than confirmed to embed live source SVGs. Inspect its actual layout before proposing changes to the composition system. The design goal is reusable canonical assets without losing pedagogical clarity.

**[Q5: Parenting Styles](docs/Drawings/all-answers-q5-parenting-styles.svg)**. This is an existing All Answers teaching composition for one of the first six questions. It is a concrete visual example, not a general template mandate. Its current artwork is standalone rather than confirmed to embed live source SVGs. Inspect its actual layout before proposing changes to the composition system. The design goal is reusable canonical assets without losing pedagogical clarity.


### Study Guide and Purple Book

**[ICC-System repository](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide)**. This reference is a source or navigation entry for ICC-System repository. It belongs to the Study Guide and Triangle project context. It can help locate the correct owner or verify an implementation detail. Consult it only when a specific assignment needs that information. Its inclusion here is not an instruction to read or change it.

**[Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md)**. This is a focused authoring or editing reference for Companion tab editing. It identifies a particular kind of source or supported operation. Its workflow is relevant only when a user requests that kind of change. Different editors and asset stores do not automatically synchronise. Read the exact route before performing an authorised edit.

**[answer and question content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md)**. This is a focused authoring or editing reference for answer and question content editing. It identifies a particular kind of source or supported operation. Its workflow is relevant only when a user requests that kind of change. Different editors and asset stores do not automatically synchronise. Read the exact route before performing an authorised edit.

**[static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md)**. This is a focused authoring or editing reference for static SVG resource authoring. It identifies a particular kind of source or supported operation. Its workflow is relevant only when a user requests that kind of change. Different editors and asset stores do not automatically synchronise. Read the exact route before performing an authorised edit.

**[Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md)**. This is a focused authoring or editing reference for Triangle visual editing. It identifies a particular kind of source or supported operation. Its workflow is relevant only when a user requests that kind of change. Different editors and asset stores do not automatically synchronise. Read the exact route before performing an authorised edit.

**[canonical imported question dataset](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)**. This is the imported original Purple Book question dataset. It supplies the existing question identities and answer context for the 1,100-question collection. People and Feedback work may require targeted records from it. The dataset belongs to the private ICC-System Study Guide source branch. Do not load the entire dataset or regenerate it simply to onboard.

**[data ownership and editing constraints](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/README.md)**. This README is the entry map for data ownership and editing constraints. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[separate offline question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md)**. This is a focused authoring or editing reference for separate offline question packages. It identifies a particular kind of source or supported operation. Its workflow is relevant only when a user requests that kind of change. Different editors and asset stores do not automatically synchronise. Read the exact route before performing an authorised edit.

**[Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md)**. This is a navigation map for the Study Guide. It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components. Its links are pointers, not instructions to inspect every dependency. Its relationship claims require confirmation against the actual source when making changes.

**[Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md)**. This reference concerns the instructional design and educational communication system. It helps evaluate whether a visual teaches its intended concept clearly. The Study Guide profile is relevant to its own layer of that system. Consult it when a task involves explanation quality, layout, or learning design. It is not an instruction to redesign completed cards on entry.

**[ICC-System root CLAUDE.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/CLAUDE.md)**. This is the entry briefing for its own repository. It provides project context and points to authoritative documentation. It is not a transcript or a substitute for current source files. Use it when a task moves into that repository. Reading it does not authorise a new workstream.

**[Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/README.md)**. This README is the entry map for Study Guide README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Study Guide AGENTS.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md)**. This is a scoped operating guide for agents working in its project. It describes how to find relevant files and choose bounded editing routes. It is distinct from the repository-wide project briefing in CLAUDE.md. Its instructions apply when work touches the corresponding project. Its presence does not create a new assignment or authorise an action.

**[Study Guide resources index](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/README.md)**. This README is the entry map for Study Guide resources index. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Purple Book resource README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/README.md)**. This README is the entry map for Purple Book resource README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Study Guide deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/README.md)**. This README is the entry map for Study Guide deployment README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Study Guide Purple Book UI README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/purple-book/README.md)**. This README is the entry map for Study Guide Purple Book UI README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Shared Study Guide resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/shared/README.md)**. This README is the entry map for Shared Study Guide resources. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.


### Triangle and Study Guide

**[Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md)**. This README is the entry map for Triangle source overview. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[approved colour contract, including Teleprompter Triangle Visuals](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)**. This reference concerns semantic colours used by the Triangle system. It helps distinguish approved meanings from arbitrary decoration. The written contract has a different role from the other colour references. Use it when a task changes Triangle visuals or colour-dependent presentations. Do not infer that modifying one repository updates another live system.

**[runtime palette and named concept colours](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/palettes.js)**. This reference concerns semantic colours used by the Triangle system. It helps distinguish approved meanings from arbitrary decoration. The runtime palette has a different role from the other colour references. Use it when a task changes Triangle visuals or colour-dependent presentations. Do not infer that modifying one repository updates another live system.

**[colour-role test](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tests/test_triangle_colour_roles.mjs)**. This reference concerns semantic colours used by the Triangle system. It helps distinguish approved meanings from arbitrary decoration. The focused test has a different role from the other colour references. Use it when a task changes Triangle visuals or colour-dependent presentations. Do not infer that modifying one repository updates another live system.

**[Triangle resources README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/README.md)**. This README is the entry map for Triangle resources README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[Triangle model README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/README.md)**. This README is the entry map for Triangle model README. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.


### Shared specifications and navigation

**[Documentation/Knowledge Web.md](Documentation/Knowledge%20Web.md)**. This is a navigation map for the Personal Tools repository. It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components. Its links are pointers, not instructions to inspect every dependency. Its relationship claims require confirmation against the actual source when making changes.

**[Documentation/Tool Documentation Standard.md](Documentation/Tool%20Documentation%20Standard.md)**. This reference is a source or navigation entry for Tool Documentation Standard.md. It belongs to the Personal Tools and Drawing Library project context. It can help locate the correct owner or verify an implementation detail. Consult it only when a specific assignment needs that information. Its inclusion here is not an instruction to read or change it.

**[Documentation/README.md](Documentation/README.md)**. This README is the entry map for README.md. It describes the scope or ownership of its directory or subsystem. Use it to locate the correct source and related editing contracts. It is more relevant when the next task touches that subsystem. Do not treat its presence as a request to inspect or update the subsystem.

**[tool specification](Documentation/Tool%20Specifications/)**. This reference is a source or navigation entry for tool specification. It belongs to the Personal Tools and Drawing Library project context. It can help locate the correct owner or verify an implementation detail. Consult it only when a specific assignment needs that information. Its inclusion here is not an instruction to read or change it.

**[pedagogy specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Pedagogy%20Specification.md)**. This reference concerns the instructional design and educational communication system. It helps evaluate whether a visual teaches its intended concept clearly. The specification is relevant to its own layer of that system. Consult it when a task involves explanation quality, layout, or learning design. It is not an instruction to redesign completed cards on entry.

**[pedagogy implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/pedagogy.py)**. This reference concerns the instructional design and educational communication system. It helps evaluate whether a visual teaches its intended concept clearly. The implementation is relevant to its own layer of that system. Consult it when a task involves explanation quality, layout, or learning design. It is not an instruction to redesign completed cards on entry.

**[Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)**. This is the public-facing Drawing Library website. It is useful for seeing how committed SVGs and catalogues are presented. Browser-local edits are not equivalent to GitHub source changes. Its visible state may differ from an unpublished source commit. Use it for task-specific display checks rather than onboarding scans.

**[Visual Output Specification](Documentation/Visual%20Output%20Specification%20v1.0.md)**. This reference is a source or navigation entry for Visual Output Specification. It belongs to the Personal Tools and Drawing Library project context. It can help locate the correct owner or verify an implementation detail. Consult it only when a specific assignment needs that information. Its inclusion here is not an instruction to read or change it.

**[Knowledge Web Explorer Specification](Documentation/Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md)**. This is a navigation map for the Personal Tools repository. It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components. Its links are pointers, not instructions to inspect every dependency. Its relationship claims require confirmation against the actual source when making changes.


## GitHub repository directory (reference only)

The following are the 12 repositories visible in the connected GitHub account at the time this index was written. Each has exactly three descriptive sentences explaining its purpose and relationship to the two Drawing Library jobs. **This is not a startup reading list, permission to fetch private repositories, or an instruction to inspect, execute, modify, or synchronise anything.** Private repositories are identified only at a high level; do not copy their contents into this public repository. The user chooses whether and when to explore any repository.

### [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools)

This is the public home of My Drawing Library, its canonical People and Feedback SVGs, catalogues, site code, and shared pedagogy tools. It directly owns Job 1, creating and enriching canonical cards, and the Drawing Library side of Job 2, composing those cards into question-level views. Its root CLAUDE.md is the passive context briefing; specific files are opened only when you assign a task.

### [ICC-System](https://github.com/thytabakman-jpg/ICC-System)

This private repository contains the combined Study Guide and Triangles project, with its active website source on the study-guide-source-recovery branch rather than main. Its Purple Book question bank, teaching presentations, and Triangle conventions provide important context for both jobs, especially mapping canonical cards to question-specific compositions. It is a separate source and publication boundary; Drawing Library changes do not automatically update the Study Guide.

### [Reaserch](https://github.com/thytabakman-jpg/Reaserch)

This private repository preserves legacy research material and earlier system work as a historical reference collection. It may provide background for pedagogical or conceptual decisions in either job, but it is not the canonical Drawing Library or Study Guide source. Use it only if you request historical research or provenance.

### [Research-System](https://github.com/thytabakman-jpg/Research-System)

This private repository is a newer research and project-knowledge architecture, with some migrated research authority and other migration work still open. It is indirectly relevant when a card or composition needs support from a separate research project, not for routine SVG authoring. Its current owner documents take precedence over historical copies when a task explicitly calls for research evidence.

### [Take-2](https://github.com/thytabakman-jpg/Take-2)

This public repository is an experimental clean-room research operating kernel with controlled capability promotion. It is not an owner of People, Feedback, All Answers, or People by Question content, though its experimental methods may inform a separately assigned tooling task. Treat its experiments as optional background rather than required onboarding.

### [Take-3](https://github.com/thytabakman-jpg/Take-3)

This public repository records a retired system experiment, with its historical collection also referenced from Reaserch. It has no direct operational role in the two Drawing Library jobs. Consult it only for an explicitly requested historical comparison.

### [Take-4](https://github.com/thytabakman-jpg/Take-4)

This public repository records another retired system experiment, preserving its historical revision and provenance. It has no direct operational role in either Drawing Library job. Its contents are optional historical evidence rather than current implementation guidance.

### [Take-5](https://github.com/thytabakman-jpg/Take-5)

This public repository documents a working controller-stack lineage and its authority boundaries. It may be relevant to separately assigned automation or agent-workflow research, but it does not own the two educational SVG jobs. Do not treat its controller documentation as an instruction to execute tasks during onboarding.

### [Local-File-Renamer](https://github.com/thytabakman-jpg/Local-File-Renamer)

This public repository contains a Windows utility for file naming, folder organisation, duplicate review, and recoverable filesystem operations. It may assist a separately assigned asset-naming or duplicate-cleanup task in the Drawing Library, but it does not define card content or teaching compositions. Using it is optional and never implied by the existence of SVG filenames.

### [Limits-of-Justification](https://github.com/thytabakman-jpg/Limits-of-Justification)

This private repository contains a philosophical and formal research programme about justification, authority, truth, and related models. It is only indirectly relevant when a particular People card or educational composition draws on that research. It is not a source of Purple Book question identities or Drawing Library publishing rules.

### [PaperForge](https://github.com/thytabakman-jpg/PaperForge)

This public repository develops a local desktop PDF editor with document-management improvements. It may be useful for a separately requested PDF preparation or source-document workflow, not for ordinary People or Feedback SVG editing. Its development status does not imply a ready integration with the Drawing Library.

### [AI-Conversation-Exporter](https://github.com/thytabakman-jpg/AI-Conversation-Exporter)

This public repository maintains a local-first browser extension for exporting and transferring AI conversations. It may help preserve discussion context or handoffs when you explicitly request that workflow, but CLAUDE.md itself provides the shared project orientation for new chats. It is not required for either SVG job and must not be run automatically.
