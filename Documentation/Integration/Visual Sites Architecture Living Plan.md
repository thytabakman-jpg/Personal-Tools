# Visual Sites Architecture: Living Execution Plan

**Status:** Gallery source grouping implemented on main; publication and live acceptance pending. Next active phase becomes Drawing Library grouping after acceptance.  
**Last updated:** 2026-12-31.  
**Next action:** Verify Gallery source-grouping deployment and live acceptance; then advance to Drawing Library source grouping.  
**Rule:** This document describes **what exists now, the intended end state, and only unfinished work**. After a phase completes, update the current hierarchy and ownership links, remove its active-phase instructions, renumber the remaining phases from 1, and revise the next action. Git commits and workflow logs hold historical detail; this document is not a migration diary.

## Navigation and architectural goal

1. [Current repository hierarchies](#current-repository-hierarchies)
2. [Target architecture](#target-architecture)
3. [Active phases](#active-phases)
4. [Evidence and dependencies](#evidence-and-dependencies)
5. [Open questions and safeguards](#open-questions-and-safeguards)
6. [Definition of done](#definition-of-done)

**Goal:** Consolidate public-eligible applications, tooling, educational artwork and navigation into [Personal-Tools](../../README.md), with one canonical editable source per asset/application. [ICC-System](https://github.com/thytabakman-jpg/ICC-System) is private: private data, secrets, governed runtime and history remain private unless explicitly cleared. This is a **physical source ownership migration**, not a plan to remove working websites.

Preserve independently published [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/), [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Workshop](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) and [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/). Keep OBS, learner state, editable artwork authority, source hashes, rollback and release isolation intact.

## Current repository hierarchies

These are **selected, actual tracked-source paths on main**, not an exhaustive listing. Public HTML routes generated in Pages staging are not tracked editable files. Do not mistake generated compatibility outputs for duplicate sources.

### Personal-Tools (public)

```text
Personal-Tools/
├── README.md; CLAUDE.md
├── Applications/
│   ├── Exposure Therapy Workshop/
│   │   └── Exposure Therapy Workshop v1.2.html [CANONICAL EDITABLE SOURCE]
│   └── Triangle Gallery/
│       ├── Triangle Gallery.template; Triangle Gallery Presentation.css
│       └── Build Triangle Gallery.py       [CANONICAL GALLERY SOURCE]
├── .claude/; .github/workflows/             [AGENTS + LIBRARY/PAGES + BATCH]
├── Core/; Tools/; Tests/; Maintenance/     [PERSONAL TOOLS IMPLEMENTATION]
├── Benchmarks/; ICC/                      [EXECUTION / ICC SUPPORT]
├── Documentation/                         [ROUTERS, INTEGRATION, PROPOSALS]
│   ├── Design Proposals/                  [GESTURE PROPOSAL, NOT LIVE APP]
│   └── Integration/Visual Sites Architecture Living Plan.md
├── Historical Records/                    [ARCHIVED EVIDENCE]
├── Batch Execution v1.py; Batch Execution v1.1.py
├── Private Batch v1.py; Public Batch v1.json
└── docs/                                  [MIXED CANONICAL WEB SOURCE + PUBLIC ROUTES]
    ├── README.md; AGENTS.md; index.html   [MY DRAWING LIBRARY]
    ├── Drawings/; Feedback/               [CANONICAL EDUCATIONAL SVGs]
    ├── Artwork Index/; Artwork/           [INDEX / GENERATED COMPATIBILITY]
    ├── App/; Catalogues/; Mappings/; Scripts/; Templates/; Workshops/
    │                                      [PUBLISHED COMPATIBILITY NAMESPACES]
    ├── Library App v1.js; Library Styles v1.css; *Catalogue v1.js
    ├── Triangle Gallery Presentation.css  [GENERATED PUBLIC OUTPUT; NOT TRACKED]
    ├── Build Library Site.py; Sync Library v1.py
    ├── Exposure Therapy Workshop v1.2.html [GENERATED IN SITE STAGING; NOT TRACKED]
    └── Triangles/                         [PUBLISHED OUTPUT, NOT CANONICAL SOURCE]
        ├── index.html; gallery.html; component.html; release.json
```

**Existing special case:** [`docs/App/AGENTS.md`](../../docs/App/AGENTS.md) correctly identifies [`Triangle Animated Gallery.js`](../../docs/App/Triangle%20Animated%20Gallery.js) as a legacy tracked exception. Its external consumers are unverified; do not delete it as a cosmetic cleanup. The earlier Hand Gesture Control one-file folder has already been retired; its complete [proposal](../Design%20Proposals/Hand%20Gesture%20Control%20Goal%20v1.md) is retained.

### ICC-System (private)

```text
ICC-System/
├── README.md; CLAUDE.md; Knowledge Web.md; ICC System Development Plan.md
├── .github/workflows/                    [STUDY GUIDE, TRIANGLE, ICC CHECKS]
├── Projects/
│   ├── Study Guide/
│   │   ├── README.md; AGENTS.md; Knowledge Web.md
│   │   ├── Resources/
│   │   │   ├── triangle/                  [CANONICAL RENDERER RESOURCES]
│   │   │   │   ├── components/runtime/; map/; model/; styles/; education/
│   │   │   │   ├── data/visuals.json
│   │   │   │   └── markup/
│   │   │   └── shared/                    [STUDY GUIDE/COMPANION DATA]
│   │   └── Deployment/
│   │       ├── src/host/; purple-book/; shared/; triangle/; glue/
│   │       │                              [STUDY GUIDE + FIXED TRIANGLE SCAFFOLD]
│   │       ├── tools/; tests/; publisher/ [MIXED BUILD/TEST/PUBLISH OWNERS]
│   │       └── build.py; README.md
│   └── Study Guide Recovery/              [HISTORICAL EVIDENCE + BUNDLE]
├── Navigation/; Persistent Host Releases/
├── architecture/; integration/; runtime/; semantic_objects/
├── projects/                              [LOWERCASE ICC PROJECT/TOOL SCAFFOLDS]
├── tests/; validation/; dump/; historical_controllers/
└── .github/workflows/triangle-standalone-release.yml
```

**Important:** The `Resources/triangle/` and `Deployment/src/triangle/` split is intentional in the **current** builder. `Projects/` and lowercase `projects/` are distinct existing structures. ICC's runtime/tool-system source and historical/recovery records are in scope for classification, **not automatically eligible for public transfer**. Its README currently describes ICC runtime migration as not operational, distinct from the active educational application.



## Target architecture

### Personal-Tools (one primary repository)

```text
Personal-Tools/
├── README.md; CLAUDE.md                   [SINGLE TASK/OWNER ROUTER]
├── Applications/                          [ALL VERIFIED PUBLIC-ELIGIBLE APPLICATION SOURCE]
│   ├── Drawing Library/                   [APP/UI, CATALOGUE, TESTS, BUILD]
│   ├── Triangle Gallery/                  [INSPECTION UI; SHARED RENDERER CONSUMER]
│   ├── Triangles/                         [SINGLE CANONICAL 3D SOURCE, TESTS, BUILD]
│   ├── Exposure Therapy Workshop/         [WORKSHOP SOURCE, TESTS, BUILD]
│   └── Study Guide/                       [QUESTIONS, COMPANION, HOST, TESTS, BUILD]
│                                          [ONLY AFTER PRIVATE-TO-PUBLIC CLEARANCE]
├── Shared/                                [ONLY PROVEN SHARED SOURCE, NOT COPIES]
│   └── ...verified interfaces/components/data
├── Core/; Tools/; Tests/; Benchmarks/; ICC/ [KEEP/REHOME BY REAL CONSUMERS]
├── Maintenance/; Documentation/; Historical Records/
├── docs/                                  [STABLE GITHUB PAGES ROUTES + SVG AUTHORITY]
│   ├── index.html                         [LIBRARY PUBLIC ENTRY]
│   ├── Drawings/; Feedback/               [CANONICAL EDUCATIONAL ARTWORK]
│   ├── Artwork Index/; Artwork/           [INDEX + GENERATED COMPATIBILITY]
│   ├── App/; Catalogues/; Mappings/; Scripts/; Templates/; Workshops/
│   ├── Triangle Gallery.html              [GALLERY PUBLIC ROUTE]
│   ├── Exposure Therapy Workshop v1.2.html [WORKSHOP PUBLIC ROUTE]
│   └── Triangles/                         [QUALIFIED GENERATED PUBLIC OUTPUT]
├── .github/workflows/                    [INDEPENDENT APP/ARTWORK/TOOL GATES]
└── ...root execution entrypoints retained until consumer-safe relocation
```

**Architectural meaning:** `Applications/` groups actual applications as peers, **including Drawing Library, Triangle Gallery, Exposure Therapy Workshop, Triangles and Study Guide**. A named folder is a target, not evidence that it already exists. Shared code moves to `Shared/` only when its reuse is proven. The canonical SVG editing home stays in `docs/Drawings/` and `docs/Feedback/` unless a later independently justified migration changes it; generated compatibility URLs remain stable. An application may have a separate deployment, but not a competing source repository. No site is eliminated.

### ICC-System (private boundary)

```text
ICC-System/
├── README.md; CLAUDE.md                   [CLEAR TRANSITION / PRIVATE STATUS]
├── Migration/                             [TRANSFER LEDGER + PRIVACY DECISIONS]
├── ...untransferred private or independently governed ICC runtime/tool sources
├── ...retained history/rollback evidence where legally and operationally needed
└── ...existing Study Guide/Triangle sources ONLY UNTIL EACH CUTOVER IS VERIFIED
```

**Target disposition:** ICC-System is **not** a second active source for successfully migrated public applications. Once every eligible application and tool has moved and passed tests/live verification, retire redundant active code and cross-repository publication handoffs. Keep the private repository if it still owns secrets, private infrastructure, sensitive historical evidence or an independent ICC obligation; archive it only if its remaining responsibilities and rollback retention have been explicitly resolved. Do not force all private content into public Personal-Tools to achieve a cosmetically empty repository.



The target tree is **not** the current tree. Update the current tree immediately after each completed movement; remove target items once they become current, or keep the target as a compact statement of remaining differences. No separate historical 'before' tree is needed.

## Active phases

**Sequence: internal Personal-Tools moves → internal ICC-System moves → cross-repository moves.** Each phase must deliver an independently useful, complete physical change, not preparation alone. Trace consumers before moving; update imports, workflow paths, tests and README/AGENTS in the same change; qualify using authorised local/self-hosted computing; merge, publish where relevant, and verify. If an investigation shows a proposed movement has no benefit, record the keep decision and advance without inventing churn.

### Phase 1: Personal-Tools internal Gallery source grouping

**Movement:** Relocate the Gallery's editable [template](../../Applications/Triangle%20Gallery/Triangle%20Gallery.template), [presentation CSS](../../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css) and [builder](../../Applications/Triangle%20Gallery/Build%20Triangle%20Gallery.py) into `Applications/Triangle Gallery/`, with explicit build entrypoints and tests. Preserve `docs/Triangle Gallery.html` and the same qualified Triangle component. **Do not** move or delete the legacy [App adapter](../../docs/App/Triangle%20Animated%20Gallery.js) until its external consumers are verified; keep a compatibility path only for proven consumers.

**Independent benefit:** One discoverable Gallery source owner without changing the Triangle renderer's repository.

**Confirmation:** Positive/negative release-hash tests, responsive browser/gallery inspection, old public URL, object selection, rotation, source hashes, and unaffected Library/OBS routes. Keep the last qualified Gallery if a new candidate fails. **Implementation:** canonical files moved byte-identically; existing `docs/Build Library Site.py` now stages the canonical CSS and invokes the relocated builder. ICC-System's release workflow fetches a pinned historical template commit, so the pinned URL remains valid. **Acceptance remains pending** until publication and live checks pass.

### Phase 2: Personal-Tools internal Drawing Library source grouping and publication isolation

**Movement:** Group the **editable Library application, catalogue, build and validation sources** under `Applications/Drawing Library/` where consumer tracing supports it. Retain canonical educational SVGs at [Drawings](../../docs/Drawings/) and [Feedback](../../docs/Feedback/), and keep existing `docs/` compatibility URLs. Update [Build Library Site.py](../../docs/Build%20Library%20Site.py) and [Pages workflow](../../.github/workflows/publish-drawing-library.yml) to build from the new local source layout and to preserve the last qualified Gallery when publishing a Library-only change. Avoid duplicating editable sources.

**Independent benefit:** A clear Library source/output boundary plus artwork releases no longer blocked by unrelated unqualified Gallery candidates.

**Confirmation:** [source verification](../../.github/workflows/verify-library-sources.yml), [layout](../../.github/workflows/verify-library-layout.yml), [artwork mirror](../../.github/workflows/verify-artwork-mirror.yml), [live readback](../../.github/workflows/verify-library-live.yml), positive Library-only publication, deliberate invalid Gallery rejection, and unchanged live Gallery/Triangles.

### Phase 3: Personal-Tools internal tool and infrastructure source cleanup

**Movement:** Audit [Core](../../Core/), [Tools](../../Tools/), [ICC](../../ICC/), [Benchmarks](../../Benchmarks/), root batch entrypoints and [execution index](../Execution/README.md). Relocate **only** a verified cohesive tool source group whose consumers can be updated atomically; preserve active root execution paths where documented. If several independent groups exist, split this phase into one finished movement per group.

**Independent benefit:** Fewer misleading entrypoints without breaking working personal automation or runner routes.

**Confirmation:** Existing unit/CLI tests, real command invocations, workflow path references, README/AGENTS navigation and a rollback. No change to paid runner usage.

### Phase 4: ICC-System internal Study Guide and Triangle source disentanglement

**Movement:** Within the **private** ICC-System repository, consolidate the Triangle resource/scaffold source boundaries into an explicit application-owned layout and isolate Study Guide/Purple Book/Companion ownership **without transferring anything publicly yet**. Inspect [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json), [resource README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md), mixed tools/tests and Study Guide consumers. **Do not undo the intentional scaffold/resource split until a compatible build and both consumers pass.** Split this phase into separate complete moves if needed.

**Independent benefit:** The private applications become navigable and independently buildable even if the public migration is delayed.

**Confirmation:** Source ownership tests, Triangle browser/geometry/OBS checks, Study Guide startup and Companion/learner-state regression, manifest parity, self-hosted qualification and relevant current deployment readback. Preserve private rollback.

### Phase 5: ICC-System internal ICC runtime/tool-system grouping

**Movement:** Audit `architecture/`, `runtime/`, `integration/`, `semantic_objects/`, lowercase `projects/`, `Navigation/`, `validation/`, `Persistent Host Releases/` and historical/recovery areas against [ICC root README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and [Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Knowledge%20Web.md). Perform only verified, independently useful **internal** relocations that repair a concrete owner/consumer problem. Do not move sensitive history, unapproved runtime responsibilities or archival bundles as an assumed part of the Study Guide migration.

**Independent benefit:** Clear private infrastructure ownership and a tested classification of what can eventually be public.

**Confirmation:** ICC navigation, source-ownership and runtime/validation tests, operational route checks, rollback and an explicit public/private classification ledger. A justified keep decision is recorded, not falsely counted as a completed movement.

### Phase 6: Cross-repository Triangle application transfer

**Movement:** After private-source screening, transfer the **verified standalone Triangle application** from ICC-System into `Personal-Tools/Applications/Triangles/`, including its required source, manifest/build, tests and independent release workflow. Keep the existing [live Triangle route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) and [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html). Retire ICC's standalone cross-repository export only **after** the Personal-Tools release is qualified and live.

**Independent benefit:** Public Triangle source and publication share one repository; no ICC→Personal-Tools renderer handoff.

**Confirmation:** Source edit→build→hash qualification→Pages publication; live navigation, animations, OBS, Gallery inspection and rollback. Retain Study Guide functionality while its own move remains pending.

### Phase 7: Cross-repository Study Guide application transfer

**Movement:** Transfer only **public-cleared** Study Guide/Purple Book/Learning Companion application source, tests and deployment tooling into `Personal-Tools/Applications/Study Guide/`. Keep [the existing Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and its independent publication process. Integrate the approved Drawing Library artwork sync locally, preserving variation mapping, overrides and learner data. If privacy screening fails for any required component, isolate it behind a documented private boundary instead of publishing it.

**Independent benefit:** Study Guide and all visual applications have adjacent source ownership without forcing simultaneous deployment.

**Confirmation:** [artwork map](../../docs/Question%20Card%20Map%20v1.json), [linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), variation/conflict/idempotency tests, Study Guide startup, actual live site publication and learner-data/override preservation. Do not consume ChatGPT Sites publication merely to exercise an unrelated Triangle release.

### Phase 8: Cross-repository eligible ICC tools and final ownership closure

**Movement:** Transfer each independently cleared and genuinely useful ICC tool/infrastructure component into its appropriate Personal-Tools owner; split into separate completed phases as needed. Remove obsolete cross-repository adapters and duplicated editing authorities only after both old and new consumers are proven. Retain private or historically governed ICC material in the private repository. Update [Personal-Tools README](../../README.md), [CLAUDE](../../CLAUDE.md), [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md), [ICC README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and affected AGENTS/release instructions **in place**.

**Independent benefit:** A verified one-primary-repository architecture without losing private security boundaries or working applications.

**Confirmation:** Complete old→new ledger, no unexplained duplicate owners, both repository navigation checks, all affected application builds/tests, independently published live routes, private-history and rollback disposition, and explicit recorded final ICC-System status.



## Evidence and dependencies

The following is source evidence, not proof that every application has been browser-tested. File counts are snapshot figures and require refreshing after repository changes.

| Verified finding | Impact |
| --- | --- |
| [Personal-Tools recursive `main` tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main): approximately 6,629 tracked file paths at the inventory snapshot, 44 directory entries, maximum file depth 5. | Large canonical artwork folders dominate counts; do not equate file volume with duplicate architecture. |
| [ICC-System recursive `main` tree](https://github.com/thytabakman-jpg/ICC-System/tree/main): approximately 453 tracked file paths at the inventory snapshot, 67 directory entries, maximum file depth 8. | Existing source, tests and nested agent documentation are substantial. |
| [Library builder](../../docs/Build%20Library%20Site.py) invokes [Gallery builder](../../docs/Build%20Triangle%20Gallery.py). [Three verification workflows](../../.github/workflows/verify-library-sources.yml) also use the combined builder: [layout](../../.github/workflows/verify-library-layout.yml), [mirror](../../.github/workflows/verify-artwork-mirror.yml). | Phase 3 publication isolation needs a consumer-wide regression matrix, not one changed workflow. |
| [ICC standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) pins Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`; [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) checks the current template blob. | Check cross-repository template/receipt compatibility before changing release gates. |
| [Library live verification](../../.github/workflows/verify-library-live.yml) compares staged source revision and live output, including Triangle artifacts. | Preserve deterministic staging and revision readback. |
| [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [cross-origin browser test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) already exist. | Complete existing synchronization; do not invent a second pipeline. |
| [Study Guide source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [education inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) and [Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) already exist. | Reuse safeguards and distinguish lexical/static inventory from actual browser behaviour. |
| [Sync Library](../../docs/Sync%20Library%20v1.py), [Sync Artwork](../../docs/Sync%20Artwork%20v1.py), [Prepare Library](../../docs/Prepare%20Library%20v1.py) and [source verification](../../.github/workflows/verify-library-sources.yml) distinguish canonical originals from generated compatibility output. | Do not delete mirrors as apparent duplicates. |
| [Personal Tools ZIP release helper](../../Maintenance/library_release.py) and [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) serve **different** workflows. | Exclude them from visual-sites publishing and artwork synchronization repairs. |

**Migration implication:** The existing ICC-System Triangle source split and cross-repository standalone release are documented **current-state facts**, not a decision to preserve that ownership permanently. Their tests, dependency maps and workflow contracts are evidence to use when executing the planned file and repository move.

**Evidence limit:** Inventory figures reflect the earlier snapshot, not current live counts. Relevant source files were selectively inspected, not every file body or full Git history.


## Open questions and safeguards

- **Phase 1, Gallery:** Which template/CSS/builder imports and external URLs require updates? Does the pinned ICC Gallery template blob differ from the current source? Keep an invalid candidate rejected and the previous qualified Gallery available.
- **Phase 2, Drawing Library:** Which `docs/` JavaScript and Python files are canonical editable sources versus generated publication? Which compatibility paths have real consumers? Verify that Library-only publishing does not accept an invalid Gallery release.
- **Phase 3, tools:** Which root scripts are pinned active execution entrypoints? [Execution README](../Execution/README.md) records their distinct contracts; don't move them for visual symmetry.
- **Phase 4, private educational source:** Which Triangle runtime/scaffold/education/markup files are truly standalone-owned, Study Guide-owned or shared? Verify the [lexical dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) with real builds and browser tests.
- **Phase 5, ICC infrastructure:** What private/runtime/tool-system material is an independent governed project rather than an application migration candidate? What history must remain private?
- **Phase 6, public Triangles:** Can the complete renderer/build/test source be publicly imported without exposing private history, tokens or restricted material? Preserve OBS, hashes and Gallery behaviour.
- **Phase 7, public Study Guide:** Can all necessary source be publicly disclosed without exposing learner data, credentials or private operational records? What remains private? Confirm the existing [120-question/variation mapping evidence](../../docs/Job%203%20Evidence%20v1.md), live overrides and the on-demand sync contract before cutover.
- **Phase 8, closure:** Which eligible ICC tools merit actual movement, and which private ICC responsibilities make retaining the private repository necessary?
- **Release cadence:** Independent Gallery/Triangles/Library publication must never force a Study Guide ChatGPT Sites publication. Keep site URLs and source/release boundaries distinct even within one repository.

**Always preserve:** public-data/privacy gates, source hashes, approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.


## Definition of done

For each movement, establish canonical ownership and actual consumers, move the files, update every dependent path and existing documentation, pass positive and negative regression tests, merge into the intended main branch, publish where required and verify the live/operational route. Preserve rollback and privacy controls. **Never equate a successful commit with a successful deployment or a successful deployment with a browser test.**

**Living-document maintenance:** After completing a phase, edit this file **in place**: (1) refresh the current trees from the repository; (2) remove the finished phase and renumber unfinished phases starting at Phase 1; (3) refresh current source/owner links and remove stale questions and evidence; (4) revise the next action. Git and workflow history preserve prior movements, so do not accumulate completed-phase reports or historical folder diagrams here.

**Workshop status:** The canonical source is [Applications/Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). [Source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) passed. Independent browser readback of both public Workshop routes was **not** performed in this session; that is a verification limitation, **not a reason to re-run the completed migration as an active phase**.
