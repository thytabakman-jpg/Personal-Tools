# Claude extended context

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


**GitHub Actions execution rule:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task.

Technical references: [GitHub Actions billing and free usage](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners (my computer)](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners).

Check `runs-on`, workflow triggers and runner status before execution. Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.

Technical reference for My Drawing Library, the Study Guide, their educational visuals and related systems. [CLAUDE.md](../../../CLAUDE.md) defines the primary assignment and current execution rules.

**Navigate by section.** List the headings and read the section relevant to the assigned task:

```bash
grep -n '^#' "Documentation/Claude Extended Context/CLAUDE Extended Context.md"
```

To find what one linked file is for, search for its name: `grep -n -F 'CONTENT_EDITING' "Documentation/Claude Extended Context/CLAUDE Extended Context.md"`.

**Upkeep:** Keep shared technical context here; maintain active checklists and completion evidence in the linked job plans and extended contexts. Job scope belongs to the current `Documentation/Claude Jobs/CLAUDE Job N.md` plan, release authority to `Documentation/Integration/CLAUDE Release.md`, and Drawing Library editing rules to `docs/AGENTS.md` and `docs/README.md`. Historical context is reference material, not a competing active job queue.
---

## Ownership and Authority


### Navigation and source authority
- [README.md](../../../README.md) describes repository purpose, source status, and operational guidance; open it when repository-wide source ownership is relevant.
- [Documentation/Knowledge Web.md](../../../Reasoning/Documentation/Knowledge%20Web.md) maps file ownership and relationships. Verify relevant relationships against the current source before changing dependencies.
- [Documentation/Tool Documentation Standard.md](../../../Reasoning/Documentation/Tool%20Documentation%20Standard.md), [Documentation/README.md](../../../Reasoning/Documentation/README.md), and [tool specifications](../../../Reasoning/Documentation/Tool%20Specifications/) are optional references for a later tool-specific assignment.
- [docs/AGENTS.md](../../../docs/AGENTS.md) and [docs/README.md](../../../docs/README.md) describe Drawing Library conventions and source ownership. Committed SVGs and catalogues, not browser-local previews, are canonical.
- The combined Study Guide/Triangles application lives in the private [ICC-System project](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide) on `study-guide-source-recovery`, not repository `main`. Its project documentation is available if a later task concerns that application.

### Source-to-verification workflow
1. Identify the actual owning repository, branch, file, and applicable contract; use targeted search rather than loading the whole repository.
2. Inspect the relevant source, tests, references, and impact before editing. Do not invent prior decisions, requirements, or test results.
3. Keep changes scoped; preserve visual templates, SVG editability, catalogue references, and established conventions unless the task requires changes.
4. Verify with relevant local checks and inspect resulting diffs. Distinguish verified results from open questions.
5. Do not deploy or publish merely because code was changed. Check the actual source and release path first.
6. Follow the GitHub Actions execution rule above. Inspect workflow triggers before committing, pushing, or opening PRs; use permitted free computing.


### Source contracts by task

Follow the exact source and editing contract before changing anything. Separate systems do not automatically synchronize or publish.

#### Triangle colours
- [approved colour contract, including Teleprompter Triangle Visuals](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)
- [runtime palette and named concept colours](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/palettes.js)
- [colour-role test](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tests/test_triangle_colour_roles.mjs)

#### Purple Book 1,100 questions
- [canonical imported question dataset](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)
- [data ownership and editing constraints](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/README.md)
- [supported question and answer editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md)
- [separate offline question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md)

#### My Drawing Library v2
- [AI instructions](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/AGENTS.md)
- [canonical SVG source and publishing rules](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/README.md)
- [library app implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Library%20App%20v1.js)
- [Feedback record catalogue](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Feedback%20Catalogue%20v1.js)
- [individual drawing SVGs](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs/Drawings)
- [individual Feedback SVGs](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs/Feedback)

