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

### Documentation-first traversal: entry point to operational owners (2026-12-31)

This pass followed the repository's [root README](../../README.md) → [root agent guide](../../CLAUDE.md) → [Drawing Library README](../../docs/README.md) and [Drawing Library AGENTS](../../docs/AGENTS.md) → [Drawing Library structure](../../docs/Drawing%20Library%20Structure%20v1.md), [organized folder guide](../../docs/Organized%20Folders%20v1.md), [Personal Tools Knowledge Web](../Knowledge%20Web.md), [Drawing Library dependency audit](../Drawing%20Library%20Dependency%20Audit%20v1.0.md) and [shared release guide](CLAUDE%20Release.md). Cross-repository paths were followed through [ICC-System Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md), [agent contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md), [deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) and the specific source/release tools linked below. This is a **documentation and source-code traversal**, not a completed live verification or exhaustive runtime test.

#### Phase 1: more precise failure boundary

- [Build Library Site.py](../../docs/Build%20Library%20Site.py) first stages canonical files, regenerates the organized public mirror paths using [Sync Library v1.py](../../docs/Sync%20Library%20v1.py) and [Sync Artwork v1.py](../../docs/Sync%20Artwork%20v1.py), refreshes indexes using [Prepare Library v1.py](../../docs/Prepare%20Library%20v1.py), then unconditionally calls [Build Triangle Gallery.py](../../docs/Build%20Triangle%20Gallery.py). The independent artwork checks happen **before** the Gallery failure point.
- The [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) reads the existing qualified `docs/Triangles/release.json` and `gallery.html`, checks SHA-256 and the pinned Gallery template Git blob, then injects a CSS link and navigation links into the public Gallery page. It does **not** create a second 3D renderer. A template edit can therefore block an unrelated Library release even when the qualified 3D component has not changed.
- The [Pages workflow](../../.github/workflows/publish-drawing-library.yml) publishes **one complete staged artifact**, not separate sites. Preserve the last valid Gallery file and `docs/Triangles/` URLs when isolating failures. A new Gallery candidate must still pass its [ICC-System public export gate](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_public_export.py) and [release qualification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_library_release.py).
- **Narrow implementation target:** make Library-only publishing independent of *new* Gallery qualification while carrying forward the last qualified Gallery, and continue to reject any altered/unqualified renderer bytes. Add a negative test for invalid template or receipt and a positive Library-only staging test. Do not merely catch all exceptions or silently publish a missing Gallery.

#### Phase 2: distinct artwork paths and live-state precedence

