# Visual Sites Architecture: Living Execution Plan

**Status:** Phase 1 source move, source verification, Pages build and Pages deployment succeeded. Direct HTTP/browser readback of both Workshop URLs is not independently confirmed, so Phase 1 remains open for that last acceptance check.  
**Last reviewed:** 2026-12-31  
**Next action:** Complete direct live readback of both Workshop URLs for [Phase 1](#phase-1-personal-tools-internal-workshop-source-separation), then proceed to [Phase 2](#phase-2-personal-tools-internal-gallery-source-grouping).  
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

**Approved architectural direction (2026-12-31): consolidate the actual applications, shared code, educational artwork, tooling and their navigation under one primary repository, [Personal-Tools](../../README.md), subject to a mandatory private-to-public safety gate.** [ICC-System](https://github.com/thytabakman-jpg/ICC-System) is currently **private**; Personal-Tools is **public**. This is a physical ownership and hierarchy migration, not merely a deployment or documentation change. **No private ICC-System file is authorised for public transfer merely because consolidation is the goal.** Keep ICC-System active for its existing consumers and rollback until each verified transfer is complete. Preserve unrelated ICC governance and runtime obligations unless separately classified and approved for transfer.

**Ordering decision:** First make independently valuable, tested **internal moves within Personal-Tools**, then independently valuable, tested **internal moves within ICC-System**. Only after those have working builds, clear source owners, corrected documentation and preserved release paths, begin **cross-repository transfers** in small verified units. No phase is complete with only an inventory, empty folder, copied source, unmerged branch or unverified live release.

**The complete scope is larger than Study Guide and Triangles.** The inventory must include the [Drawing Library](../../docs/README.md), [Triangle Gallery](../../docs/Triangle%20Gallery.template), [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), [Exposure Therapy Workshop](../../docs/Exposure%20Therapy%20Workshop%20v1.2.html), [Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide), Personal Tools Python execution/ICC utilities, the ICC runtime and tool-system scaffolds, historical/recovery records, publishing workflows, and their actual dependencies. Do not conflate a live application, a generated public route, an infrastructure subsystem and a historical record. Discover additional applications through the full tracked trees and README/AGENTS routers before finalising their destinations.

| Existing experience | Live or operational boundary | Final ownership intent |
| --- | --- | --- |
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Primary presentation, navigation, geometry, animation and [OBS](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1) | Single canonical application source in Personal-Tools; public route unchanged. |
| [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Inspection of the **same** 3D model and renderer | Gallery application/interface in Personal-Tools; no duplicate object authority. |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | Inspect canonical educational SVGs for all learning guides | Personal-Tools; retain [Drawings](../../docs/Drawings/), [Feedback](../../docs/Feedback/) and generated compatibility routes until consumers are migrated. |
| [Exposure Therapy Workshop](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) | Separate published workshop application | Personal-Tools application source, same public URL. |
| [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | Questions, Purple Book, Learning Companion, learner state and ChatGPT Sites publication | Ultimately Personal-Tools source **only after public-source/privacy review**; deployment remains independent on its existing site. |
| [Personal Tools](../../Documentation/README.md) and [ICC/tool infrastructure](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) | Batch utilities, runtime, tool management, validation and historical governance | Classify separately: move eligible application/tool source, retain private/sensitive or independently governed infrastructure outside public Git history. No invented blanket move. |

**Non-negotiable invariants:** one editable authority per object/artwork/application; keep all existing sites; preserve Study Guide learner data, overrides and rollback; preserve Triangle OBS and keyboard navigation; preserve Library and Gallery links and artwork hashes; keep independent releases despite one repository; avoid paid/limited runners; preserve Git history and migration evidence. The Study Guide's current [artwork linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [live override contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) remain functional until a verified replacement is live.

**Security gate:** Inventory source, config, workflow permissions, embedded tokens, internal URLs, learner information, archives/bundles, historical commits and licences before *any* private-to-public transfer. A file's clean working-tree content is insufficient if its history would disclose secrets. Public migration may require a fresh sanitised source import without private Git history. If a component cannot safely be public, document the precise private boundary and use a minimal non-secret interface rather than forcing disclosure. This gate may alter the final disposition of ICC-System; do not promise to delete it before clearance.


## Current hierarchy and proposed target hierarchy

**Evidence boundary:** The **Current** trees below reflect tracked source paths on `main` after commit `91e7c1f`; they are selected hierarchy views, not a file-by-file audit. The historical pre-migration location is recorded in Phase 1's movement ledger. The **After** trees describe the desired final architecture, not completed changes. Application sources and generated public routes are deliberately distinct. Neither repository's current top-level folders may be discarded on the basis of naming alone.

### Current: Personal-Tools (public; after Phase 1 source movement)

```text
Personal-Tools/
├── README.md; CLAUDE.md
├── Applications/
│   └── Exposure Therapy Workshop/
│       └── Exposure Therapy Workshop v1.2.html [CANONICAL EDITABLE SOURCE]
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
    ├── Triangle Gallery.template; Triangle Gallery Presentation.css
    ├── Build Triangle Gallery.py; Build Library Site.py; Sync Library v1.py
    ├── Exposure Therapy Workshop v1.2.html [GENERATED IN SITE STAGING; NOT TRACKED]
    └── Triangles/                         [PUBLISHED OUTPUT, NOT CANONICAL SOURCE]
        ├── index.html; gallery.html; component.html; release.json
```

**Phase 1 movement ledger:** Before: tracked `docs/Exposure Therapy Workshop v1.2.html` (blob `1b68dc2d8a050086df2c9899f4847efe111d2b26`). Current: tracked `Applications/Exposure Therapy Workshop/Exposure Therapy Workshop v1.2.html` (same blob). The previous tracked path is absent from `main`. The site builder stages the root URL and Sync Library stages the `Workshops/` compatibility URL. This is a source migration, not a workshop redesign. **Source verification passed** in [run 53051717357](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357); [Pages publication run 53051717310](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) **completed successfully**, including staged URL parity, Jekyll resource verification and deployment. Direct HTTP/browser readback of the two live Workshop URLs remains unverified by the available tools. Do not mark the phase complete on source verification alone.

**Existing special case:** [`docs/App/AGENTS.md`](../../docs/App/AGENTS.md) correctly identifies [`Triangle Animated Gallery.js`](../../docs/App/Triangle%20Animated%20Gallery.js) as a legacy tracked exception. Its external consumers are unverified; do not delete it as a cosmetic cleanup. The earlier Hand Gesture Control one-file folder has already been retired; its complete [proposal](../Design%20Proposals/Hand%20Gesture%20Control%20Goal%20v1.md) is retained.

### Current: ICC-System (private; unchanged by Phase 1)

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

### After: Personal-Tools (one primary repository)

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

### After: ICC-System (transition, then private boundary)

```text
ICC-System/
├── README.md; CLAUDE.md                   [CLEAR TRANSITION / PRIVATE STATUS]
├── Migration/                             [TRANSFER LEDGER + PRIVACY DECISIONS]
├── ...untransferred private or independently governed ICC runtime/tool sources
├── ...retained history/rollback evidence where legally and operationally needed
└── ...existing Study Guide/Triangle sources ONLY UNTIL EACH CUTOVER IS VERIFIED
```

**Target disposition:** ICC-System is **not** a second active source for successfully migrated public applications. Once every eligible application and tool has moved and passed tests/live verification, retire redundant active code and cross-repository publication handoffs. Keep the private repository if it still owns secrets, private infrastructure, sensitive historical evidence or an independent ICC obligation; archive it only if its remaining responsibilities and rollback retention have been explicitly resolved. Do not force all private content into public Personal-Tools to achieve a cosmetically empty repository.

### Mandatory move ledger and per-movement acceptance

Before **each** movement, capture: `source path → destination path → canonical owner → actual consumers/imports → visibility/privacy → generated versus editable → required path/manifest/workflow updates → tests → publication/readback → rollback`. Record before/after trees for that scope. Preserve file content and relevant history; for private-to-public transfers, use only a reviewed sanitised import where history cannot safely follow.

A movement is **complete** only after source and consumer paths are updated, appropriate automated/browser tests pass on authorised local/self-hosted computing, the changes are merged into the intended `main`, affected sites are published if applicable, live routes and state are verified, and stale README/AGENTS text is repaired **in place**. Keep a working rollback. If no actual safe move is justified, document that decision and choose another phase; do not manufacture churn.


## Active phases

**Execution order: internal Personal-Tools movements → internal ICC-System movements → cross-repository movements.** Each phase is one bounded physical relocation or consolidation, not a research-only phase. The necessary dependency and privacy audit happens **inside the phase before moving**, and a phase can be split if its consumer graph reveals multiple independent cutovers. Every phase includes (1) baseline and rollback, (2) file movement, (3) same-change consumer/import/manifest/README/AGENTS repair, (4) positive and negative qualification, (5) merge, (6) independent publication if affected, (7) live or operational readback. Do not declare a phase complete from a commit alone.

### Phase 1: Personal-Tools internal Workshop source separation

**Movement:** Move the **editable source** for [Exposure Therapy Workshop v1.2.html](../../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html) into `Applications/Exposure Therapy Workshop/`, while retaining the exact public `docs/Exposure Therapy Workshop v1.2.html` route as a **generated or copied publication artifact**. Do not move the public URL or break links. First inspect its embedded assets, references and Pages staging mechanism; if a source move cannot be made safely without a build change, include that build change in this phase rather than leaving two editable copies.

**Independent benefit:** The first real application source/public-output boundary in Personal-Tools, without touching ICC-System or the other sites.

**Confirmation:** Rebuild reproducibly; verify source→published byte/content parity for BOTH the root Workshop URL and `Workshops/` compatibility URL, links and assets; verify Workshop live URL and unrelated Library/Gallery/Triangles routes; update [root router](../../README.md), [docs router](../../docs/README.md) and any workshop instructions. Keep prior public artifact for rollback. **Implementation record:** source blob `1b68dc2d8a050086df2c9899f4847efe111d2b26` moved without content edits; builder stages root output and existing Sync Library generates the compatibility URL. Source verification and the Pages build/deployment passed; independent direct live HTTP/browser readback and any additional local browser regressions are not yet verified. Do not mark phase complete until they are.

### Phase 2: Personal-Tools internal Gallery source grouping

**Movement:** After tracing consumers, relocate the Gallery's editable [template](../../docs/Triangle%20Gallery.template), [presentation CSS](../../docs/Triangle%20Gallery%20Presentation.css) and [builder](../../docs/Build%20Triangle%20Gallery.py) into `Applications/Triangle Gallery/`, with explicit build entrypoints and tests. Preserve `docs/Triangle Gallery.html` and the same qualified Triangle component. **Do not** move or delete the legacy [App adapter](../../docs/App/Triangle%20Animated%20Gallery.js) until its external consumers are verified; keep a compatibility path only for proven consumers.

**Independent benefit:** One discoverable Gallery source owner without changing the Triangle renderer's repository.

**Confirmation:** Positive/negative release-hash tests, responsive browser/gallery inspection, old public URL, object selection, rotation, source hashes, and unaffected Library/OBS routes. Keep the last qualified Gallery if a new candidate fails.

### Phase 3: Personal-Tools internal Drawing Library source grouping and publication isolation

**Movement:** Group the **editable Library application, catalogue, build and validation sources** under `Applications/Drawing Library/` where consumer tracing supports it. Retain canonical educational SVGs at [Drawings](../../docs/Drawings/) and [Feedback](../../docs/Feedback/), and keep existing `docs/` compatibility URLs. Update [Build Library Site.py](../../docs/Build%20Library%20Site.py) and [Pages workflow](../../.github/workflows/publish-drawing-library.yml) to build from the new local source layout and to preserve the last qualified Gallery when publishing a Library-only change. Avoid duplicating editable sources.

**Independent benefit:** A clear Library source/output boundary plus artwork releases no longer blocked by unrelated unqualified Gallery candidates.

**Confirmation:** [source verification](../../.github/workflows/verify-library-sources.yml), [layout](../../.github/workflows/verify-library-layout.yml), [artwork mirror](../../.github/workflows/verify-artwork-mirror.yml), [live readback](../../.github/workflows/verify-library-live.yml), positive Library-only publication, deliberate invalid Gallery rejection, and unchanged live Gallery/Triangles.

### Phase 4: Personal-Tools internal tool and infrastructure source cleanup

**Movement:** Audit [Core](../../Core/), [Tools](../../Tools/), [ICC](../../ICC/), [Benchmarks](../../Benchmarks/), root batch entrypoints and [execution index](../Execution/README.md). Relocate **only** a verified cohesive tool source group whose consumers can be updated atomically; preserve active root execution paths where documented. If several independent groups exist, split this phase into one finished movement per group.

**Independent benefit:** Fewer misleading entrypoints without breaking working personal automation or runner routes.

**Confirmation:** Existing unit/CLI tests, real command invocations, workflow path references, README/AGENTS navigation and a rollback. No change to paid runner usage.

### Phase 5: ICC-System internal Study Guide and Triangle source disentanglement

**Movement:** Within the **private** ICC-System repository, consolidate the Triangle resource/scaffold source boundaries into an explicit application-owned layout and isolate Study Guide/Purple Book/Companion ownership **without transferring anything publicly yet**. Inspect [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json), [resource README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md), mixed tools/tests and Study Guide consumers. **Do not undo the intentional scaffold/resource split until a compatible build and both consumers pass.** Split this phase into separate complete moves if needed.

**Independent benefit:** The private applications become navigable and independently buildable even if the public migration is delayed.

**Confirmation:** Source ownership tests, Triangle browser/geometry/OBS checks, Study Guide startup and Companion/learner-state regression, manifest parity, self-hosted qualification and relevant current deployment readback. Preserve private rollback.

### Phase 6: ICC-System internal ICC runtime/tool-system grouping

**Movement:** Audit `architecture/`, `runtime/`, `integration/`, `semantic_objects/`, lowercase `projects/`, `Navigation/`, `validation/`, `Persistent Host Releases/` and historical/recovery areas against [ICC root README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and [Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Knowledge%20Web.md). Perform only verified, independently useful **internal** relocations that repair a concrete owner/consumer problem. Do not move sensitive history, unapproved runtime responsibilities or archival bundles as an assumed part of the Study Guide migration.

**Independent benefit:** Clear private infrastructure ownership and a tested classification of what can eventually be public.

**Confirmation:** ICC navigation, source-ownership and runtime/validation tests, operational route checks, rollback and an explicit public/private classification ledger. A justified keep decision is recorded, not falsely counted as a completed movement.

### Phase 7: Cross-repository Triangle application transfer

**Movement:** After private-source screening, transfer the **verified standalone Triangle application** from ICC-System into `Personal-Tools/Applications/Triangles/`, including its required source, manifest/build, tests and independent release workflow. Keep the existing [live Triangle route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) and [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html). Retire ICC's standalone cross-repository export only **after** the Personal-Tools release is qualified and live.

**Independent benefit:** Public Triangle source and publication share one repository; no ICC→Personal-Tools renderer handoff.

**Confirmation:** Source edit→build→hash qualification→Pages publication; live navigation, animations, OBS, Gallery inspection and rollback. Retain Study Guide functionality while its own move remains pending.

### Phase 8: Cross-repository Study Guide application transfer

**Movement:** Transfer only **public-cleared** Study Guide/Purple Book/Learning Companion application source, tests and deployment tooling into `Personal-Tools/Applications/Study Guide/`. Keep [the existing Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and its independent publication process. Integrate the approved Drawing Library artwork sync locally, preserving variation mapping, overrides and learner data. If privacy screening fails for any required component, isolate it behind a documented private boundary instead of publishing it.

**Independent benefit:** Study Guide and all visual applications have adjacent source ownership without forcing simultaneous deployment.

**Confirmation:** [artwork map](../../docs/Question%20Card%20Map%20v1.json), [linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), variation/conflict/idempotency tests, Study Guide startup, actual live site publication and learner-data/override preservation. Do not consume ChatGPT Sites publication merely to exercise an unrelated Triangle release.

### Phase 9: Cross-repository eligible ICC tools and final ownership closure

**Movement:** Transfer each independently cleared and genuinely useful ICC tool/infrastructure component into its appropriate Personal-Tools owner; split into separate completed phases as needed. Remove obsolete cross-repository adapters and duplicated editing authorities only after both old and new consumers are proven. Retain private or historically governed ICC material in the private repository. Update [Personal-Tools README](../../README.md), [CLAUDE](../../CLAUDE.md), [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md), [ICC README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and affected AGENTS/release instructions **in place**.

**Independent benefit:** A verified one-primary-repository architecture without losing private security boundaries or working applications.

**Confirmation:** Complete old→new ledger, no unexplained duplicate owners, both repository navigation checks, all affected application builds/tests, independently published live routes, private-history and rollback disposition, and explicit recorded final ICC-System status.


## Evidence that changes the plan

The following is **source evidence from 2026-12-31**, not proof that tests or deployments passed.

| Verified finding | Impact |
| --- | --- |
| [Personal-Tools recursive `main` tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main): **6,629 tracked file paths**, 44 directory entries, maximum file depth 5. | Large canonical artwork folders dominate counts; do not equate file volume with duplicate architecture. |
| [ICC-System recursive `main` tree](https://github.com/thytabakman-jpg/ICC-System/tree/main): **453 tracked file paths**, 67 directory entries, maximum file depth 8. | Existing source, tests and nested agent documentation are substantial. |
| [Library builder](../../docs/Build%20Library%20Site.py) invokes [Gallery builder](../../docs/Build%20Triangle%20Gallery.py). [Three verification workflows](../../.github/workflows/verify-library-sources.yml) also use the combined builder: [layout](../../.github/workflows/verify-library-layout.yml), [mirror](../../.github/workflows/verify-artwork-mirror.yml). | Phase 3 publication isolation needs a consumer-wide regression matrix, not one changed workflow. |
| [ICC standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) pins Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`; [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) checks the current template blob. | Check cross-repository template/receipt compatibility before changing release gates. |
| [Library live verification](../../.github/workflows/verify-library-live.yml) compares staged source revision and live output, including Triangle artifacts. | Preserve deterministic staging and revision readback. |
| [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [cross-origin browser test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) already exist. | Complete existing synchronization; do not invent a second pipeline. |
| [Study Guide source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [education inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) and [Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) already exist. | Reuse safeguards and distinguish lexical/static inventory from actual browser behaviour. |
| [Sync Library](../../docs/Sync%20Library%20v1.py), [Sync Artwork](../../docs/Sync%20Artwork%20v1.py), [Prepare Library](../../docs/Prepare%20Library%20v1.py) and [source verification](../../.github/workflows/verify-library-sources.yml) distinguish canonical originals from generated compatibility output. | Do not delete mirrors as apparent duplicates. |
| [Personal Tools ZIP release helper](../../Maintenance/library_release.py) and [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) serve **different** workflows. | Exclude them from visual-sites publishing and artwork synchronization repairs. |

**Migration implication:** The existing ICC-System Triangle source split and cross-repository standalone release are documented **current-state facts**, not a decision to preserve that ownership permanently. Their tests, dependency maps and workflow contracts are evidence to use when executing the planned file and repository move.

**Inventory scope:** Both recursive trees were untruncated and account for **all 7,082 tracked paths** at the cited snapshots. Relevant documents, builders, tests and workflows were read selectively. **This was not a line-by-line semantic review of all 7,082 file bodies**, a complete Git history audit, a local build, or live-browser verification.

## Open questions and safeguards

- **Phase 1, Workshop:** Which external assets and scripts does the current HTML use, and how does Pages stage the unchanged public route after the editable source moves?
- **Phase 2, Gallery:** Which template/CSS/builder imports and external URLs require updates? Does the pinned ICC Gallery template blob differ from the current source? Keep an invalid candidate rejected and the previous qualified Gallery available.
- **Phase 3, Drawing Library:** Which `docs/` JavaScript and Python files are canonical editable sources versus generated publication? Which compatibility paths have real consumers? Verify that Library-only publishing does not accept an invalid Gallery release.
- **Phase 4, tools:** Which root scripts are pinned active execution entrypoints? [Execution README](../Execution/README.md) records their distinct contracts; don't move them for visual symmetry.
- **Phase 5, private educational source:** Which Triangle runtime/scaffold/education/markup files are truly standalone-owned, Study Guide-owned or shared? Verify the [lexical dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) with real builds and browser tests.
- **Phase 6, ICC infrastructure:** What private/runtime/tool-system material is an independent governed project rather than an application migration candidate? What history must remain private?
- **Phase 7, public Triangles:** Can the complete renderer/build/test source be publicly imported without exposing private history, tokens or restricted material? Preserve OBS, hashes and Gallery behaviour.
- **Phase 8, public Study Guide:** Can all necessary source be publicly disclosed without exposing learner data, credentials or private operational records? What remains private? Confirm the existing [120-question/variation mapping evidence](../../docs/Job%203%20Evidence%20v1.md), live overrides and the on-demand sync contract before cutover.
- **Phase 9, closure:** Which eligible ICC tools merit actual movement, and which private ICC responsibilities make retaining the private repository necessary?
- **Release cadence:** Independent Gallery/Triangles/Library publication must never force a Study Guide ChatGPT Sites publication. Keep site URLs and source/release boundaries distinct even within one repository.

**Always preserve:** public-data/privacy gates, source hashes, approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.

## Completion and replanning

After **each completed physical movement**:

1. Record source and destination paths, consumer updates, exact commit or merged PR, positive and negative tests, publication revision where applicable, and live or operational readback.
2. Recheck the complete architecture and privacy classification. Reorder or split only **remaining** phases based on new evidence; preserve completed history and do not silently switch the approved one-primary-repository goal.
3. Update the **before/after trees**, current owner links, README/AGENTS, release instructions and next action **in place**.
4. Mark complete only after the moved code is authoritative at the new location and its former path is retired or explicitly retained for a proven consumer. If publication is blocked, name the blocker and keep the phase open.
5. Do not start a cross-repository move until the internal-movement phases relevant to its source and destination are completed and verified. Public disclosure requires its own affirmative safety clearance.



### Completed outcomes

**Phase 1 (partially accepted):** Commit [91e7c1f](https://github.com/thytabakman-jpg/Personal-Tools/commit/91e7c1f785ab4d4a3519e3647949e813b198b6ba) moved the Workshop source with identical Git blob and repaired builder and ownership documentation. [Source verification 53051717357](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357) passed. [Publish Drawing Library 53051717310](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) passed, including the Pages deployment. [Hierarchy correction 2d3834b](https://github.com/thytabakman-jpg/Personal-Tools/commit/2d3834b391d6465086d7a4a4be5ec930352f285a) updated the current tracked-tree view. **Outstanding:** independent direct HTTP/browser readback of both Workshop URLs and any applicable visual regression; do not represent those as performed.

### Current next action

Complete the **last Phase 1 live acceptance**: directly fetch the [root Workshop URL](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) and the [Workshops compatibility URL](https://thytabakman-jpg.github.io/Personal-Tools/Workshops/Exposure%20Therapy%20Workshop%20v1.2.html), confirm both serve the correct byte-identical content and the Workshop functions in a browser. The source verification and Pages deployment already passed. Once direct readback is confirmed, mark Phase 1 complete and make [Phase 2](#phase-2-personal-tools-internal-gallery-source-grouping) the current work item; do not redo the move or change the final hierarchy.
