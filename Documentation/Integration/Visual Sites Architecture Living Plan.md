# Visual Sites Architecture: Living Execution Plan

**Status:** Evidence reviewed; implementation phases not yet completed.  
**Last reviewed:** 2026-12-31  
**Next action:** [Phase 1: decouple Library publishing](#phase-1-decouple-library-publishing), then complete the [Triangle source migration](#phase-3-migrate-triangle-source-and-release-ownership-to-personal-tools).  
**Rule:** This is the current work queue. When a phase is delivered and verified, record its result, reassess the remaining work and renumber the **remaining** phases. Do not append another running investigation to the top of the plan.

## Start here

1. [Goal and ownership](#goal-and-ownership): what must remain true.
2. [Current and target hierarchies](#current-hierarchy-and-proposed-target-hierarchy): what exists in each repository, what moves and what remains.
3. [Active phases](#active-phases): what to implement next, with linked source, tests and live checks.
4. [Evidence that changes the plan](#evidence-that-changes-the-plan): confirmed findings and implications.
5. [Open questions and safeguards](#open-questions-and-safeguards): what is not proven.
6. [Completion and replanning](#completion-and-replanning): how to close work without stale phases.

**Navigation convention:** Put links where an action or architectural claim is made. Link editable source, consumers, tests, release procedures and live destinations. Prefer relative Personal-Tools paths and full ICC-System URLs. Distinguish **verified source evidence**, **documented claims**, and **unverified live behaviour**. Avoid duplicating the same explanation in every section.

## Goal and ownership

**Primary project objective: physically reorganise files and repository ownership across Personal-Tools and ICC-System.** Move the canonical standalone Triangle application source, its renderer and the appropriate build/release ownership out of the Study Guide-centred ICC-System layout and into **Personal-Tools**, alongside its GitHub Pages destination and Gallery. Keep the Study Guide's own application, questions, learner data and occasional ChatGPT Sites publication in **ICC-System**. Keep educational SVG artwork authoritative in **My Drawing Library** within Personal-Tools, and connect approved Learning Companion content to the Study Guide through the existing on-demand synchronization mechanism.

The four experiences remain distinct, but their **source ownership, file locations, dependencies and release cadences** must reflect these boundaries. The migration is the **work to be performed**, not a description of the current state. Its practical benefits are frequent independent GitHub Pages Triangle/Gallery releases without consuming ChatGPT Sites publication allowance, simpler file navigation, fewer cross-repository build handoffs and infrequent Study Guide deployment. **Do not migrate the Study Guide off ChatGPT Sites.**

**Scope of movement:** Inventory the complete Triangle source/renderer/scaffold/build/test/release dependency set and its actual consumers before choosing exact destination folders. Move files that belong to the standalone Triangle application; adapt or retain shared educational consumers deliberately; remove obsolete copies only after replacements are verified. Do not move all ICC-System files merely because their paths contain `triangle`, and do not delete intentional generated mirrors. Preserve Git history context and update imports, manifests, tests, workflows, README/AGENTS and live routes as part of the same migration.

| Experience | Job and live destination |
| --- | --- |
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Primary 3D presentation, keyboard controls, animation and [OBS view](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). |
| [Triangle Object Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Inspect and rotate the **same** 3D objects through the shared renderer, not a duplicate collection. |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | Canonical educational SVG artwork for **all** learning guides, including Triangle Learn, Explore, Compare, Etymology, People and Feedback. |
| [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | Comparatively stable questions, learner data and Learning Companion; occasional approved artwork sync and ChatGPT Sites deployment. |

The first three are routes in **one** [Personal-Tools GitHub Pages workflow](../../.github/workflows/publish-drawing-library.yml). The Study Guide is a separately published [ICC-System application](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md).

**Ownership rules:**
- [Personal-Tools](../../README.md) owns canonical educational SVGs in [Drawings](../../docs/Drawings/) and [Feedback](../../docs/Feedback/), plus Library and Gallery presentation. Generated [Artwork](../../docs/Artwork/) and [compatibility mirrors](../../docs/Organized%20Folders%20v1.md) are **not** competing editing authorities.
- [ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md) **currently** owns the canonical Triangle renderer source, with intentionally split resource and fixed-scaffold directories. **This is the source layout to migrate, not the desired final ownership.** Its [standalone release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) exports qualified public output to Personal-Tools. The decision to migrate standalone Triangle source ownership to Personal-Tools is part of this project's goal; the **exact file-by-file move and sequencing** still require consumer and dependency verification.
- [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) owns Study Guide questions, learner state and publication. Its **only routine cross-site content input** is approved Learning Companion artwork from the Drawing Library, via the [existing linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py). Synchronize intentionally, then deploy occasionally through the existing ChatGPT Sites process. Preserve [live override precedence](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md). Ordinary Triangle renderer, Gallery and Library edits must **not** trigger Study Guide publication.
- The obsolete **embedded** Triangle presentation may be retired. This does **not** authorise removing Study Guide learning content, SVG consumers, learner state, editing or rollback.
- Use authorised local/self-hosted or free qualification. No paid or limited runner minutes without specific authorisation.

## Current hierarchy and proposed target hierarchy

**This is the core migration specification.** The diagrams below describe **tracked source paths on `main` as inspected 2026-12-31**, followed by a **proposed target**, not an already completed migration. They focus on the affected subtrees rather than pretending to show every unrelated repository file. An arrow indicates a planned ownership move; `KEEP` indicates intentional retention; `REVIEW` means the actual import/consumer graph determines whether a file moves, stays or is split. Preserve every linked source, test and release contract in the phases below.

### Current: Personal-Tools (before migration)

```text
Personal-Tools/
├── README.md; CLAUDE.md
├── Documentation/
│   ├── Design Proposals/
│   │   └── Hand Gesture Control Goal v1.md   [RETAINED RESEARCH; NOT APP SOURCE]
│   └── Integration/
│       └── Visual Sites Architecture Living Plan.md  [THIS PLAN]
├── Projects/                                  [NO HAND GESTURE APP SOURCE]
├── docs/                                       [GITHUB PAGES OUTPUT + LIBRARY]
│   ├── index.html; README.md; AGENTS.md
│   ├── Drawings/; Feedback/                     [CANONICAL EDUCATIONAL SVGs; KEEP]
│   ├── Artwork/; Artwork Index/                [GENERATED/INDEX; KEEP BY CONTRACT]
│   ├── App/Triangle Animated Gallery.js
│   ├── Triangle Gallery.template
│   ├── Triangle Gallery Presentation.css
│   ├── Build Triangle Gallery.py
│   ├── Build Library Site.py
│   ├── Sync Library v1.py; Sync Artwork v1.py
│   └── Triangles/                              [PUBLISHED ARTIFACTS, NOT SOURCE]
│       ├── index.html
│       ├── gallery.html
│       ├── component.html
│       └── release.json
└── .github/workflows/
    ├── publish-drawing-library.yml
    ├── verify-library-sources.yml
    ├── verify-library-layout.yml
    ├── verify-artwork-mirror.yml
    └── verify-library-live.yml
```

**Current defect in ownership:** Personal-Tools hosts the standalone Triangle output and Gallery, but the authoritative renderer and standalone export workflow are still located in ICC-System. The Library builder also invokes the Gallery builder, coupling otherwise independent changes. The existing educational artwork folders are **not** the files being moved out of the Library.

### Current: ICC-System (before migration)

```text
ICC-System/
├── README.md; CLAUDE.md; Knowledge Web.md
├── Projects/
│   └── Study Guide/
│       ├── README.md; AGENTS.md
│       ├── Resources/
│       │   └── triangle/                       [CURRENT CANONICAL COMPONENT SOURCE]
│       │       ├── components/
│       │       │   ├── runtime/                 [11 JS files: geometry, input, etc.]
│       │       │   ├── map/                     [camera, map, occupancy]
│       │       │   ├── model/                   [graph, concepts, palettes, etc.]
│       │       │   ├── styles/                  [base, companion, presentation, etc.]
│       │       │   └── education/               [Learning Companion + teaching UI]
│       │       ├── data/visuals.json
│       │       ├── markup/                      [stage, toolbar, companion, etc.]
│       │       └── README.md + architecture notes
│       └── Deployment/
│           ├── src/triangle/                    [PROTECTED SCAFFOLD + ADAPTERS]
│           │   ├── manifest.json
│           │   ├── shell.template.html
│           │   ├── component-*-*.js
│           │   └── components/                  [bootstrap, registry, bundles]
│           ├── tools/
│           │   ├── source_layout.py
│           │   ├── build_triangle_component.py
│           │   ├── qualify_triangle_public_export.py
│           │   ├── qualify_triangle_library_release.py
│           │   ├── link_library_sources.py      [STUDY GUIDE SYNC; KEEP]
│           │   └── ...other Study Guide tools
│           └── tests/                           [MIXED TRIANGLE/STUDY GUIDE TESTS]
└── .github/workflows/
    ├── triangle-standalone-release.yml          [CROSS-REPO EXPORT]
    ├── triangle-component-branch-verification.yml
    └── study-guide-main-qualification.yml       [KEEP STUDY GUIDE]
```

**Important:** The resource/scaffold split is documented and intentional **in the current build**. The migration must account for both sides, not copy only the `Resources/triangle/` folder. The `education/`, `markup/`, styles, adapters and mixed tests need file-by-file consumer classification before assigning their final owners.

### Target: Personal-Tools (after migration)

The preferred architecture consolidates the **current split Triangle resource and fixed-scaffold source** into one application-owned `src/` tree. The existing manifest's ordering, resource replacement contract and Study Guide adapters must be audited before moving each file. This is a **design target**, not evidence that the move has occurred.

```text
Personal-Tools/
├── README.md; CLAUDE.md
├── Projects/
│   └── Triangles/                             [CANONICAL STANDALONE APPLICATION]
│       ├── README.md; AGENTS.md              [SOURCE, CONSUMERS, BUILD, RELEASE]
│       ├── src/
│       │   ├── runtime/                       [GEOMETRY, INPUT, NAVIGATION, DISPLAY]
│       │   ├── model/                         [GRAPH, SEMANTICS, OBJECT REGISTRY]
│       │   ├── map/                           [CAMERA, MAP, OCCUPANCY]
│       │   ├── presentation/                  [STYLES, STAGE, TOOLBARS, SHELL]
│       │   ├── education/                     [ONLY VERIFIED STANDALONE CONSUMERS]
│       │   ├── adapters/                      [GALLERY/OBS/EMBEDDING CONTRACTS]
│       │   └── data/                          [VISUAL DEFINITIONS AND DATA]
│       ├── build/                             [MANIFEST, BUILD, RELEASE QUALIFICATION]
│       └── tests/                             [UNIT, BROWSER, SOURCE, RELEASE CHECKS]
├── docs/                                     [LIBRARY SOURCE + PAGES PUBLIC ROUTES]
│   ├── Drawings/; Feedback/                   [CANONICAL EDUCATIONAL SVGs; KEEP]
│   ├── Artwork/; Artwork Index/              [COMPATIBILITY + INDEX; KEEP CONTRACT]
│   ├── App/                                  [PUBLIC URL NAMESPACE + LEGACY EXCEPTION]
│   ├── Triangle Gallery.template             [GALLERY SOURCE; KEEP UNTIL AUDITED]
│   ├── Triangle Gallery Presentation.css
│   ├── Build Triangle Gallery.py             [ADAPT TO LOCAL QUALIFIED COMPONENT]
│   ├── Build Library Site.py                 [INDEPENDENT LIBRARY PUBLISHING]
│   ├── index.html                            [DRAWING LIBRARY]
│   ├── Triangle Gallery.html                 [PUBLISHED GALLERY ROUTE]
│   └── Triangles/                            [GENERATED, QUALIFIED PUBLIC OUTPUT]
│       ├── index.html
│       ├── gallery.html
│       ├── component.html
│       └── release.json
├── Documentation/
│   ├── Design Proposals/                     [GESTURE RESEARCH, NOT APP SOURCE]
│   └── Integration/
│       └── Visual Sites Architecture Living Plan.md
└── .github/workflows/
    ├── publish-drawing-library.yml          [LIBRARY RELEASE OWNER]
    ├── ...existing Library verification
    └── triangle-standalone-release.yml      [LOCAL TRIANGLE RELEASE OWNER]
```

**Design decisions:** `Projects/Triangles/src/` is editable application source; `docs/Triangles/` is qualified public output, never a competing editing authority. The dedicated Gallery is a consumer of the **same canonical renderer**, not a second 3D model source. Educational SVGs remain in `docs/Drawings/` and `docs/Feedback/`. Existing generated public compatibility namespaces remain intact. Do not relocate unrelated Python utilities or Study Guide content merely to make the tree symmetrical.

**Classification before implementation:** Current `Resources/triangle/components/runtime/`, `map/` and `model/` are candidates for the matching `src/` areas; `Deployment/src/triangle/` contributes the protected manifest, shell, bootstrap, registry and adapters, **not** an entire second application. Classify each `education/`, `markup/`, `styles/`, tool and test file by actual standalone versus Study Guide consumers. Keep manifest load order and public component interfaces intact even if the physical layout changes.

**Legacy App exception:** [`docs/App/AGENTS.md`](../../docs/App/AGENTS.md) now identifies [`Triangle Animated Gallery.js`](../../docs/App/Triangle%20Animated%20Gallery.js) as a tracked legacy adapter, not generated output or the canonical Gallery. The current [Library HTML](../../docs/index.html) does not load it. Its external consumers remain unverified; **do not move or delete it until repository and published-route references are checked**. This is a documented exception, not evidence that all `docs/App/` files belong in the new Triangle source tree.

The [Hand Gesture Control proposal](../Design%20Proposals/Hand%20Gesture%20Control%20Goal%20v1.md) was moved into Design Proposals; the old single-document project folder was retired. It is not part of this migration.

### Safe source-migration sequence

Each stage is a complete, independently valuable delivery with an explicit stop condition:

1. **Publication isolation:** Make Library artwork publication independent of a newly unqualified Gallery candidate; retain the last qualified Gallery, release hashes, rollback and existing public routes. Validate both an approved artwork update and rejection of an invalid Gallery. Publish and verify live.
2. **Application-owned build and qualification:** Establish `Projects/Triangles/` with source ownership, manifest-compatible build, tests and a qualified output produced **within Personal-Tools**. Initially leave ICC-System canonical files and its existing publication unchanged. This stage is complete when the new build is reproducible and equivalent, not when empty folders or documentation appear.
3. **Switch standalone publication authority:** Make Personal-Tools release the qualified Triangle and Gallery from its own build, preserving `docs/Triangles/` paths, OBS mode, keyboard/navigation and the Gallery inspection interface. Verify the live site. Keep the previous release and ICC source available for rollback until verification passes.
4. **Separate Study Guide consumers:** Migrate or retain education, markup, styles, adapters and tests based on proven consumer ownership; update Study Guide references and its on-demand Learning Companion artwork sync. Qualify Study Guide without publishing it unnecessarily. Retire ICC's standalone export and obsolete renderer authority only when no active consumer depends on them.
5. **Close hierarchy and navigation:** Update root/section README and AGENTS routing, the Knowledge Web, source maps and workflows to the verified final tree. Retire only proven-unused legacy files (including the `docs/App/` adapter if justified), confirm public compatibility URLs, and publish any independently qualified site changes.

**Mandatory move ledger before Stage 2:** Record `old path → new path → owner → actual consumers → keep/move/split/retire → import/build change → test → release/rollback impact` for every Triangle-owned file, including the mixed ICC tools/tests and workflows. Stage 2 may proceed with the verified standalone subset while ambiguous Study Guide consumers stay in place. No paid runner minutes; use authorised local/self-hosted execution.

### Target: ICC-System (after migration)

```text
ICC-System/
├── README.md; CLAUDE.md; Knowledge Web.md
├── Projects/
│   └── Study Guide/
│       ├── README.md; AGENTS.md
│       ├── Resources/
│       │   └── ...Study Guide-owned learning content and Companion consumers
│       │       [KEEP genuine consumers; retire standalone Triangle authority]
│       └── Deployment/
│           ├── src/                            [STUDY GUIDE APPLICATION ONLY]
│           │   └── ...Study Guide-owned host/Companion code
│           ├── tools/
│           │   ├── link_library_sources.py     [KEEP ON-DEMAND ARTWORK SYNC]
│           │   └── ...Study Guide build/publish/qualification
│           └── tests/                           [KEEP STUDY GUIDE + COMPANION TESTS]
└── .github/workflows/
    └── study-guide-main-qualification.yml       [KEEP STUDY GUIDE PIPELINE]
```

**Retire after verification:** ICC-System's obsolete standalone Triangle source authority, its standalone export workflow and any no-longer-used embedded presentation code. **Do not delete** the Study Guide's actual Learning Companion consumers, learner data, question content, overrides, or tests. A surviving Study Guide file with `triangle` in its name is not automatically a migration failure if its consumer is genuine and its authority is documented.

### Required move ledger and acceptance checks

Before Phase 3 changes files, create a file-by-file move ledger from the two complete tracked trees. For every affected source, record **current path → target path → owner → consumers → move/keep/split/retire → build/test change → publication impact**. In particular, classify the current `Resources/triangle/components/education/`, `Resources/triangle/markup/`, `Deployment/src/triangle/`, the mixed `Deployment/tools/` and `Deployment/tests/` entries, and both Triangle workflows. The diagrams are **directory-level targets**, not permission to infer ownership from filenames alone.

A migration is complete only when the new Personal-Tools source builds and publishes the same qualified Triangle and Gallery, ICC-System builds the Study Guide without the retired standalone source/export dependency, Learning Companion synchronization still works on demand, and all live routes, OBS, learner state, hashes and rollback checks pass. Document the final exact tree and any justified deviations from this proposed layout.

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

### Phase 3: Migrate Triangle source and release ownership to Personal-Tools

**Deliverable:** The canonical standalone Triangle renderer, its owned source files and appropriate build/release tooling reside in **Personal-Tools**, with ICC-System no longer acting as the routine source or release handoff for the standalone Triangle application. One authoritative renderer produces frequently releasable standalone Triangles and Gallery on GitHub Pages **without requiring ChatGPT Sites publication or its usage allowance**. The repository migration and ownership repair are required outcomes; exact folder names and the fate of shared components depend on the verified consumer graph.

**Evidence to build on:** The [Triangle source README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json), [dependency findings](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_FINDINGS.md) and [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) document an intentional resource/scaffold split. The dependency scanner is lexical, not a fully qualified runtime graph. The [standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) already builds independently of ChatGPT Sites.

**Implement:** Inventory the Triangle-owned files across the existing ICC resource and scaffold trees, their imports, generated artifacts, consumers, tests and release workflow. Trace historical migrations so working source boundaries are not accidentally undone. Design the target tree in Personal-Tools (for example `Projects/Triangles/` **only after checking existing conventions**), then move the authoritative source and adapt import paths, manifests, packaging, publishing, source-ownership checks and documentation. Transfer or replace the ICC-to-Personal-Tools standalone export handoff so Personal-Tools can build and release its own Triangle application; retain only genuine Study Guide dependencies in ICC-System. Remove obsolete source copies after both applications pass their relevant checks. Measure export failures and template pinning as migration inputs, not as reasons to abandon the move. Reuse [source-ownership tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [Gallery browser tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py), [public-export checks](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_public_export.py) and [release qualification](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/qualify_triangle_library_release.py).

**Complete only when:** The canonical standalone Triangle source is actually moved to Personal-Tools, old ICC-System source authority and routine cross-repository export dependence are retired, all required consumers/tests/documentation are repaired, and a source edit in the new location produces a qualified release with matching [live Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). Record the exact migrated and retained paths, ownership decisions, commits, tests, published revisions and rollback.

### Phase 4: Simplify Gallery and retire only obsolete embedded UI

**Deliverable:** Gallery presentation changes qualify independently of unrelated renderer changes; the Study Guide opens directly in Study Guide mode and links to standalone Triangles without needing its old embedded presentation.

**Implement:** Trace [Gallery template](../../docs/Triangle%20Gallery.template) and [presentation CSS](../../docs/Triangle%20Gallery%20Presentation.css) separately from the [Triangle component](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md). Test responsive layout, object selection and navigation across [Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) and [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/). In [Study Guide deployment](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), trace actual consumers before removing embedded Triangle host/runtime code. Preserve question rendering, [Companion defaults and overrides](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/shared/data/README.md), learner data and rollback.

**Complete only when:** Gallery UI edits publish safely; [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) opens directly and links to standalone Triangles; all retained content and OBS still work on the live sites.

### Phase 5: Final hierarchy and navigation closure

**Deliverable:** The **post-migration** repository and folder hierarchy is coherent: standalone Triangle ownership and release files live in Personal-Tools; Study Guide application and publication files live in ICC-System; canonical educational SVGs remain in My Drawing Library; consumers, tests and release routes are easy to find without duplicate authority or broken links.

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

**Migration implication:** The existing ICC-System Triangle source split and cross-repository standalone release are documented **current-state facts**, not a decision to preserve that ownership permanently. Their tests, dependency maps and workflow contracts are evidence to use when executing the planned file and repository move.

**Inventory scope:** Both recursive trees were untruncated and account for **all 7,082 tracked paths** at the cited snapshots. Relevant documents, builders, tests and workflows were read selectively. **This was not a line-by-line semantic review of all 7,082 file bodies**, a complete Git history audit, a local build, or live-browser verification.

## Open questions and safeguards

- **Phase 1:** Does the pinned Gallery template blob differ from current source, and what qualified Gallery can safely be retained? Test invalid candidate rejection and valid Library-only staging.
- **Release cadence:** Confirm that routine Triangle/Gallery/Library changes never invoke ChatGPT Sites publishing. ChatGPT Sites is reserved for occasional Study Guide updates after an intentional Learning Companion sync.
- **Phase 2:** What percentage of original/variation/slot mappings are correct? What happens to accepted live overrides, no-op updates, missing IDs and source revisions? Use [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) rather than treating documented 120-question defaults as verified live coverage.
- **Phase 3:** Which ICC-System Triangle files are standalone-owned versus still needed by Study Guide educational consumers? Which destination structure in Personal-Tools best fits the existing conventions, and which release workflow changes are needed to remove the ICC-to-Personal-Tools handoff? The migration decision is settled; file-level scope requires evidence. Validate the [lexical dependency inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) with build/browser checks.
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

Execute [Phase 1](#phase-1-decouple-library-publishing) as an independently useful publishing repair that protects the live Gallery during subsequent file moves. **The main repository migration is explicitly [Phase 3](#phase-3-migrate-triangle-source-and-release-ownership-to-personal-tools); do not replace it with a narrow handoff-only fix.** Begin Phase 1 with the [Gallery builder](../../docs/Build%20Triangle%20Gallery.py), [pinned ICC release workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml), [Library builder](../../docs/Build%20Library%20Site.py) and [live verification workflow](../../.github/workflows/verify-library-live.yml). Make the smallest safe change, test positive and negative paths, publish and verify. Then rewrite the remaining active phases using the new evidence.