#### Study Guide SVGs and pedagogy
- [Companion SVG editor](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md)
- [static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md)
- [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md)
- [pedagogy specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [pedagogy implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Tools/pedagogy.py)

#### Ma Tovu Teleprompter
- [Live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/). Its revisioned SVG document/block editor is separate. The Triangle colour contract above also governs its Triangle Visuals; the Teleprompter source repository and full editing contract are not verified here. Inspect live block IDs and revisions, and do not infer that edits to another repository publish here.

**Verification:** identify owner and branch → inspect source and IDs → use documented edit operation → run focused tests and read back → separately verify deployed rendering. Do not treat a source link as proof of semantic or visual correctness.

---


### Release ownership

[Shared release and deployment](../CLAUDE%20Release.md) is the publication and live-verification process for implementation handoffs from Jobs 1–6, where publication is needed. Existing authorised direct content and card rollout routes remain available. Upstream jobs close on verified implementation and authoritative source integration, not publication. Qualified subsets can deploy early with applicable publication approval. For the Study Guide, verify the current authoritative source branch before any merge or site release; do not equate Git integration with publication.



### Drawing Library source layout

For Drawing Library work in [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](../../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

## Navigation


### Task-based reference directory

Use the owning source for a task. These links are navigation, while the source file supplies the detailed contract. Follow [CLAUDE.md](../../../CLAUDE.md) for session execution and [CLAUDE Release.md](../CLAUDE%20Release.md) for publication.

#### Repository entry points and live sites

- [README.md](../../../README.md): Repository purpose, current system map and operational guidance.
- [live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/): This is the live Ma Tovu Teleprompter application. The canonical source repository was not verified in this project context.

#### Drawing Library sources

- [docs/AGENTS.md](../../../docs/AGENTS.md): It describes how to find relevant files and choose bounded editing routes. Its instructions apply when work touches the corresponding project.
- [docs/README.md](../../../docs/README.md): Canonical Drawing Library assets, catalogue conventions and publication workflow.
- [library app](../../../docs/Library%20App%20v1.js): It governs how the site presents or manages its source assets. Use it for tasks involving app behaviour or the proposed People by Question view.
- [catalogue](../../../docs/Library%20Catalogue%20v1.js): This catalogue indexes other library drawings. It connects library records with their SVG asset locations and metadata.
- [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js): This catalogue indexes authored Feedback cards. It connects library records with their SVG asset locations and metadata.
- [SVG drawings](../../../docs/Drawings/): This directory contains individual drawing and People SVG assets. Each SVG can be a canonical source for later question-level compositions.
- [Feedback SVGs](../../../docs/Feedback/): This directory contains individual Feedback answer-option SVG assets. Each SVG can be a canonical source for later question-level compositions.
- [People catalogue](../../../docs/People%20Catalogue%20v1.js): This catalogue indexes People cards. It connects library records with their SVG asset locations and metadata.
- [Existing thinker template](../../../docs/Drawings/People%20-%20Thinker%20Template%20v1.svg): This SVG provides an existing visual starting point for People cards. Its layout can guide creation of additional thinker profiles.
- [Blank Feedback catalogue](../../../docs/Blank%20Feedback%20Catalogue%20v1.js): This catalogue indexes blank Feedback placeholders. It connects library records with their SVG asset locations and metadata.
- [Q4: Kinds of Information](../../../docs/Drawings/all-answers-q4-kinds-of-information.svg): This is an existing All Answers teaching composition for one of the first six questions. It is a concrete visual example, not a general template mandate.
- [Q5: Parenting Styles](../../../docs/Drawings/all-answers-q5-parenting-styles.svg): This is an existing All Answers teaching composition for one of the first six questions. It is a concrete visual example, not a general template mandate.

#### Study Guide and Purple Book

- [ICC-System Study Guide project](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide): Source tree for the Study Guide, question bank and production Triangle.
- [Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md): Editing procedure and source contract for the named Study Guide operation.
- [answer and question content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md): Editing procedure and source contract for the named Study Guide operation.
- [static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md): Editing procedure and source contract for the named Study Guide operation.
- [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md): Editing procedure and source contract for the named Study Guide operation.
- [canonical imported question dataset](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json): This is the imported original Purple Book question dataset. It supplies the existing question identities and answer context for the 1,100-question collection.
- [data ownership and editing constraints](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/README.md): Ownership and editing rules for the imported Purple Book dataset.
- [separate offline question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md): Editing procedure and source contract for the named Study Guide operation.
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md): It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components.
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md): The Study Guide profile is relevant to its own layer of that system. Consult it when a task involves explanation quality, layout, or learning design.
- [ICC-System root CLAUDE.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/CLAUDE.md): Repository-specific operating instructions for work in ICC-System.
- [Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/README.md): Study Guide project structure and maintained source entry points.
- [Study Guide AGENTS.md](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md): It describes how to find relevant files and choose bounded editing routes. Its instructions apply when work touches the corresponding project.
- [Study Guide resources index](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/README.md): Ownership and organisation of shared Study Guide resources.
- [Purple Book resource README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/README.md): Purple Book source assets and data conventions.
- [Study Guide deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/README.md): Deployment layout, release operations and verification references.
- [Study Guide Purple Book UI README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/purple-book/README.md): Purple Book application component structure and integration points.
- [Shared Study Guide resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/shared/README.md): Shared source conventions and resources used across Study Guide features.

