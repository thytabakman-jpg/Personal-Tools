# Visual Sites Architecture: Living Execution Plan

**Status:** Evidence reviewed; implementation phases not yet completed.  
**Last reviewed:** 2026-12-31  
**Next action:** [Phase 1: decouple Library publishing](#phase-1-decouple-library-publishing).  
**Rule:** This is the current work queue. When a phase is delivered and verified, record its result, reassess the remaining work and renumber the **remaining** phases. Do not append another running investigation to the top of the plan.

## Start here

1. [Goal and ownership](#goal-and-ownership): what must remain true.
2. [Active phases](#active-phases): what to implement next, with linked source, tests and live checks.
3. [Evidence that changes the plan](#evidence-that-changes-the-plan): confirmed findings and implications.
4. [Open questions and safeguards](#open-questions-and-safeguards): what is not proven.
5. [Completion and replanning](#completion-and-replanning): how to close work without stale phases.

**Navigation convention:** Put links where an action or architectural claim is made. Link editable source, consumers, tests, release procedures and live destinations. Prefer relative Personal-Tools paths and full ICC-System URLs. Distinguish **verified source evidence**, **documented claims**, and **unverified live behaviour**. Avoid duplicating the same explanation in every section.

## Goal and ownership

Maintain four distinct, connected experiences with **different release cadences**. The operational objective is to update Triangles and its Gallery frequently on GitHub Pages **without consuming ChatGPT Sites publication allowance**. The Study Guide stays comparatively stable; its only routine upstream dependency is approved **Learning Companion educational artwork** from My Drawing Library, synchronized on demand and published to ChatGPT Sites occasionally. This is **not** a mandate to migrate the Study Guide off ChatGPT Sites.

| Experience | Job and live destination |
| --- | --- |
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Primary 3D presentation, keyboard controls, animation and [OBS view](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). |
| [Triangle Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Inspect and rotate the **same** 3D objects through the shared renderer, not a duplicate collection. |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | Canonical educational SVG artwork for **all** learning guides, including Triangle Learn, Explore, Compare, Etymology, People and Feedback. |
| [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | Comparatively stable questions, learner data and Learning Companion; occasional approved artwork sync and ChatGPT Sites deployment. |

The first three are routes in **one** [Personal-Tools GitHub Pages workflow](../../.github/workflows/publish-drawing-library.yml). The Study Guide is a separately published [ICC-System application](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md).

**Ownership rules:**
- [Personal-Tools](../../README.md) owns canonical educational SVGs in [Drawings](../../docs/Drawings/) and [Feedback](../../docs/Feedback/), plus Library and Gallery presentation. Generated [Artwork](../../docs/Artwork/) and [compatibility mirrors](../../docs/Organized%20Folders%20v1.md) are **not** competing editing authorities.
- [ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md) **currently** owns the canonical Triangle renderer source, with intentionally split resource and fixed-scaffold directories. Its [standalone release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) exports qualified public output to Personal-Tools. Do not describe a Personal-Tools source move as already decided.
- [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) owns Study Guide questions, learner state and publication. Its **only routine cross-site content input** is approved Learning Companion artwork from the Drawing Library, via the [existing linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py). Synchronize intentionally, then deploy occasionally through the existing ChatGPT Sites process. Preserve [live override precedence](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md). Ordinary Triangle renderer, Gallery and Library edits must **not** trigger Study Guide publication.
- The obsolete **embedded** Triangle presentation may be retired. This does **not** authorise removing Study Guide learning content, SVG consumers, learner state, editing or rollback.
- Use authorised local/self-hosted or free qualification. No paid or limited runner minutes without specific authorisation.

## Active phases

Each phase has an independent deliverable, a negative/positive test, a release boundary and live readback. Repair the relevant README/agent/release instructions **during** each phase. Do not claim completion from a green test or merged commit alone when publication is part of the outcome.

### Phase 1: Decouple Library publishing

**Deliverable:** A Drawing Library-only artwork update can qualify and publish without being blocked by an unrelated new Gallery template/renderer candidate; the previously qualified Gallery remains intact. An invalid Gallery release is **never** silently accepted.

**Why this is real:** [Build Library Site.py](../../docs/Build%20Library%20Site.py) unconditionally invokes [Build Triangle Gallery.py](../../docs/Build%20Triangle%20Gallery.py) after Library artwork checks. The Gallery builder checks release hashes and the **current template blob** against a receipt generated using a [pinned Gallery template revision in ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml). This cross-repository pin is a likely source of friction, **not yet a proven live failure**.

**Implement:** Trace the [site builder](../../docs/Build%20Library%20Site.py), [Gallery template](../../docs/Triangle%20Gallery.template), [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) and [Pages publisher](../../.github/workflows/publish-drawing-library.yml). Preserve exact qualified `docs/Triangles/` assets and the last valid Gallery in the staged Pages artifact. Isolate Library-only work from new Gallery qualification **without weakening hash or public-data checks**. Check the pinned template against the current template before selecting the mechanism.

**Regression matrix:** [source verification](../../.github/workflows/verify-library-sources.yml), [layout verification](../../.github/workflows/verify-library-layout.yml), [artwork mirror](../../.github/workflows/verify-artwork-mirror.yml), [live asset readback](../../.github/workflows/verify-library-live.yml), and [ICC Triangle public-export gate](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_public_export.py).

**Complete only when:** A valid Library-only change publishes while a deliberately invalid new Gallery candidate is rejected; [Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) are verified against the intended revisions.

### Phase 2: Verify and complete existing artwork synchronization

**Deliverable:** A simple, reliable **on-demand Learning Companion sync script** updates the correct Study Guide question/variation/companion slots from approved Drawing Library SVG sources. After synchronization, the Study Guide can be published **occasionally**, without tying routine Triangle/Library changes to ChatGPT Sites allowance.

**Reuse first:** [Question Card Map](../../docs/Question%20Card%20Map%20v1.json), [artwork index](../../docs/Artwork%20Index/README.md), [Job 3 acceptance and variation contract](../Claude%20Jobs/CLAUDE%20Job%203.md), [existing linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), and [Study Guide editing guidance](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md). The documented defaults cover **120 original questions**, but that is not proof of complete live placement. [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) records **0/3 verified**.

**Implement:** Run the existing linker's dry-run and compare original and variation IDs, approval status, source revision/hash, fallback copies and live overrides. Add **only** missing validation, diff/conflict, idempotency or propagation behaviour. Use the [existing cross-origin Chromium test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) for Library SVG fetch/render checks, and the [Study Guide Companion readback contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) for actual activated edits. A Git fallback update is **not** a live store update.

**Complete only when:** At least one approved Learning Companion artwork change is mapped, synchronized on demand, published and read back in the [live Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/); variation and conflict cases are tested; learner data and intentional overrides are preserved.

### Phase 3: Fix proven Triangle release/ownership friction

**Deliverable:** One authoritative 3D renderer produces frequently releasable standalone Triangles and Gallery on GitHub Pages **without requiring ChatGPT Sites publication or its usage allowance**. **A folder move is optional, not the deliverable.**

**Evidence to build on:** The [Triangle source README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json), [dependency findings](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_FINDINGS.md) and [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) document an intentional resource/scaffold split. The dependency scanner is lexical, not a fully qualified runtime graph. The [standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) already builds independently of ChatGPT Sites.

**Implement:** Measure actual export failures, template pinning, editing ownership and release steps. First repair a narrower handoff if sufficient. Consider a move to `Personal-Tools/Projects/Triangles/` **only if** evidence shows a concrete advantage and all imports, build contracts, source owners and historical migration reasons are accounted for. Reuse [source-ownership tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [Gallery browser tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py), [public-export checks](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_public_export.py) and [release qualification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_library_release.py).

**Complete only when:** A canonical source edit produces a qualified release with matching [live Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). Record whether source stayed in ICC-System or moved, and why.

### Phase 4: Simplify Gallery and retire only obsolete embedded UI

**Deliverable:** Gallery presentation changes qualify independently of unrelated renderer changes; the Study Guide opens directly in Study Guide mode and links to standalone Triangles without needing its old embedded presentation.

**Implement:** Trace [Gallery template](../../docs/Triangle%20Gallery.template) and [presentation CSS](../../docs/Triangle%20Gallery%20Presentation.css) separately from the [Triangle component](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md). Test responsive layout, object selection and navigation across [Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/). In [Study Guide deployment](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), trace actual consumers before removing embedded Triangle host/runtime code. Preserve question rendering, [Companion defaults and overrides](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/shared/data/README.md), learner data and rollback.

**Complete only when:** Gallery UI edits publish safely; [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) opens directly and links to standalone Triangles; all retained content and OBS still work on the live sites.

### Phase 5: Final hierarchy and navigation closure

**Deliverable:** The canonical source, consumer, tests and release route are easy to find from either repository without a duplicate authority or broken link.

**Implement:** Use [Personal-Tools README](../../README.md), [CLAUDE](../../CLAUDE.md), [Drawing Library README](../../docs/README.md), [AGENTS](../../docs/AGENTS.md), [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md), [folder organisation](../../docs/Organized%20Folders%20v1.md), [dependency audit](../Drawing%20Library%20Dependency%20Audit%20v1.0.md), [ICC Study Guide README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) and [Study Guide AGENTS](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md). Update source documentation **in place**, not through accumulating addenda. Preserve intentional generated mirrors and historical boundaries. Reuse the [documentation checker](../../Maintenance/Check%20Drawing%20Library%20Docs%20v1.py) and [docs workflow](../../.github/workflows/verify-library-docs.yml).

**Complete only when:** Documentation agrees with actual source and published routes, entry-point links work in both directions, all remaining real hierarchy defects are repaired, and exact tested/published revisions are recorded.

## Evidence that changes the plan

The following is **source evidence from 2026-12-31**, not proof that tests or deployments passed.

| Verified finding | Impact |
| --- | --- |
| [Personal-Tools recursive `main` tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main): **6,629 tracked file paths**, 44 directory entries, maximum file depth 5. | Large canonical artwork folders dominate counts; do not equate file volume with duplicate architecture. |
| [ICC-System recursive `main` tree](https://github.com/thytabakman-jpg/ICC-System/tree/main): **453 tracked file paths**, 67 directory entries, maximum file depth 8. | Existing source, tests and nested agent documentation are substantial. |
| [Library builder](../../docs/Build%20Library%20Site.py) invokes [Gallery builder](../../docs/Build%20Triangle%20Gallery.py). [Three verification workflows](../../.github/workflows/verify-library-sources.yml) also use the combined builder: [layout](../../.github/workflows/verify-library-layout.yml), [mirror](../../.github/workflows/verify-artwork-mirror.yml). | Phase 1 needs a consumer-wide regression matrix, not one changed workflow. |
| [ICC standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) pins Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`; [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) checks the current template blob. | Check cross-repository template/receipt compatibility before changing release gates. |
| [Library live verification](../../.github/workflows/verify-library-live.yml) compares staged source revision and live output, including Triangle artifacts. | Preserve deterministic staging and revision readback. |
| [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [cross-origin browser test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) already exist. | Complete existing synchronization; do not invent a second pipeline. |
| [Study Guide source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [education inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) and [Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) already exist. | Reuse safeguards and distinguish lexical/static inventory from actual browser behaviour. |
| [Sync Library](../../docs/Sync%20Library%20v1.py), [Sync Artwork](../../docs/Sync%20Artwork%20v1.py), [Prepare Library](../../docs/Prepare%20Library%20v1.py) and [source verification](../../.github/workflows/verify-library-sources.yml) distinguish canonical originals from generated compatibility output. | Do not delete mirrors as apparent duplicates. |
| [Personal Tools ZIP release helper](../../Maintenance/library_release.py) and [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) serve **different** workflows. | Exclude them from visual-sites publishing and artwork synchronization repairs. |

**Inventory scope:** Both recursive trees were untruncated and account for **all 7,082 tracked paths** at the cited snapshots. Relevant documents, builders, tests and workflows were read selectively. **This was not a line-by-line semantic review of all 7,082 file bodies**, a complete Git history audit, a local build, or live-browser verification.

## Open questions and safeguards

- **Phase 1:** Does the pinned Gallery template blob differ from current source, and what qualified Gallery can safely be retained? Test invalid candidate rejection and valid Library-only staging.
- **Release cadence:** Confirm that routine Triangle/Gallery/Library changes never invoke ChatGPT Sites publishing. ChatGPT Sites is reserved for occasional Study Guide updates after an intentional Learning Companion sync.
- **Phase 2:** What percentage of original/variation/slot mappings are correct? What happens to accepted live overrides, no-op updates, missing IDs and source revisions? Use [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) rather than treating documented 120-question defaults as verified live coverage.
- **Phase 3:** Is any remaining dependency on ICC-System source a meaningful maintenance defect, or is the existing independent standalone export sufficient? Validate the [lexical dependency inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) with build/browser checks.
- **Phase 4:** Which embedded Triangle files are still used by Study Guide educational content or host code? Inspect the actual consumer graph before removal.
- **Phase 5:** Which specific broken links, missing ownership instructions or unnecessary folders remain after the operational repairs? Use the [documentation checker](../../Maintenance/Check%20Drawing%20Library%20Docs%20v1.py) rather than a speculative mass move.

**Always preserve:** public-data/privacy gates, source hashes, existing approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.

## Completion and replanning

After **each fully delivered phase**:

1. Record the actual change, commit or merged PR, tests, deployment revision and live readback under **Completed outcomes**.
2. Reassess the goal against the new source and release reality. Delete, combine, split or reorder remaining work; **renumber only active phases starting at Phase 1**.
3. Update the **Next action** link, evidence, and affected authoritative README/AGENTS/release instructions. Replace stale text instead of appending another dated investigation.
4. Mark a phase complete only after its promised code, integration and publication checks are verified. If blocked, name the precise blocker and keep it active.

### Completed outcomes

_No implementation phase completed. Documentation investigation and this plan are preparatory evidence, not published software repairs._

### Current next action

Execute [Phase 1](#phase-1-decouple-library-publishing), beginning with the [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [pinned ICC release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml), [Library builder](../../docs/Build%20Library%20Site.py) and [live verification workflow](../../.github/workflows/verify-library-live.yml). Make the smallest safe change, test positive and negative paths, publish and verify. Then rewrite the remaining active phases using the new evidence.
