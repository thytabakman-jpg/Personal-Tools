# Job 2: Shared technical infrastructure

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md)

Job 2 owns technical selection, layout, shared renderer, identity, mapping, synchronisation and integration. Job 1B owns educational composition decisions, Job 4 owns production Triangle choreography, Job 5 owns Drawing Library features, and Job 6 owns release. Execute only assigned work and follow [CLAUDE.md](CLAUDE.md).

## Active checklist

- [ ] **2A. Variation-aware composition selection:** Map original questions and variations to the correct approved composition or reusable parts using stable answer identity. Handle reordered answers, missing assets and explicit fallback.
- [ ] **2B. Adaptive Learning Companion layout:** Give wide compositions sufficient room while retaining question readability, normal widths for ordinary tabs, responsive behaviour and tab switching.
- [ ] **2C. Shared interactive visual infrastructure:** Provide a shared renderer or thin versioned adapter, source identity, dependencies, synchronisation and compatibility for Job 5. Verify fidelity and update propagation without a second drifting runtime.

Detailed work, safeguards and acceptance tests are in [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md). Use existing verified static SVG infrastructure and do not repeat completed work unless a regression or changed contract requires it.

## Relevant links

- **SVG component reference:** [SVG Repair (private ChatGPT plugin)](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) is useful for source-level grouping and visual review when qualifying reusable SVG slots. Claude may not have access to the plugin; follow [Library instructions](docs/AGENTS.md) and preserve source references, transforms and definitions. This does not replace runtime integration tests.
- **Library source slots:** [Library app](docs/Library%20App%20v1.js), [Library guidance](docs/README.md), [card link and dependency tool](docs/Card%20Links%20v1.py), [reuse example](docs/Composition%20Templates/Reuse%20Example%20v1.svg) and [Library validator](docs/Check%20Library%20v1.py).
- **2A:** [question and answer data](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json), [question mappings](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/bookMappings.json), [content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) and [Companion rendering](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/scripts/39-modules-companion-development.js).
- **2B:** [Companion editing and layout contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) and [Study Guide source map](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md).
- **2C:** [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), [Triangle editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md) and [Job 5](CLAUDE%20Job%205.md).
- **Source boundary:** [Study Guide instructions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md); keep private question data and source out of the public repository.

## Completion and handoff

For each active task record the exact source and integration SHA, changes, mapping or interface contract, tests and limitations. Check actual rendering and preserve existing behaviour, safe conflict handling and recoverable fallback. Job 1B owns educational approval. Hand verified implementation to [Job 6](CLAUDE%20Job%206.md); publication and live verification are separate. No unauthorised GitHub-hosted runner minutes or publication.