- [link_library_sources.py](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) already distinguishes stored fallback SVGs from linked Library sources; its `--feedback` mode writes original-question defaults, `--theory` adds Theory & Concepts, and `--all` imports the [question card map](../../docs/Question%20Card%20Map%20v1.json). `--refresh` updates fallback copies; **without `--write` it is a dry run**. It edits canonical Git files, **not live storage**.
- The [content editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md#fixed-opener-feedback-svg-source-and-activation) states that the bundled defaults already cover **120 original questions**; other originals can reference Library card paths. This is a documented source-level claim, **not a fresh completeness or live-render audit**. The same contract states live `rich_answer` overrides and canonical defaults have different update paths.
- [Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) identifies `Resources/shared/data/companion-tabs.json` as the canonical default/override record and requires exact live revision readback plus Git reconciliation after an activated edit. **A synchronized Git fallback must never silently override an existing accepted live edit.**
- The [Job 3 checklist](../Claude%20Jobs/CLAUDE%20Job%203.md) separates 3A original/variation identity, 3B wide-layout legibility, and 3C accepted-asset propagation. [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) reports all three still unverified. Phase 2 must test each applicable path rather than declaring synchronization complete after a file copy.
- **Narrow implementation target:** dry-run the existing linker on pinned source trees; inventory missing/ambiguous IDs and accepted sources; verify an original and a variation plus conflict/no-op behaviour; use the [Study Guide publication/editing route](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md#routine-refresh-fast-path) only for the change type actually required.

#### Phase 3: source ownership is an intentional split, not accidental duplication

- [Triangle source README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md#start-here) explicitly assigns protected scaffold/manifest/bootstrap to `Deployment/src/triangle/` and admitted model, visuals, runtime, education, styles and markup to `Resources/triangle/`. [source_layout.py](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py) resolves logical manifest paths to **one** physical owner and rejects duplicates. Do **not** interpret the two roots as a duplication defect.
- [Manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json) includes model, runtime, education, map and protected bootstrap in a fixed load order. The [dependency findings](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_FINDINGS.md) show reciprocal geometry/semantic-geometry calls, shared state and map dependencies. The [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) explicitly says its scanner is lexical and **has not yet been fully qualified**.
- The [standalone release procedure](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md#standalone-release-procedure) already builds a public component and standalone page **without the combined Study Guide build or ChatGPT Sites publisher**, and applies public-data and native browser checks. The [release qualifier](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_library_release.py) pins exact generated bytes and the reviewed Gallery template.
- **Architecture reassessment:** A source move to Personal-Tools is **not currently justified by a proven defect**. The user-facing goal of independence from ChatGPT Sites is already represented in the documented standalone export path. First measure actual ICC-System coupling, export friction and duplicate editing authorities. Keep the existing split if it already satisfies one-source/one-renderer and independent publication more safely than relocation. Do not move `Projects/Triangles/` simply to match a proposed folder diagram.

#### Phase 4: retire only after tracing the actual Study Guide consumers

- [Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) and [deployment guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) still document a combined website and live editor/override contracts. The obsolete embedded Triangle UI is not equivalent to the [shared Companion records](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/shared/data/README.md) or to the question/answer renderer. Preserve both content families, learner state and rollback.
- [Standalone public-export audit](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_public_export.py) explicitly rejects Study Guide/host/editor markers from the public standalone bundle. **This is already a separation boundary**; avoid reversing it during cleanup.
- **Narrow implementation target:** inspect current combined host and route references, then remove only obsolete embedded Triangle entry/navigation/runtime pieces with verified non-use. The existing standalone link is the destination. Preserve the Study Guide opening mode, learning-guide content, direct editor and current live overrides. A broken old Triangle UI is acceptable; a broken Study Guide is not.

#### Phase 5: hierarchy and documentation are part of every phase

- [Drawing Library structure](../../docs/Drawing%20Library%20Structure%20v1.md), [organized folders](../../docs/Organized%20Folders%20v1.md), [Sync Library](../../docs/Sync%20Library%20v1.py) and [Sync Artwork](../../docs/Sync%20Artwork%20v1.py) establish **canonical `docs/` originals and generated URL-compatible mirrors**. These are purposeful publication aliases, not multiple editable sources. Preserve URL parity and content hashes through structural work.
- [Personal Tools Knowledge Web](../Knowledge%20Web.md) governs the **tools** subsystem, while [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md) governs educational artwork and its consumers. Both are navigation indexes, not substitute implementation authorities. Avoid collapsing them into one enormous index.
- [Root README](../../README.md) explicitly requires source edits, consumer repair, tests, `main` integration, relevant publication, live verification and direct documentation repair for a complete structural change. [Study Guide AGENTS](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md) likewise separates committed, qualified, stored, rendered, reconciled and published states.
- **Narrow implementation target:** only move a folder after identifying a concrete navigation/ownership failure and tracing every consumer. Fix the authoritative README/AGENTS text **in place** as each repair lands. Phase 5 closes remaining proven hierarchy defects and verifies cross-site navigation; it is not a reason to defer documentation until the end.

#### Evidence still missing before execution claims

1. An actual staged Library build and a deliberately invalid Gallery candidate test, with a safe retained-Gallery strategy.
2. A pinned dry-run of the existing Library linker, source-to-target ID matrix, and observed Study Guide readback for accepted, conflicting and unchanged assets.
3. A complete, qualified Triangle dependency/export test and measured justification for any ownership relocation.
4. Actual live host/consumer inspection before removing the embedded Triangle UI.
5. Verified current Pages deployment and Study Guide release, with exact source SHAs and observed behaviour. Recent green checks do not substitute for those observations.

### Two-repository full-depth tree sweep: additional findings (2026-12-31)

**Inventory method and limits:** Read the complete, untruncated GitHub `main` recursive tree for [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) (commit `f9b46fe2d8a7be402a2e9f0bb1844019da89ec39`, **6,629 files / 44 directory entries, maximum file depth 5**) and [ICC-System](https://github.com/thytabakman-jpg/ICC-System/tree/main) (commit `114ad049d254aa77dbd428f05d4101242213911d`, **453 files / 67 directory entries, maximum file depth 8**). Every tracked **path** was included in the tree inventories. Source contents were read selectively for relevant implementation, tests, documentation and workflows; **not every one of the 7,082 file bodies was opened or semantically reviewed**. No local checkout, test run or live browser audit was performed. This distinction is essential when reporting audit completeness.

**Missed evidence found by searching the entire hierarchy:**

| Phase | Previously missed file or operational route | Why it matters / required next check |
| --- | --- | --- |
| 1 | [Verify Library layout](../../.github/workflows/verify-library-layout.yml), [canonical sources](../../.github/workflows/verify-library-sources.yml), [artwork mirror](../../.github/workflows/verify-artwork-mirror.yml) | **Three existing workflows independently call the combined `Build Library Site.py`**, so the Gallery dependency affects not just publishing but source, mirror and layout verification. Phase 1 must update and test every affected consumer of the builder; a single workflow change is insufficient. |
| 1 | [Live-asset verification](../../.github/workflows/verify-library-live.yml) | On successful Pages publication this workflow rebuilds the staged site at the exact triggering SHA, then compares live index, representative artwork, scripts and Triangle release bytes. A decoupled build must retain reproducibility at that SHA and verify Gallery preservation, not simply skip it. |
| 1 and 3 | [ICC standalone release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) | The Windows self-hosted qualification downloads **a specific Personal-Tools Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`**, while [Personal-Tools Gallery builder](../../docs/Build%20Triangle%20Gallery.py) requires the **current** template blob to match the qualified receipt. This is a concrete **cross-repository revision pin**, and a plausible reason Gallery UI edits can block subsequent unrelated Library builds. Check whether the pinned blob matches the current template before calling it a regression. Never silently remove the qualification pin. |
| 2 | [Study Guide Library Link v1.py](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) | Existing **read-only Chromium cross-origin test** checks that the Study Guide can fetch a real published Library SVG and that `sgNativeSvgFrame` replaces a stored fallback with the current artwork. Reuse this for Phase 2 verification; it is **not** proof of accepted-card mapping, correct question/variation placement or override preservation. |
| 2 and 4 | [Education data inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) | Existing read-only JSON schema/consumer candidate inventory with source hashes. Its token hits are not a proven dependency graph, but it can narrow the affected teaching/Companion stores before editing. |
| 3 | [Source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py) | Already checks admitted resources, logical manifest resolution, traversal rejection, missing owners and the intended source split. This is the regression gate for any source migration; do not reinvent it. |
| 3 and 4 | [Triangle Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) | Exercises actual review-gallery source at desktop/mobile widths, contextual presentation, phase changes and controls. Reuse it before changing the renderer or retiring an embedded consumer. |
| 5 | [Documentation checker](../../Maintenance/Check%20Drawing%20Library%20Docs%20v1.py) and [documentation workflow](../../.github/workflows/verify-library-docs.yml) | Existing check enforces canonical folder and instruction links across root/agent/job documents. Phase-specific README edits must preserve these contracts; add only genuinely missing link/navigation assertions. |
| Outside this project | [Personal Tools ZIP Library release helper](../../Maintenance/library_release.py) and [its tests](../../Maintenance/test_library_release.py) | This is a separate **ChatGPT file-Library ZIP publication decision helper**, not the GitHub Pages Gallery release system. Do **not** conflate it with Phase 1 or migrate it as part of visual-sites architecture. |
| Outside this project | [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) | Maintains a private-registry-based repository navigation directory. It is not an artwork synchronization pipeline and is not an authority to edit public Library files. |

**Additional architectural consequence:** Phase 1 must include a test matrix across the **Library builder, four consumer workflows (publishing, source verification, layout verification, mirror verification), and live-asset verification**, plus the ICC pinned-template producer. The source-move hypothesis in Phase 3 remains unproven; the pinned template handoff may be a much smaller and more useful repair than relocating renderer source.

**Audit coverage boundary:** The tree inventory accounts for every tracked path, including artwork files. Deep *semantic* inspection of each of the thousands of SVG files, complete import/URL-reference graph, Git history and browser runtime remains open. For the architecture mission, inspect those systematically by schema, catalogue and reference tooling before asserting per-file correctness. Do not confuse a path inventory with a full-content audit.

## 3. Active phases

**Execution at a glance:** (1) make Library publishing independent; (2) make educational SVG synchronization reliable; (3) consolidate the 3D source only if the verified dependency audit supports it; (4) simplify Gallery and retire obsolete combined UI; (5) close out hierarchy and documentation. **Update relevant documentation during each phase**, not only in the final phase. Every phase has one concrete result, a test, a deployment boundary and a next-step review.

**Execution rule:** Each phase delivers a complete, independently useful improvement, is merged and published when relevant, and has objective verification. Do not mark a phase complete for documentation alone if it promises a code or live result. Do not leave a finished phase as an open PR. No paid or limited runner minutes without task-specific authorization.

### Phase 1 — Remove unrelated Library/Gallery publication coupling

**Status:** Not started. **Owner/source:** [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools). **Live checks:** [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) and [Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html).

**Outcome:** Educational SVG and Drawing Library updates can build and publish even when a Triangle Gallery release/template is independently invalid or pending, without silently publishing a broken Gallery.

**Work:** Include the existing [source verification](../../.github/workflows/verify-library-sources.yml), [layout verification](../../.github/workflows/verify-library-layout.yml), [mirror verification](../../.github/workflows/verify-artwork-mirror.yml), [live verification](../../.github/workflows/verify-library-live.yml), and [pinned ICC template release producer](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml). Trace the [Library site builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [Gallery presentation CSS](../../docs/Triangle%20Gallery%20Presentation.css), and [Pages workflow](../../.github/workflows/publish-drawing-library.yml); isolate Gallery generation/validation from Library-only changes while preserving the last qualified public Gallery or an explicit independently qualified Gallery release. Define failure boundaries and regression checks. Do not relax public-data checks for Triangle releases.

**Done when:** Demonstrate a Library-only change publishes independently; a bad Gallery candidate is rejected without blocking the unrelated Library release; verify actual live Library and existing Gallery behavior. Update the relevant existing build/publishing documentation.

### Phase 2 — Verify and complete approved educational-artwork synchronization

**Status:** Not started. **Owners:** [Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) source → [ICC-System](https://github.com/thytabakman-jpg/ICC-System) consumer. **Live check:** [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/).

**Outcome:** The **existing** Library-to-Study-Guide linking/update mechanism reliably maps and updates approved educational artwork in the correct learning-guide slots, without creating a second editing authority.

**Work:** Start by dry-running and inspecting the existing [Library source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md). Inventory the [question-card map](../../docs/Question%20Card%20Map%20v1.json), [artwork index](../../docs/Artwork%20Index/README.md), [Job 3 integration instructions](../Claude%20Jobs/CLAUDE%20Job%203.md), [Study Guide source guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md), and [companion live-edit procedure](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) for current question maps, catalogue IDs, slot IDs, integration scripts and reconciliation. Reuse existing mappings and scripts. **Only add missing capabilities** for approval status, revision/hash, preview/diff, missing/conflict reporting, idempotency and separate deployment/live-readback. Distinguish SVG source updates from Study Guide-specific teaching text.

**Done when:** Demonstrate at least one real approved artwork change mapped, synchronized and verified in the Study Guide through its supported editing/deployment route; unchanged and conflicting entries remain safe. Document the exact operational command and rollback/reconciliation route.

### Phase 3 — Prove whether standalone Triangle source relocation is necessary

**Status:** Candidate migration, contingent on audit. **Current owner:** [ICC-System Triangle](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources/triangle). **Live checks:** [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1).

**Outcome:** A verified, maintainable one-source/one-renderer Triangle release with independent GitHub Pages publication. Move editable source into Personal-Tools **only if** measured release friction or ownership defects justify that migration; otherwise retain the documented ICC-System source split and improve the smallest defective handoff.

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

**Current status:** Complete recursive path inventories for both repositories and targeted deep-file checks added; uncovered existing verification workflows, a pinned cross-repository template, an existing cross-origin Study Guide SVG browser test and source-ownership tests. Documentation-first traversal added for all five phases: canonical mirror rules, exact Gallery release gate, existing 120-question defaults, live override precedence, intentional Triangle source split, public-data separation and phase-specific missing tests. No phase complete. No implementation phase complete; no new build, sync or live browser test executed.

**Next action:** [Phase 1](#phase-1--remove-unrelated-librarygallery-publication-coupling): inspect [Library builder](../../docs/Build%20Library%20Site.py), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) and [Pages workflow](../../.github/workflows/publish-drawing-library.yml); implement the smallest independent-publication repair; merge, publish and verify [Library](https://thytabakman-jpg.github.io/Personal-Tools/) and [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html). In parallel, compare [existing question mapping](../../docs/Question%20Card%20Map%20v1.json), [Library source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [Job 3 evidence](../../docs/Job%203%20Evidence%20v1.md) before proposing any new synchronization code.
