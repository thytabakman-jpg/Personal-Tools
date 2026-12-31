# Visual Sites Architecture — Living Plan

**Status:** Plan approved for iterative execution; no implementation phase complete  
**Owner:** Repository owner  
**Last reviewed:** 2026-12-31  
**Canonical plan:** [Visual Sites Architecture Living Plan](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md)

> **How to use this document:** Read [the goal](#1-goal), then [the current phase](#3-active-phases), follow its linked source and release instructions, implement and verify, then [reassess and renumber](#4-review-and-renumber-protocol). The goal remains stable; the remaining plan is rewritten after each completed outcome. This document is the current work queue, not a permanent record of obsolete phases.

## Quick navigation

**Start here:** [Goal](#1-goal) · [Evidence and unresolved questions](#2-current-evidence-and-unresolved-questions) · [Active phases](#3-active-phases) · [Review and renumber protocol](#4-review-and-renumber-protocol) · [Completed outcomes](#5-completed-outcomes) · [Decisions and risks](#6-decisions-and-risks) · [Current status and next action](#7-current-status-and-next-action).

**Current work:** [Phase 1: publishing independence](#phase-1--remove-unrelated-librarygallery-publication-coupling). [All active phases](#3-active-phases) follow in execution order. This single current-phase link is updated whenever the plan is renumbered, avoiding a second phase index that goes stale.

**Navigation standard for every future edit:** Embed links *at the point of use*, not only in a references section. Link each phase to its canonical files, dependency/consumer, test or qualification instructions, deployment workflow, and live verification URL. Prefer repository-relative links for Personal-Tools files and full GitHub URLs for ICC-System. Distinguish editable source from generated output and historical evidence. When a phase closes, replace obsolete references and check that all links still resolve. A named file without a navigable link is a navigation defect unless no stable URL exists.

## 1. Goal

Make the three GitHub Pages visual experiences and the separately deployed Study Guide easy to maintain, navigate, update and publish, with **one canonical source for each kind of artwork** and no unnecessary cross-repository release coordination.

The public experiences retain distinct jobs:

| Experience | Responsibility |
| --- | --- |
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Primary 3D presentation, navigation, animation and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). |
| [Triangle Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Inspect, search, rotate and review the *same* 3D objects, not copies. |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | Inspect and manage educational SVG artwork for **all** learning guides, including Triangle Learn, Explore, Compare, Etymology, People and Feedback. |
| [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | Questions, learning-guide content, approved artwork integrations and learner data. |

The three GitHub Pages URLs are pages under **one Personal-Tools Pages deployment**, not three hosting services.

### Desired ownership

- **[Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools):** canonical educational SVGs, the Drawing Library, Triangle Object Gallery, and (subject to source/dependency audit) the canonical standalone 3D Triangle renderer, model and application.
- **[ICC-System](https://github.com/thytabakman-jpg/ICC-System):** Study Guide application, question/learning content, live editing and ChatGPT Sites deployment.
- **Cross-repository integration:** Build an explicit, reproducible, one-way *approved-artwork synchronization* from Personal-Tools to Study Guide, keyed by stable question/artwork/slot identities. First inspect the existing [Job 3 integration instructions](../Claude%20Jobs/CLAUDE%20Job%203.md), [question-card map](../../docs/Question%20Card%20Map%20v1.json) and [Study Guide companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md). Preserve unrelated Study Guide content and intentional live overrides. A source commit is not proof of live publication.
- **Old combined Triangle half:** it does **not** need to remain functional. Removing it is acceptable if the Study Guide itself, learner data and relevant learning-guide artwork remain intact. Keep a working link from the Study Guide to the standalone Triangle website.
- **[OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1):** retain standalone clean display, keyboard interaction and working published output.

**Decision boundary:** This plan authorises investigation and independently useful repairs; it does not predetermine a folder move. Verify the real dependency graph, previous migrations and expected reduction in release steps before moving canonical source. Never introduce a second canonical 3D artwork collection.

## 2. Current evidence and unresolved questions

Documentation-first sources:
- [Personal-Tools root README](../../README.md) and [CLAUDE.md](../../CLAUDE.md).
- [Drawing Library README](../../docs/README.md), [AGENTS.md](../../docs/AGENTS.md) and [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md).
- [Personal-Tools Knowledge Web](../Knowledge%20Web.md) and [shared release instructions](CLAUDE%20Release.md).
- [ICC-System Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md), [Triangle README and standalone release procedure](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [Study Guide deployment](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md).
- Actual code entry points: [Library site builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [Gallery template](../../docs/Triangle%20Gallery.template), [Pages workflow](../../.github/workflows/publish-drawing-library.yml).

Established from documentation/code inspection on 2026-12-31:
- Canonical Triangle runtime/model presently lives in [ICC-System Triangle resources](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle); its qualified `index.html`, `component.html`, `gallery.html` and `release.json` are exported into [Personal-Tools/docs/Triangles/](../../docs/Triangles/).
- The Gallery references the public Triangle component; it is **not** a second canonical 3D renderer.
- [Build Library Site.py](../../docs/Build%20Library%20Site.py) calls [Build Triangle Gallery.py](../../docs/Build%20Triangle%20Gallery.py). The latter checks the qualified Triangle receipt and artifact hashes, so an unrelated Gallery mismatch can block a Library build.
- The Library's educational SVGs live in canonical [docs/Drawings/](../../docs/Drawings/) and [docs/Feedback/](../../docs/Feedback/); `docs/Artwork/`, `docs/App/` and related compatibility trees are generated mirrors, not new editing authorities.
- The Study Guide lives in ICC-System and has a separate ChatGPT Sites publication and live-edit state. Its approved educational SVG integrations are not automatically updated when Library files change.
- Source documentation previously described some navigation changes as committed but **not yet live-verified**.

### Operational evidence found on 2026-12-31

**Evidence status:** Repository source and GitHub workflow metadata inspected; no scripts were executed locally and no browser/live publication was verified as part of this investigation. These findings narrow the work; they do not complete a phase.

| Finding | Operational evidence | Consequence for the plan |
| --- | --- | --- |
| Library-to-Gallery build coupling is confirmed | [Build Library Site.py](../../docs/Build%20Library%20Site.py) invokes [Build Triangle Gallery.py](../../docs/Build%20Triangle%20Gallery.py) unconditionally after staging and checking SVGs. | Phase 1 is a demonstrated build-boundary repair, not a hypothetical redesign. Preserve the existing qualified Gallery output when decoupling. |
| Gallery release checks are intentional | [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) verifies the public-data gate, source SHA, release hashes, template Git blob and public component URL. | Separate UI-only updates from renderer qualification; do not remove public-data or renderer integrity gates. |
| The Pages workflow publishes one combined artifact | [Publish Drawing Library](../../.github/workflows/publish-drawing-library.yml) builds the entire staged site, runs Jekyll, verifies static bytes, uploads and deploys. | Phase 1 needs a safe way to carry forward the last qualified Gallery; merely skipping its build could remove the page. |
| Artwork synchronization has an existing implementation | [link_library_sources.py](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) supports dry run, `--refresh`, `--feedback`, `--theory`, `--all` and `--write`. It links source identities and can refresh stored fallback artwork. | **Revise Phase 2 to validate, reconcile and extend this existing mechanism, not build a second synchronization system.** It edits Git source, not the live store. |
| Existing mapping is substantial | [Question Card Map v1.json](../../docs/Question%20Card%20Map%20v1.json) maps original question answer slots to Library file paths and includes theory/people collections; [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) already defines variation-aware selection and accepted-card propagation. | Reuse mappings and the Job 3 approval boundary. Investigate whether question/variation identity, live override and deployment cases are already implemented before adding code. |
| Existing integration verification is incomplete | [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) explicitly reports **0/3 verified**, with target publication unassessed; this is a lack of verification, not proof of absent code. | Phase 2 begins with a source-to-target audit and an actual readback test, not new architecture. |
| Triangle dependency mapping already exists | [Dependency inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md), [source-level findings](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_FINDINGS.md) and [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json) identify cross-module calls, shared globals and split physical ownership. | Phase 3 must reuse and validate this inventory. Moving one renderer file independently would be unsafe. |
| Hierarchy is dominated by canonical artwork | GitHub recursive tree for Personal-Tools `main` returned **6,629 tracked files** (not truncated), including **5,521** in `docs/Feedback/`, **768** in `docs/Drawings/`, and **4** in `docs/Triangles/`. These are tree-entry counts, not unique-artwork counts. | The hierarchy review must distinguish many canonical artwork files from genuine organisational duplication. Avoid mass migration based on file count. |
| Existing recent checks are not publication proof | [Drawing Library browser regression](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53043795963) and [live-asset verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53043796036) reported success on commit `f931bcf`; later [persistent execution](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53045225958) reported success for the plan-document commit. | These do not establish that the current plan revision or any architectural repair was published. Inspect the relevant Pages run and live output separately. |

**Architecture correction:** The original Phase 2 wording implied a new synchronization mechanism was needed. The real task is to **complete and verify the existing one**. Phase 3's proposed source move is still a hypothesis, not a validated improvement.

Still to verify before migration:
- Full, deep Personal-Tools hierarchy and file/import/build dependency inventory, including actual Git history and completed structural migrations.
- Exact ICC-System Triangle fixed-scaffold and runtime dependencies; which modules can move cleanly, and whether a move actually reduces complexity compared with a source-package approach.
- Exact coverage and correctness of the **existing** [Library linking script](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [question map](../../docs/Question%20Card%20Map%20v1.json), and native Study Guide target; verify approvals, variations, fallback and live overrides.
- Which Study Guide features still depend on Triangle code *other than the obsolete Triangle interface*.
- Current live revisions and Pages configuration, including OBS, navigation and Gallery behavior.
- Actual qualification commands and self-hosted/free execution route for each change.

## 3. Active phases

**Execution at a glance:** (1) make Library publishing independent; (2) make educational SVG synchronization reliable; (3) consolidate the 3D source only if the verified dependency audit supports it; (4) simplify Gallery and retire obsolete combined UI; (5) close out hierarchy and documentation. **Update relevant documentation during each phase**, not only in the final phase. Every phase has one concrete result, a test, a deployment boundary and a next-step review.

**Execution rule:** Each phase delivers a complete, independently useful improvement, is merged and published when relevant, and has objective verification. Do not mark a phase complete for documentation alone if it promises a code or live result. Do not leave a finished phase as an open PR. No paid or limited runner minutes without task-specific authorization.

### Phase 1 — Remove unrelated Library/Gallery publication coupling

**Status:** Not started. **Owner/source:** [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools). **Live checks:** [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) and [Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html).

**Outcome:** Educational SVG and Drawing Library updates can build and publish even when a Triangle Gallery release/template is independently invalid or pending, without silently publishing a broken Gallery.

**Work:** Trace the [Library site builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [Gallery presentation CSS](../../docs/Triangle%20Gallery%20Presentation.css), and [Pages workflow](../../.github/workflows/publish-drawing-library.yml); isolate Gallery generation/validation from Library-only changes while preserving the last qualified public Gallery or an explicit independently qualified Gallery release. Define failure boundaries and regression checks. Do not relax public-data checks for Triangle releases.

**Done when:** Demonstrate a Library-only change publishes independently; a bad Gallery candidate is rejected without blocking the unrelated Library release; verify actual live Library and existing Gallery behavior. Update the relevant existing build/publishing documentation.

### Phase 2 — Verify and complete approved educational-artwork synchronization

**Status:** Not started. **Owners:** [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) source → [ICC-System](https://github.com/thytabakman-jpg/ICC-System) consumer. **Live check:** [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/).

**Outcome:** The **existing** Library-to-Study-Guide linking/update mechanism reliably maps and updates approved educational artwork in the correct learning-guide slots, without creating a second editing authority.

**Work:** Start by dry-running and inspecting the existing [Library source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md). Inventory the [question-card map](../../docs/Question%20Card%20Map%20v1.json), [artwork index](../../docs/Artwork%20Index/README.md), [Job 3 integration instructions](../Claude%20Jobs/CLAUDE%20Job%203.md), [Study Guide source guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md), and [companion live-edit procedure](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) for current question maps, catalogue IDs, slot IDs, integration scripts and reconciliation. Reuse existing mappings and scripts. **Only add missing capabilities** for approval status, revision/hash, preview/diff, missing/conflict reporting, idempotency and separate deployment/live-readback. Distinguish SVG source updates from Study Guide-specific teaching text.

**Done when:** Demonstrate at least one real approved artwork change mapped, synchronized and verified in the Study Guide through its supported editing/deployment route; unchanged and conflicting entries remain safe. Document the exact operational command and rollback/reconciliation route.

### Phase 3 — Consolidate standalone Triangle source ownership

**Status:** Candidate migration, contingent on audit. **Current owner:** [ICC-System Triangle](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle). **Live checks:** [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1).

**Outcome:** Interactive Triangles and Object Gallery use one canonical 3D model/renderer under Personal-Tools, with a qualified public build that no longer needs manual ICC-System export.

**Work:** First complete the deep source/layout/import/history audit using [Personal-Tools hierarchy](../../README.md), [organised folders](../../docs/Organized%20Folders%20v1.md), [ICC-System Triangle source](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle), [fixed scaffold](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Deployment/src/triangle), and [standalone release instructions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md#standalone-release-procedure). Choose the smallest viable ownership move (candidate: `Projects/Triangles/` for editable source and `docs/Triangles/` for published output), but do not treat this path as preapproved. Preserve source ownership, no duplicate object definitions, all required public-data gates, keyboard/animation/OBS and stable URLs.

**Done when:** A canonical Personal-Tools edit produces a qualified, published standalone Triangle and matching Gallery renderer; both live views show the same revision and objects. No ICC-System Triangle export is needed for future releases.

### Phase 4 — Simplify the Gallery and retire obsolete combined Triangle runtime

**Status:** Not started. **Owners:** [Personal-Tools Gallery](../../docs/Triangle%20Gallery.template) and [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md). **Live checks:** [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/).

**Outcome:** Gallery-specific layout and navigation can evolve without forcing a 3D renderer rebuild when no renderer contract changed; Study Guide remains functional without its obsolete Triangle presentation half.

**Work:** Separate [Gallery presentation](../../docs/Triangle%20Gallery%20Presentation.css) and [template](../../docs/Triangle%20Gallery.template) from [renderer contracts](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md); verify Gallery↔Library↔Triangles navigation and mobile layout. Trace and remove only obsolete Study Guide Triangle UI/runtime dependencies; retain learning-guide SVG integration and a standalone Triangle link. Coordinate with current Study Guide live overrides and release procedures.

**Done when:** Independent Gallery UI changes qualify and publish; standalone Triangle and OBS remain functional; Study Guide launches directly in Study Guide mode, preserves learner data and artwork, and links to standalone Triangles. Verify both public destinations.

### Phase 5 — Documentation, hierarchy and release closure

**Status:** Not started. **Scope:** Final consistency audit, not the first time documentation gets updated.

**Outcome:** An AI or human starting in either repository can identify the canonical source, consumer, build, deployment and verification path without guessing.

**Work:** Update existing [root README](../../README.md), [CLAUDE](../../CLAUDE.md), [Drawing Library README](../../docs/README.md), [AGENTS](../../docs/AGENTS.md), [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md), [repository Knowledge Web](../Knowledge%20Web.md) and [ICC-System Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) instructions **in place**, rather than accumulating contradictory addenda. Remove obsolete references after verifying no consumers. Run deep hierarchy and AI-navigation checks; make only meaningful moves, preserving intentional historical and generated boundaries.

**Done when:** Documentation and code agree, links resolve, current release routes work, and live URLs plus source revisions are recorded. Verify navigation from both repositories' entry points to this plan and back to the applicable canonical source.

## 4. Review and renumber protocol

At the **end of every completed phase**, do all of the following in this same file. Treat this as a required release-closeout, not a separate preparatory phase:

1. Record the **actual outcome** (commit/PR, tested commands, deployment revision and live evidence) in **Completed outcomes**. Do not claim unverified deployment.
2. Reassess the **Goal** and **Desired ownership** against the new reality: what is fixed, what remains painful, and what changed?
3. Inspect the remaining dependencies and risks. **Delete, combine, split or reorder** future phases if that is more efficient. Do not keep stale preparatory work or duplicate an already completed repair.
4. Renumber **only the remaining active phases** from Phase 1. Update their independent completion criteria and immediate next action.
5. Update the **Last reviewed** date, **Current status**, and **Next action** below. Edit the relevant authoritative README/agent/release contracts when architecture or procedures change.
6. Complete Git integration and applicable publication/verification before reporting a phase as finished. A plan update alone does not complete a software phase.

## 5. Completed outcomes

**Log format:** Date · outcome in one sentence · [source commit or merged PR](https://github.com/thytabakman-jpg/Personal-Tools/commits/main/) · test evidence · deployed revision/live URL (or explicit reason publication is not applicable). Keep this log brief; link to detailed evidence instead of copying reports here.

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

**Current status:** Operational source evidence added: build coupling confirmed, existing artwork linker/mapping discovered, manifest/dependency inventory located, repository tree enumerated. No implementation phase complete; no new build, sync or live browser test executed.

**Next action:** [Phase 1](#phase-1--remove-unrelated-librarygallery-publication-coupling): inspect [Library builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) and [Pages workflow](../../.github/workflows/publish-drawing-library.yml); implement the smallest independent-publication repair; merge, publish and verify [Library](https://thytabakman-jpg.github.io/Personal-Tools/) and [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html). In parallel, compare [existing question mapping](../../docs/Question%20Card%20Map%20v1.json), [Library source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [Job 3 evidence](../../docs/Job%203%20Evidence%20v1.md) before proposing any new synchronization code.
