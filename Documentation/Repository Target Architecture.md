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
- `Historical Records/`: retained history.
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
├── Research/            # active evaluation, experiments and benchmarks
├── Archive/             # retained historical records, not active instructions
├── docs/                # GitHub Pages publication tree; keep URL compatibility
├── .github/             # GitHub configuration
└── .claude/             # agent configuration
```

Do not add a central Documentation or Tests folder by default. Documentation and tests belong beside the component they explain or verify. Repository-wide guidance can live at root only when its scope is genuinely global.

## First-level ownership map

| Current root | Target root | Decision |
|---|---|---|
| Applications | Applications | Retain; inspect its children in the next pass |
| Tools, Core, ICC | Reasoning | Group by real tool/component ownership, not a blind bulk move |
| Maintenance, root batch files | Infrastructure | Trace imports, workflow paths and CLI callers before moving |
| Benchmarks and active research material | Research | Distinguish experiments from operational qualification |
| Historical Records and historical documentation | Archive | Keep only history with continuing value |
| Documentation | Distributed to actual owners | Avoid a replacement catch-all documentation folder |
| Tests | Distributed to actual owners | Preserve cross-component integration tests under their real owner |
| docs | docs | GitHub Pages stays functional; source/output separation is a later dedicated migration |
| .github and .claude | Unchanged | Platform-defined directories |
| README, CLAUDE, gitignore | Root | Keep concise entry points and required configuration |

## Top-down execution rule

1. **Root:** inspect root and two levels down, classify every root entry, choose coherent top-level ownership, then move root-level responsibilities in verified slices. The root is complete when its visible categories and navigation are clean.
2. **First child level:** inspect each new root category and two levels below it, decide its immediate children, then restructure only that level. Each category becomes independently navigable.
3. **Repeat:** move down one directory level at a time, using the same inspect-design-migrate-verify-clean cycle.
4. **Within files:** after directory ownership is clear, repair file-level organisation where it materially improves comprehension or maintainability.
5. **Final qualification:** verify source references, imports, Pages, tests, documentation and actual consumers, then grade architecture, pedagogy, AI navigation and internal organisation.

Each completed level is a useful stopping point. No bulk renaming for appearance alone, but visual cleanliness and predictable naming are explicit benefits. Avoid permanent compatibility scaffolding, extra workflows and paid runner minutes.

## Required safeguards

- Existing canonical Drawing Library SVGs under `docs/` are not disposable build output. Move them only after verifying a lossless source and publication path.
- Preserve published URLs, OBS, native Triangles geometry, Gallery and Study Guide boundaries.
- The private Study Guide authority stays in ICC-System.
- Before moving an importable Python module, trace imports, command entry points, CI workflows and direct script invocation.
- Verify every migration slice, then remove superseded locations rather than leaving duplicate authority.
- A proposed layout is not a completed migration. Record actual moves and publication separately.