#### Triangle and Study Guide

- [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md): Triangle runtime structure, source modules and visual behaviour.
- [approved colour contract, including Teleprompter Triangle Visuals](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md): It helps distinguish approved meanings from arbitrary decoration. Use it when a task changes Triangle visuals or colour-dependent presentations.
- [runtime palette and named concept colours](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/palettes.js): It helps distinguish approved meanings from arbitrary decoration. Use it when a task changes Triangle visuals or colour-dependent presentations.
- [colour-role test](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tests/test_triangle_colour_roles.mjs): It helps distinguish approved meanings from arbitrary decoration. Use it when a task changes Triangle visuals or colour-dependent presentations.
- [Triangle resources README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/README.md): Maintained source documentation for the named subsystem.
- [Triangle model README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/README.md): Maintained source documentation for the named subsystem.

#### Shared specifications and navigation

- [Documentation/Knowledge Web.md](../../../Reasoning/Documentation/Knowledge%20Web.md): It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components.
- [Documentation/Tool Documentation Standard.md](../../../Reasoning/Documentation/Tool%20Documentation%20Standard.md): Standards for maintaining source contracts and tool documentation.
- [Documentation/README.md](../../../Reasoning/Documentation/README.md): Index of maintained tool and system documentation.
- [tool specification](../../../Reasoning/Documentation/Tool%20Specifications/): Index of governing tool specifications.
- [pedagogy specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md): Consult it when a task involves explanation quality, layout, or learning design.
- [pedagogy implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Tools/pedagogy.py): Consult it when a task involves explanation quality, layout, or learning design.
- [Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/): This is the public-facing Drawing Library website. Browser-local edits are not equivalent to GitHub source changes.
- [Visual Output Specification](../../../Reasoning/Documentation/Visual%20Output%20Specification%20v1.0.md): Visual output requirements and verification criteria.
- [Knowledge Web Explorer Specification](../../../Reasoning/Documentation/Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md): It identifies maintained owners and relationships rather than serving as an implementation file. Use it to locate the authoritative document when a task crosses components.


### Job navigation

The current plans own tasks and acceptance criteria; use these links to open the relevant plan directly.

1. [Job 1 — Individual study cards](../Claude%20Jobs/CLAUDE%20Job%201.md)
2. [Job 2 — Study compositions](../Claude%20Jobs/CLAUDE%20Job%202.md)
3. [Job 3 — Study Guide integration and accepted-card updates](../Claude%20Jobs/CLAUDE%20Job%203.md)
4. [Job 4 — Triangle experience](../Claude%20Jobs/CLAUDE%20Job%204.md)
5. [Job 5 — Interactive visual library](../Claude%20Jobs/CLAUDE%20Job%205.md)
6. [Job 6 — Dinosaur visual library](../Claude%20Jobs/CLAUDE%20Job%206.md)

