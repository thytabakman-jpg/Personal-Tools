# Repository architecture: top-down migration

**For agents entering through this document:** This is the proposed target structure and migration order, not a description of current paths. Use [the current root README](../README.md) for active navigation. Finish each directory level before designing or moving deeper descendants.

## Objective

Make the repository cleaner to browse and easier for AI agents to understand. Rebuild the structure rather than preserving legacy folders by default. Preserve useful functionality, source ownership, publishing behaviour, and verified consumers.

## Current root: inspected through two levels

- `Applications/`: Drawing Library, Exposure Therapy Workshop, Study Guide, Triangle Gallery, Triangles.
- `Tools/`: independent reasoning tools plus resource-monitor scripts.
- `Core/`: shared reasoning and execution modules.
- `Documentation/`: specifications, integration, execution, research, history, operations and agent jobs.
- `Tests/`: mostly reasoning-tool tests.
- `Maintenance/`: release, monitoring, GitHub operations and maintenance tests.
- `Benchmarks/`: Goal evaluation.
- `ICC/`: ICC implementation and specification.
- `Archive/`: retained history (two former `Historical Records/` files relocated and content-verified on this branch).
- `docs/`: GitHub Pages content, Drawing Library SVGs, Triangles output, and currently mixed editable scripts and documentation.
- `.github/`, `.claude/`: platform-specific automation and agent configuration.
- Root files: README, CLAUDE, gitignore, batch and private/public batch entry points.

## Proposed target root

```text
/
├── README.md
├── CLAUDE.md
├── .gitignore
├── Applications/        # user-facing applications
├── Reasoning/           # independently usable reasoning tools and shared foundations
├── Infrastructure/      # batch execution, repository maintenance, publication, automation
├── Research/            # OPTIONAL: independent cross-component research only
├── Archive/             # retained historical records, not active instructions
├── docs/                # GitHub Pages publication tree; keep URL compatibility
├── .github/             # GitHub configuration
└── .claude/             # agent configuration
```

Do not add a central Documentation or Tests folder by default. Documentation and tests belong beside the component they explain or verify. Repository-wide guidance can live at root only when its scope is genuinely global.

## Root category contracts

