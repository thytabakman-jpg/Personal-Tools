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
