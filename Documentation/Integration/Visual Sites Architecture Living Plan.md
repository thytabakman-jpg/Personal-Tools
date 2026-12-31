# Visual Sites Architecture — Living Plan

**Status:** Active planning and investigation  
**Owner:** Repository owner  
**Last reviewed:** 2026-12-31  
**Canonical plan location:** `Personal-Tools/Documentation/Integration/Visual Sites Architecture Living Plan.md`

> This is a living execution plan, not a historical checklist. The goal and non-negotiable outcomes remain at the top. Completed work moves into a compact **Completed outcomes** log; the remaining phases are renumbered 1, 2, 3… after each review. Do not preserve obsolete phase numbers for their own sake.

## 1. Goal

Make the three GitHub Pages visual experiences and the separately deployed Study Guide easy to maintain, navigate, update and publish, with **one canonical source for each kind of artwork** and no unnecessary cross-repository release coordination.

The public experiences retain distinct jobs:

| Experience | Role | URL |
| --- | --- | --- |
| Interactive Triangles | Primary 3D presentation, navigation, animation and OBS display | https://thytabakman-jpg.github.io/Personal-Tools/Triangles/ |
| Triangle Object Gallery | Inspect, search, rotate and review the *same* 3D objects, not copies | https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html |
| My Drawing Library v2 | Inspect/manage educational SVG artwork for **all** learning guides, including Triangle Learn, Explore, Compare, Etymology, People and Feedback | https://thytabakman-jpg.github.io/Personal-Tools/ |
| Study Guide | Questions, learning-guide content, approved artwork integrations and learner data | https://tzvis-study-guide.victoriouslarch1.chatgpt.site/ |

The three GitHub Pages URLs are pages under **one Personal-Tools Pages deployment**, not three hosting services.

### Desired ownership

- **Personal-Tools:** canonical educational SVGs, the Drawing Library, Triangle Object Gallery, and (subject to source/dependency audit) the canonical standalone 3D Triangle renderer, model and application.
- **ICC-System:** Study Guide application, question/learning content, live editing and ChatGPT Sites deployment.
- **Cross-repository integration:** an explicit, reproducible, one-way *approved-artwork synchronization* from Personal-Tools to Study Guide, keyed by stable question/artwork/slot identities. It must preserve unrelated Study Guide content and intentional live overrides. A source commit is not proof of live publication.
- **Old combined Triangle half:** it does **not** need to remain functional. Removing it is acceptable if the Study Guide itself, learner data and relevant learning-guide artwork remain intact. Keep a working link from the Study Guide to the standalone Triangle website.
- **OBS:** retain standalone clean display, keyboard interaction and working published output.

**No migration is authorised merely by this plan.** Verify the real dependency graph and existing completed migrations before moving source. Never introduce a second canonical 3D artwork collection.

## 2. Current evidence and unresolved questions

