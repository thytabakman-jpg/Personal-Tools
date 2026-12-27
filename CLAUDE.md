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
