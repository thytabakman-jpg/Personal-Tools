# Repository target architecture

**For agents entering through this document:** This is the target directory and ownership design for future structural migrations. It is not a claim that paths have already moved. Use the [current root router](../README.md) to operate on the repository as it exists today.

## Goal

Make the repository visually clean, predictable for AI navigation, and structurally coherent. Preserve useful capabilities, not accidental file locations. Every migration slice must yield a usable, independently beneficial improvement and remove superseded paths when safe.

## Target root

```text
/
├── README.md                 # concise human/AI entry and task router
├── AGENTS.md                 # agent-specific repository conventions, only if needed
├── apps/                     # independently usable applications
│   ├── drawing-library/
│   ├── triangles/
│   ├── triangle-gallery/
│   ├── exposure-workshop/
│   └── study-guide-public/   # public-safe subset; private authority remains ICC-System
├── packages/                 # reusable, independently owned code only
│   ├── reasoning/            # current Core and Tools, organised by actual API boundaries
│   └── shared/               # only genuinely multi-consumer modules
├── scripts/                  # build, batch, release, and maintenance commands
├── tests/                    # cross-package and repository-level tests
├── docs/                     # GitHub Pages output and required site assets only
├── documentation/            # current specifications, operations, architecture, guides
├── archive/                   # explicitly retained historical evidence, not active authority
├── .github/                  # CI, automation, issue/PR configuration
└── .claude/                  # agent-specific configuration where still required
```

This is a logical target, not an instruction to rename every directory immediately. Root-level batch files move under scripts only after callers are traced. Existing published URLs and the Pages source directory remain stable unless a migration explicitly provides compatibility.

## Application layout

Use consistent *roles*, not empty placeholder directories:

```text
apps/<application>/
├── README.md                 # scope, owner, entry points, consumers, verification
├── src/                      # editable application implementation
├── assets/                   # authored static assets where applicable
├── tests/                    # application-specific tests
└── documentation/            # application-specific operational/semantic references
```

An application may omit any role it does not need. Do not create wrappers around one-file applications merely to satisfy a template. Preserve existing native camera, Canvas, OBS, Gallery, and Study Guide contracts during migration.

## Ownership rules

1. One canonical editable owner for each behaviour, artefact, and semantic model.
2. Published output under `docs/` is treated as output by default; where it currently contains canonical editable content (notably Drawing Library SVGs), first establish a lossless source migration and verified publisher before changing ownership.
3. Application-specific logic stays with the application. Move code into packages only when multiple real consumers justify shared ownership.
4. Scripts orchestrate or maintain; they do not become alternate implementations of application logic.
5. Tests live beside the owner for local behaviour or in tests/ for cross-boundary contracts.
6. Current instructions live in documentation or owner READMEs. Historical evidence lives in archive and cannot override current source.
7. README links use stable repository-relative paths and direct readers to the authoritative implementation.
8. Name new paths in lowercase kebab-case. Do not bulk-rename identifiers, published asset names, or URLs merely for cosmetic uniformity.
9. Keep directory depth tied to actual conceptual boundaries. Avoid catch-all misc, helpers, legacy, and v2 folders as permanent architecture.
10. Delete superseded structure only after consumers, references, and deployment are verified; do not maintain permanent duplicate trees.

## Migration sequence and independent benefits

1. **Root clarity:** remove loose root commands into an owned scripts location, retain working entry points until verified, and simplify root navigation. Benefit: immediate AI orientation.
2. **Application ownership:** migrate one application at a time into consistent source/assets/tests/docs roles; begin with a small application before Drawing Library or Triangles. Benefit: each completed application becomes independently navigable.
3. **Shared code boundaries:** separate reasoning tools from true reusable libraries; eliminate duplicate ownership. Benefit: imports and responsibilities become clearer.
4. **Source/publication boundary:** separate canonical editable Drawing Library material from published output without losing any SVG, asset URL, or gallery behaviour. Benefit: reliable editing and publication.
5. **Tests and scripts:** co-locate owner tests and centralise genuine cross-cutting tooling, removing obsolete duplicates. Benefit: predictable verification.
6. **Documentation:** align operations, specifications, READMEs and links with actual final paths; remove stale navigation. Benefit: direct AI discovery.
7. **Legacy cleanup:** remove replaced files, aliases and unused adapters after proving they have no active consumers. Benefit: real reduction in clutter.
8. **Final qualification:** evaluate every directory level and key file for architecture, pedagogy, AI navigation and internal organisation. Benefit: evidence-based final architecture grade.

Each slice ends with working consumers and no new unnecessary workflow gates. No paid runners; use existing self-hosted verification where execution is needed.

## Migration safeguards

- Never infer that a `docs/` file is disposable merely because it sits in the published tree.
- Do not relocate the private Study Guide source from ICC-System into this public repository.
- Keep GitHub Pages, Triangle Gallery, OBS and the standalone Triangles camera working.
- Do not redesign the visual 3D language as a side effect of structural work.
- Keep the existing relationship-identity pilot separate from directory migration until its integration is verified.
- A phase is complete only when its promised improvement is visible in the actual tree, not when a proposal exists.

## Current evidence and unresolved decisions

The complete main-branch Git tree returned 6,846 entries without truncation. It contains five application directories, seven loose root files, and 6,386 files under `docs/`. `docs/Feedback/` and `docs/Drawings/` account for most of the published tree. Existing root and documentation READMEs distinguish canonical Triangles source from published output and private Study Guide authority.

Before moving Drawing Library sources, trace all site build and catalogue consumers. Before merging Core and Tools into packages/reasoning, inspect imports and execution contracts. The target names are provisional until these specific consumer checks pass; the responsibility boundaries above are the architectural standard.