- **Applications/** owns user-facing products and their application-specific source, assets, tests and documentation. It does not own reusable reasoning tools merely because an application consumes them.
- **Reasoning/** owns independently callable reasoning tools, their specifications and tests, plus foundations used by those tools. ICC coordination belongs here only if its actual responsibility and consumers confirm that boundary. It does not own repository maintenance or generic publishing.
- **Infrastructure/** owns capabilities serving the repository as a whole: root batch entry points, cross-project automation, repository operations and publication coordination. An application-specific build or test stays with its application. Do not use Infrastructure as a misc folder.
- **Research/** is **provisional**, not a required directory. Create it only for active investigations with independent scope spanning multiple owners. Tool-specific evaluation belongs beside its tool; benchmarks with one owner stay with that owner.
- **Archive/** owns deliberately retained history without active operational authority. Prefer history alongside its owning component when it is directly useful there; do not move current specifications into Archive.
- **docs/** remains the GitHub Pages publication root. Current canonical editable SVGs inside it remain authoritative until a verified source migration.
- **.github/** and **.claude/** retain platform-defined configuration. Root README/CLAUDE/.gitignore remain minimal entry points.

### Ownership decision

Classify by **responsibility and consumer**, not file extension, old path or filename. First ask which component's behaviour the file implements; put implementation, local tests and documentation with that owner. If it serves multiple independent owners, establish a genuine shared interface and owner rather than copying it. If it operates on the repository itself, place it in Infrastructure. If it is independent cross-owner research, consider Research. If historical, archive only if retention is useful. Resolve unclear cases by tracing imports, callers and publication paths before moving.

## First-level ownership map

| Current root | Target root | Decision |
|---|---|---|
| Applications | Applications | Retain; inspect its children in the next pass |
| Tools, Core, ICC | Reasoning | Group by real tool/component ownership, not a blind bulk move |
| Maintenance, root batch files | Infrastructure | Trace imports, workflow paths and CLI callers before moving |
| Benchmarks and active research material | Owning tool or provisional Research | Research exists only for independently scoped cross-owner work |
| Historical Records and historical documentation | Archive | Two root historical records moved and verified; other historical material still requires ownership review |
| Documentation | Distributed to actual owners | Avoid a replacement catch-all documentation folder |
| Tests | Distributed to actual owners | Preserve cross-component integration tests under their real owner |
| docs | docs | GitHub Pages stays functional; source/output separation is a later dedicated migration |
| .github and .claude | Unchanged | Platform-defined directories |
| README, CLAUDE, gitignore | Root | Keep concise entry points and required configuration |

## Top-down execution rule

1. **Root:** inspect root and two levels down, classify every root entry, choose coherent top-level ownership, then move root-level responsibilities in verified slices. The root is complete when its visible categories, ownership boundaries and navigation are clean, and no active consumer relies on an unhandled old path.
2. **First child level:** inspect each new root category and two levels below it, decide its immediate children, then restructure only that level. Each category becomes independently navigable.
3. **Repeat:** move down one directory level at a time, using the same inspect-design-migrate-verify-clean cycle.
4. **Within files:** after directory ownership is clear, repair file-level organisation where it materially improves comprehension or maintainability.
5. **Final qualification:** verify source references, imports, Pages, tests, documentation and actual consumers, then grade architecture, pedagogy, AI navigation and internal organisation.

Each completed level is a useful stopping point. No bulk renaming for appearance alone, but visual cleanliness and predictable naming are explicit benefits. Avoid permanent compatibility scaffolding, extra workflows and paid runner minutes.

## Industry practice comparison and adopted distinctions

This target uses a grouped monorepo layout because the repository contains several applications and many independently usable reasoning capabilities. Nx documents flat and grouped layouts as conventions rather than universal requirements; the choice here is based on owner discovery, not adopting Nx itself.

- **Adopt:** group by independently owned product/capability and keep local tests and documentation with that owner. This applies to applications and reasoning tools alike. A tool-specific benchmark also belongs with its tool.
- **Adopt:** maintain explicit dependency direction: applications may consume public reasoning interfaces; shared foundations must not import their consumers; repository infrastructure may orchestrate but not become an alternate owner of application logic. Verify actual dependency edges before any move.
- **Adapt:** Python's `src/` packaging layout offers stronger import isolation but adds installation steps. Apply it only to components that are intentionally installable/importable packages, not every one-file tool or HTML application.
- **Adapt:** preserve `docs/` as the current GitHub Pages publication location. GitHub supports both branch-folder publishing and Actions deployment. A later source/output separation may improve cleanliness, but never break live paths or misclassify currently authored SVGs as disposable output.
- **Reject as automatic requirements:** Nx installation, a new workspace manager, generated folder scaffolds, global test gates, forced `src/` directories and mandatory `Research/`. They add operational burden without established benefit here.
- **Qualification:** a clean hierarchy improves discoverability as a design hypothesis. Measure real AI task retrieval before claiming proven navigation gains.

References:
- [Nx monorepo folder structure](https://nx.dev/docs/kb/folder-structure)
- [Nx module boundaries](https://nx.dev/docs/features/enforce-module-boundaries)
- [Python Packaging User Guide: src versus flat](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)
- [GitHub Pages publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Implemented root slice\n\nTwo files formerly in `Historical Records/` were copied to `Archive/`, compared byte-for-byte as UTF-8 content through GitHub, and then removed from their old locations. This is a real root-level consolidation; all other category moves remain proposed. The obsolete `Documentation/History/` tree was also relocated without content changes to `Archive/Documentation History/`. No runtime, Pages or import paths were changed by these historical-content slices. The rest of the root redesign remains unfinished.\n\n## Required safeguards

- Existing canonical Drawing Library SVGs under `docs/` are not disposable build output. Move them only after verifying a lossless source and publication path.
- Preserve published URLs, OBS, native Triangles geometry, Gallery and Study Guide boundaries.
- The private Study Guide authority stays in ICC-System.
- Before moving an importable Python module, trace imports, command entry points, CI workflows and direct script invocation.
- Verify every migration slice, then remove superseded locations rather than leaving duplicate authority.
- A proposed layout is not a completed migration. Record actual moves and publication separately.