Documentation-first sources:
- [Personal-Tools root README](../../README.md) and [CLAUDE.md](../../CLAUDE.md).
- [Drawing Library README](../../docs/README.md), [AGENTS.md](../../docs/AGENTS.md) and [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md).
- [Personal-Tools Knowledge Web](../Knowledge%20Web.md) and [shared release instructions](CLAUDE%20Release.md).
- [ICC-System Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md), [Triangle README and standalone release procedure](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [Study Guide deployment](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md).
- Actual code entry points: [Library site builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [Gallery template](../../docs/Triangle%20Gallery.template), [Pages workflow](../../.github/workflows/publish-drawing-library.yml).

Established from documentation/code inspection on 2026-12-31:
- Canonical Triangle runtime/model presently lives in ICC-System; its qualified `index.html`, `component.html`, `gallery.html` and `release.json` are exported into `Personal-Tools/docs/Triangles/`.
- The Gallery references the public Triangle component; it is **not** a second canonical 3D renderer.
- `Build Library Site.py` calls `Build Triangle Gallery.py`. The latter checks the qualified Triangle receipt and artifact hashes, so an unrelated Gallery mismatch can block a Library build.
- The Library's educational SVGs live in canonical `docs/Drawings/` and `docs/Feedback/`; `docs/Artwork/`, `docs/App/` and related compatibility trees are generated mirrors, not new editing authorities.
- The Study Guide lives in ICC-System and has a separate ChatGPT Sites publication and live-edit state. Its approved educational SVG integrations are not automatically updated when Library files change.
- Source documentation previously described some navigation changes as committed but **not yet live-verified**.

Still to verify before migration:
- Full, deep Personal-Tools hierarchy and file/import/build dependency inventory, including actual Git history and completed structural migrations.
- Exact ICC-System Triangle fixed-scaffold and runtime dependencies; which modules can move cleanly, and whether a move actually reduces complexity compared with a source-package approach.
- Existing artwork/question/learning-guide mapping data and synchronization tools; whether they already solve part of the requested integration.
- Which Study Guide features still depend on Triangle code *other than the obsolete Triangle interface*.
- Current live revisions and Pages configuration, including OBS, navigation and Gallery behavior.
- Actual qualification commands and self-hosted/free execution route for each change.

## 3. Active phases

**Execution rule:** Each phase delivers a complete, independently useful improvement, is merged and published when relevant, and has objective verification. Do not mark a phase complete for documentation alone if it promises a code or live result. Do not leave a finished phase as an open PR. No paid or limited runner minutes without task-specific authorization.

### Phase 1 — Remove unrelated Library/Gallery publication coupling

**Outcome:** Educational SVG and Drawing Library updates can build and publish even when a Triangle Gallery release/template is independently invalid or pending, without silently publishing a broken Gallery.

**Work:** Trace current site builder and workflow; isolate Gallery generation/validation from Library-only changes while preserving the last qualified public Gallery or an explicit independently qualified Gallery release. Define failure boundaries and regression checks. Do not relax public-data checks for Triangle releases.

**Done when:** Demonstrate a Library-only change publishes independently; a bad Gallery candidate is rejected without blocking the unrelated Library release; verify actual live Library and existing Gallery behavior. Update the relevant existing build/publishing documentation.

### Phase 2 — Establish approved educational-artwork synchronization

**Outcome:** A repeatable mapping and synchronization process updates the correct Study Guide learning-guide slots from approved Personal-Tools artwork, without creating a second editing authority.

**Work:** Inventory current question maps, catalogue IDs, slot IDs, existing Job 3/Study Guide integration scripts and live-edit reconciliation. Reuse existing mappings. Define manifest or script inputs, approval status, revision/hash, preview/diff, missing/conflict reporting, idempotency, and separate deployment/live-readback. Distinguish SVG source updates from Study Guide-specific teaching text.

**Done when:** Demonstrate at least one real approved artwork change mapped, synchronized and verified in the Study Guide through its supported editing/deployment route; unchanged and conflicting entries remain safe. Document the exact operational command and rollback/reconciliation route.

### Phase 3 — Consolidate standalone Triangle source ownership

**Outcome:** Interactive Triangles and Object Gallery use one canonical 3D model/renderer under Personal-Tools, with a qualified public build that no longer needs manual ICC-System export.

**Work:** First complete the deep source/layout/import/history audit. Choose the smallest viable ownership move (candidate: `Projects/Triangles/` for editable source and `docs/Triangles/` for published output), but do not treat this path as preapproved. Preserve source ownership, no duplicate object definitions, all required public-data gates, keyboard/animation/OBS and stable URLs.

**Done when:** A canonical Personal-Tools edit produces a qualified, published standalone Triangle and matching Gallery renderer; both live views show the same revision and objects. No ICC-System Triangle export is needed for future releases.

### Phase 4 — Simplify the Gallery and retire obsolete combined Triangle runtime

**Outcome:** Gallery-specific layout and navigation can evolve without forcing a 3D renderer rebuild when no renderer contract changed; Study Guide remains functional without its obsolete Triangle presentation half.

**Work:** Separate Gallery presentation from renderer contracts; verify Gallery↔Library↔Triangles navigation and mobile layout. Trace and remove only obsolete Study Guide Triangle UI/runtime dependencies; retain learning-guide SVG integration and a standalone Triangle link. Coordinate with current Study Guide live overrides and release procedures.

**Done when:** Independent Gallery UI changes qualify and publish; standalone Triangle and OBS remain functional; Study Guide launches directly in Study Guide mode, preserves learner data and artwork, and links to standalone Triangles. Verify both public destinations.

### Phase 5 — Documentation, hierarchy and release closure

**Outcome:** An AI or human starting in either repository can identify the canonical source, consumer, build, deployment and verification path without guessing.

**Work:** Update existing root and local README/AGENTS/CLAUDE/Knowledge Web instructions **in place**, rather than accumulating contradictory addenda. Remove obsolete references after verifying no consumers. Run deep hierarchy and AI-navigation checks; make only meaningful moves, preserving intentional historical and generated boundaries.

**Done when:** Documentation and code agree, links resolve, current release routes work, and live URLs plus source revisions are recorded.

## 4. Review and renumber protocol

At the **end of every completed phase**, do all of the following in this same file:

1. Record the **actual outcome** (commit/PR, tested commands, deployment revision and live evidence) in **Completed outcomes**. Do not claim unverified deployment.
2. Reassess the **Goal** and **Desired ownership** against the new reality: what is fixed, what remains painful, and what changed?
3. Inspect the remaining dependencies and risks. **Delete, combine, split or reorder** future phases if that is more efficient. Do not keep stale preparatory work or duplicate an already completed repair.
4. Renumber **only the remaining active phases** from Phase 1. Update their independent completion criteria and immediate next action.
5. Update the **Last reviewed** date, **Current status**, and **Next action** below. Edit the relevant authoritative README/agent/release contracts when architecture or procedures change.
6. Complete Git integration and applicable publication/verification before reporting a phase as finished. A plan update alone does not complete a software phase.

## 5. Completed outcomes

_No implementation phases completed under this living plan yet. Documentation/code reconnaissance and this plan are preparatory evidence, not a deployed repair._

## 6. Decisions and risks

| Item | Current position |
| --- | --- |
| Four experiences | Retain all four, with three GitHub Pages routes and one separate Study Guide site. |
| One 3D source | Required. Gallery must view the same renderer/objects as Interactive Triangles. |
| Educational SVG source | Personal-Tools is authoritative across learning guides. |
| Study Guide sync | Required; approved and traceable, not uncontrolled live mirroring. |
| Old combined Triangle half | May be retired; preserving its behavior is **not** a release gate. |
| Study Guide learner data | Preserve. Do not overwrite unrelated live edits. |
| Source migration | Candidate direction, not yet proven by deep dependency audit. |
| Compute | Use authorised local/self-hosted or free resources; no paid/limited minutes. |
| Existing migrations | Build on verified completed work; no speculative duplicate cleanup. |

## 7. Current status and next action

**Current status:** Plan established; implementation not started.

**Next action:** Execute Phase 1, starting with a targeted dependency and workflow audit, then implement, merge, publish and verify the smallest safe decoupling repair. In parallel, collect existing artwork synchronization mappings for Phase 2 without creating a second mapping authority.
