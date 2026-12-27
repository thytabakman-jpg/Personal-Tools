# Claude Code repository guide

This file is a small entry point, not a replacement for maintained specifications or a transcript of earlier chats.

## Navigation and authority
- Start at [README.md](README.md) for purpose, source status, and operational guidance.
- Use [Documentation/Knowledge Web.md](Documentation/Knowledge%20Web.md) to find the file that owns a task, its relationships, and verification evidence. Its relationship/semantic qualification remains OPEN; do not treat the index as a runtime guarantee.
- Consult [Documentation/Tool Documentation Standard.md](Documentation/Tool%20Documentation%20Standard.md), [Documentation/README.md](Documentation/README.md), and the applicable [tool specification](Documentation/Tool%20Specifications/) before changing a tool.
- For the Drawing Library, read [docs/AGENTS.md](docs/AGENTS.md) and [docs/README.md](docs/README.md). Its committed SVGs and catalogues, not browser-local previews, are source.
- For the separate combined Study Guide/Triangles application, follow the project README on the `study-guide-source-recovery` branch of the private [ICC-System repository](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide). Do not assume ICC-System main is the website source.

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

#### NCE Visual Learning System: Project Orientation (consolidated)

This section is a **context map**, not an active task request, implementation plan, or instruction to read every linked file. It helps Claude understand the Drawing Library work without a second CLAUDE.md. Read a linked source only when the user's **specific next task** requires it. Do not launch audits, bulk generation, tests, or GitHub Actions merely because this file exists.

#### Where this fits

- [Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)
- This root file contains the repository-wide guidance; [Drawing Library AGENTS.md](docs/AGENTS.md) contains the library-specific operating contract.
- [Drawing Library Knowledge Web](Documentation/Knowledge%20Web.md) and [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) locate ownership and relationships.

**Core distinction:** Job 1 creates canonical educational content. Job 2 composes that existing content into question-specific presentations. These are independent jobs; no task is assigned by this file.

#### Job 1: Populate canonical educational cards

#### 1A. People

Existing People cards include completed, partial, and template-only profiles. Future work selects relevant facts about thinkers, theorists, researchers, concepts and contributions from the existing Purple Book question context and verified sources. A person has one canonical card, not one duplicated profile per question. Do not invent information to fill space.

**Reference pointers, not a reading list:**
- [People catalogue](docs/People%20Catalogue%20v1.js)
- [People SVG drawings](docs/Drawings/)
- [Existing thinker template](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg)
- [Original Purple Book questions (1,100), JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)

#### 1B. Feedback

Existing authored Feedback SVGs coexist with **3,920 intentionally blank** answer-option SVGs covering 980 additional question families. Blank files are not completed artwork. Future work fills them with accurate explanations and teaching visuals grounded in the existing question, correct answer, and distractors. Preserve established templates and completed artwork.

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

#### Shared visual design authority

Consult only when the assigned task involves educational content or visual design:
- [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md)
- [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)

The first six Study Guide questions are particularly important polished teaching examples. Preserve canonical art and established semantic colours.

#### On entry

This document supplies vocabulary and file locations only. **No work is requested by reading it.** Do not scan the 1,100-question JSON, enumerate thousands of SVGs, audit the repositories, plan every workstream, or modify files just to onboard. Wait for the user's specific task, then open the smallest relevant set of linked sources. Do not consume GitHub Actions runner minutes without explicit, task-specific permission.

#### Additional reference files (optional navigation only)

These are **bookmarks for future task-specific work**, not required onboarding reading. Do not open them in bulk, recursively follow their links, or inspect their contents unless the user's next assignment makes a particular reference relevant. Some links lead to large directories or JSON files.

#### Cross-repository orientation and knowledge webs
- [Personal Tools root CLAUDE.md](CLAUDE.md) — repository-wide agent context.
- [Personal Tools Knowledge Web](Documentation/Knowledge%20Web.md) — architecture and file relationships.
- [Personal Tools documentation index](Documentation/README.md) — tool and specification index.
- [Personal Tools repository README](../README.md) — repository purpose and structure.
- [ICC-System root CLAUDE.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/CLAUDE.md) — cross-repository orientation.
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) — Study Guide ownership and relationships.
- [Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/README.md) — project entry point.
- [Study Guide AGENTS.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md) — project-scoped operating context.

#### Study Guide and Purple Book
- [Study Guide resources index](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/README.md) — source resource map.
- [Purple Book resource README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/README.md) — question-bank resource entry.
- [Purple Book data README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/README.md) — data directory guidance.
- [Original Purple Book question JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json) — large authoritative question source; open only for targeted work.
- [Study Guide deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/README.md) — deployment ownership, not an instruction to deploy.
- [Study Guide Purple Book UI README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/purple-book/README.md) — presentation-side source navigation.

#### Triangle and shared educational architecture
- [Triangle resources README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/README.md) — Triangle source overview.
- [Triangle model README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/README.md) — semantic/model entry.
- [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md) — authoritative semantic colour reference.
- [Triangle presentation README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md) — presentation-side Triangle entry.
- [Shared Study Guide resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/shared/README.md) — shared educational source overview.
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md) — study-specific pedagogy context.
- [Personal Tools Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md) — general visual teaching authority.
- [Visual Output Specification](Documentation/Visual%20Output%20Specification%20v1.0.md) — related visual output contract.

#### Drawing Library implementation and maintenance
- [Drawing Library README](docs/README.md) — library-specific entry.
- [Drawing Library AGENTS.md](docs/AGENTS.md) — local development guidance.
- [Drawing Library application](docs/Library%20App%20v1.js) — current app implementation reference.
- [People SVG drawings](docs/Drawings/) — individual and composed artwork.
- [Feedback SVGs](docs/Feedback/) — canonical answer-option cards.
- [Authored Feedback catalogue](docs/Feedback%20Catalogue%20v1.js) — existing authored card index.
- [Blank Feedback catalogue](docs/Blank%20Feedback%20Catalogue%20v1.js) — generated blank-card index.
- [People catalogue](docs/People%20Catalogue%20v1.js) — People asset index.
- [Knowledge Web Explorer Specification](Documentation/Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) — navigation tooling, only if a future task requires it.

**Navigation rule:** choose the relevant job above, then consult only the reference that resolves the next concrete question. The existence of this index does not authorise a repository audit, bulk file reading, implementation, or GitHub Actions.