[Shared release and deployment](../CLAUDE%20Release.md) is a process, not a numbered job. Each job has an independent implementation completion and may be released alone or batched. Historical numbering and cross-references in preserved extended context are provenance, not current ownership. Job 2's composition details remain in the preserved Job 1 extended context; Job 3's technical details originate in the former Job 2 context; Job 6 anatomy details originate in former Job 5J. No automatic promotion of experimental library artwork into the Study Guide.

## Operating Instructions


### Continuity and privacy
Use tracked decisions and project documentation for previous work. When a required decision is absent, request a handoff. Keep private [ICC-System](https://github.com/thytabakman-jpg/ICC-System) material within its authorised repository and publication boundaries.

### SVG systems: direct documentation
- **My Drawing Library v2:** [docs/AGENTS.md](../../../docs/AGENTS.md), [docs/README.md](../../../docs/README.md), [library app](../../../docs/Library%20App%20v1.js), [catalogue](../../../docs/Library%20Catalogue%20v1.js), [Feedback catalogue](../../../docs/Feedback%20Catalogue%20v1.js), [SVG drawings](../../../docs/Drawings/) and [Feedback SVGs](../../../docs/Feedback/). Individual SVG files and catalogue records are committed source; browser-local edits are not publication.
- **Study Guide SVGs:** [Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [answer and question content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) and [static SVG resource authoring](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md). These have distinct storage and editing paths; library assets do not automatically synchronize to the Study Guide.
- **Triangles visuals:** [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md) and [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md).
- **Ma Tovu Teleprompter:** [live application](https://ma-tovu-teleprompter.victoriouslarch1.chatgpt.site/). Its revisioned SVG document/block editor is a separate live system; no verified GitHub source or renderer contract was located in this repository. Do not treat Drawing Library SVG files as teleprompter source or claim automatic synchronization. For edits, inspect the live teleprompter's document/block IDs and revisioned editing interface first.


### Educational design and workstream relationships

This section connects the educational visual systems to their source documentation, design conventions and current workstreams. Use task-relevant references.

#### Six-job workstream map

**Job 1 authoritative execution:** [19-item task checklist and completion rules](../Claude%20Jobs/CLAUDE%20Job%201.md) · [task outputs and completion register](../../../docs/Job%201%20Evidence%20v1.md) · [detailed procedure routing](CLAUDE%20Job%201%20Extended%20Context.md#current-task-to-procedure-routing). The active sequence is 1A Theory & Concepts, 1B People, 1C Feedback, 1D cross-family Pedagogy and 1E source/Study Guide alignment. Historical 1A.x headings in extended context are not current task IDs. Keep checked boxes and evidence; do not erase completed Job 1 items.

**Job 2 authoritative execution:** [20-task checklist](../Claude%20Jobs/CLAUDE%20Job%202.md#assignment-and-checklist) · [evidence and owner-decision register](../../../docs/Job%202%20Evidence%20v1.md) · [technical context and standards](CLAUDE%20Job%202%20Extended%20Context.md#current-task-routing-and-evidence). Current stages are 2A Combined People, 2B All Answers, 2C Standards, 2D Pedagogy/visual QA and 2E alignment/handoff. Earlier 2A.x references are legacy labels, not active task IDs.

**Job 3 authoritative execution:** [3-task integration checklist](../Claude%20Jobs/CLAUDE%20Job%203.md#active-checklist) · [revision-bound evidence](../../../docs/Job%203%20Evidence%20v1.md) · [technical context](CLAUDE%20Job%203%20Extended%20Context.md). Tasks: 3A variation-aware selection, 3B adaptive Companion width, 3C accepted-card updates. Job 2 owns composition approval; Job 5 owns shared interactive runtime.

**Job 4 execution:** [29-task Triangle checklist](../Claude%20Jobs/CLAUDE%20Job%204.md#start-here) · [transition/element/performance evidence](../../../docs/Job%204%20Evidence%20v1.md) · [extended choreography](CLAUDE%20Job%204%20Extended%20Context.md). Historical sampled transitions and transferred tasks require current verification; original 4F remains performance. Release publication is separate.

**Job 5 execution:** [nine-task Library/inspector checklist](../Claude%20Jobs/CLAUDE%20Job%205.md#active-checklist) · [source-linked evidence](../../../docs/Job%205%20Evidence%20v1.md) · [technical context](CLAUDE%20Job%205%20Extended%20Context.md). Job 4 owns production Triangle choreography; Job 5 owns Library adapter/previews/inspector; shared release owns publication.

**Job 6 execution:** [eight-task dinosaur anatomy checklist](../Claude%20Jobs/CLAUDE%20Job%206.md#active-checklist) · [scientific/editability evidence](../../../docs/Job%206%20Evidence%20v1.md) · [extended anatomy context](CLAUDE%20Job%206%20Extended%20Context.md). Historical 5J and original 6A details remain references; shared release owns publication.

**Current ownership:** [Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md) creates canonical educational cards; [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) composes teaching layouts; [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) integrates accepted visuals and adaptive layout into the Study Guide; [Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) improves production Triangle transitions; [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md) develops interactive library objects and inspection; [Job 6](../Claude%20Jobs/CLAUDE%20Job%206.md) develops dinosaur anatomy visuals. [Shared release](../CLAUDE%20Release.md) coordinates publication and verification.

| Job | Workstream | Detailed context |
|---|---|---|
| [Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md) | Educational content | [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) |
| [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) | Educational compositions | [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) |
| [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) | Study Guide integration, variation-aware selection, adaptive width and accepted-card refresh | [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) and [Job 3 extended context](CLAUDE%20Job%203%20Extended%20Context.md) |
| [Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) | Triangle experience | [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md) |
| [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md) | Interactive visual library | [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md) |
| [Job 6](../Claude%20Jobs/CLAUDE%20Job%206.md) | Dinosaur anatomy and catalogue | [Job 6 detailed context](CLAUDE%20Job%206%20Extended%20Context.md) |
| [Shared release](../CLAUDE%20Release.md) | Release and live verification | [Shared release process](../CLAUDE%20Release.md) |



#### Shared visual design authority

- [Study Guide Card Colour System v1.1.md](../../../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) — proposed colour guidance for People, Feedback, and Theory and Concepts cards, including border and bullet treatment, neutral and mixed-concept cases, and the stop-sign exception. Review the guidance with the owner; it does not authorise a blanket recolouring.

Consult only when the assigned task involves educational content or visual design:
- [Pedagogy Specification](../../../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md)
- [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)

The first six Study Guide questions are particularly important polished teaching examples. Preserve canonical art and established semantic colours.

#### Feedback card design decisions

Preserved in [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) under Feedback card design decisions.


### Related repository directory

Related repositories are listed for provenance and cross-project navigation. [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) and [ICC-System](https://github.com/thytabakman-jpg/ICC-System) are the primary repositories for Claude's educational-visual work. Consult other repositories when a specific task needs them.

#### [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools)

This is the public home of My Drawing Library, its canonical People and Feedback SVGs, catalogues, site code, and shared pedagogy tools. It directly owns Job 1 (canonical cards), the Drawing Library side of Job 3 (accepted-card integration), Job 2 (compositions), and the library side of Jobs 5 and 6. Its [CLAUDE.md](../../../CLAUDE.md) defines the current mission, execution sequence and navigation.

#### [ICC-System](https://github.com/thytabakman-jpg/ICC-System)

This private repository contains the combined Study Guide and Triangles project, with its active website source on the study-guide-source-recovery branch rather than main. Its Purple Book question bank, teaching presentations, and Triangle conventions provide important context for the relevant workstreams, especially mapping canonical cards to question-specific compositions. It is a separate source and publication boundary; Drawing Library changes do not automatically update the Study Guide.

#### [Reaserch](https://github.com/thytabakman-jpg/Reaserch)

This private repository preserves legacy research material and earlier system work as a historical reference collection. It may provide background for pedagogical or conceptual decisions in the relevant workstreams, but it is not the canonical Drawing Library or Study Guide source. Use it only if you request historical research or provenance.

#### [Research-System](https://github.com/thytabakman-jpg/Research-System)

This private repository is a newer research and project-knowledge architecture, with some migrated research authority and other migration work still open. It is indirectly relevant when a card or composition needs support from a separate research project, not for routine SVG authoring. Its current owner documents take precedence over historical copies when a task explicitly calls for research evidence.

#### [Take-2](https://github.com/thytabakman-jpg/Take-2)

This public repository is an experimental clean-room research operating kernel with controlled capability promotion. It is not an owner of People, Feedback, All Answers, or People by Question content, though its experimental methods may inform a separately assigned tooling task. Treat its experiments as optional background rather than required onboarding.

#### [Take-3](https://github.com/thytabakman-jpg/Take-3)

This public repository records a retired system experiment, with its historical collection also referenced from Reaserch. It has no direct operational role in the Drawing Library and Study Guide workstreams. Consult it only for an explicitly requested historical comparison.

#### [Take-4](https://github.com/thytabakman-jpg/Take-4)

This public repository records another retired system experiment, preserving its historical revision and provenance. It has no direct operational role in the current educational-visual workstreams. Its contents are optional historical evidence rather than current implementation guidance.

#### [Take-5](https://github.com/thytabakman-jpg/Take-5)

This public repository documents a working controller-stack lineage and its authority boundaries. It may be relevant to separately assigned automation or agent-workflow research, but it does not own the educational-visual workstreams. Do not treat its controller documentation as an instruction to execute tasks during onboarding.

#### [Local-File-Renamer](https://github.com/thytabakman-jpg/Local-File-Renamer)

This public repository contains a Windows utility for file naming, folder organisation, duplicate review, and recoverable filesystem operations. It may assist a separately assigned asset-naming or duplicate-cleanup task in the Drawing Library, but it does not define card content or teaching compositions. Using it is optional and never implied by the existence of SVG filenames.

#### [Limits-of-Justification](https://github.com/thytabakman-jpg/Limits-of-Justification)

This private repository contains a philosophical and formal research programme about justification, authority, truth, and related models. It is only indirectly relevant when a particular People card or educational composition draws on that research. It is not a source of Purple Book question identities or Drawing Library publishing rules.

#### [PaperForge](https://github.com/thytabakman-jpg/PaperForge)

This public repository develops a local desktop PDF editor with document-management improvements. It may be useful for a separately requested PDF preparation or source-document workflow, not for ordinary People or Feedback SVG editing. Its development status does not imply a ready integration with the Drawing Library.

#### [AI-Conversation-Exporter](https://github.com/thytabakman-jpg/AI-Conversation-Exporter)

This public repository maintains a local-first browser extension for exporting and transferring AI conversations. It may help preserve discussion context or handoffs when you explicitly request that workflow, but CLAUDE.md itself provides the shared project orientation for new chats. It is not required for either SVG job and must not be run automatically.


## Exceptions and Boundaries


### Current workstream and release boundary

The active job files govern current work: Job 1 individual educational source cards; Job 2 educational compositions; Job 3 Study Guide selection, adaptive layout and accepted-card integration; Job 4 production Triangle runtime and transitions; Job 5 interactive library and inspector; Job 6 dinosaur anatomical SVGs and catalogue. The shared release process owns source/live reconciliation, publication and live verification. Historical numbering in detailed contexts is provenance, not active ownership; retain the technical acceptance criteria and route each to its current owner.

**Owner shorthand:** “Dot, deploy the shared release process.” GitHub supplies an exact qualified release manifest; Dot performs only native ChatGPT Sites actions and live readback. Qualified subsets can deploy early. Follow the GitHub Actions execution rule above.



