# Visual Sites Architecture: Living Execution Plan

**Status:** Stage 1 Phase 1 (Drawing Library source ownership and qualified Gallery publication isolation) completed, merged and published. Remaining work begins with internal Personal-Tools tools/infrastructure audit (now Phase 1).
**Last updated:** 2026-12-31.  
**Next action:** [Phase 1: Personal-Tools internal tool and infrastructure source cleanup](#phase-1-personal-tools-internal-tool-and-infrastructure-source-cleanup).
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
│   ├── Drawing Library/
│   │   ├── Build Library Site.py            [CANONICAL ISOLATED SITE BUILDER]
│   │   └── README.md                        [APP OWNER / MIGRATION BOUNDARY]
│   ├── Exposure Therapy Workshop/
│   │   └── Exposure Therapy Workshop v1.2.html [CANONICAL EDITABLE SOURCE]
│   └── Triangle Gallery/
│       ├── Triangle Gallery.template; Triangle Gallery Presentation.css
│       ├── Build Triangle Gallery.py       [CANONICAL GALLERY SOURCE]
│       └── README.md                       [OWNER AND RELEASE GUIDE]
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
    ├── Build Library Site.py              [COMPATIBILITY COMMAND WRAPPER]
    ├── Sync Library v1.py
    ├── Exposure Therapy Workshop v1.2.html [GENERATED IN SITE STAGING; NOT TRACKED]
    └── Triangles/                         [PUBLISHED OUTPUT, NOT CANONICAL SOURCE]
        ├── index.html; gallery.html; component.html; release.json
```

**Completed Drawing Library boundary (2026-12-31):** Canonical site builder lives in `Applications/Drawing Library/`; `docs/Build Library Site.py` is the compatibility wrapper. Library runtime/catalogue originals intentionally remain at stable `docs/` source paths after tracing their consumers. The site builder validates the candidate Gallery and, on failure, reconstructs and validates a qualified immutable Git-pinned Gallery artifact (including its historical CSS). Source verification run `53054498162` passed the deliberately invalid Gallery test; Pages publication `53054502050` succeeded; live asset readback `53054771265` and browser regression `53054771270` passed. Phase closed, not a pending migration.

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

**Three stages, in order:** **Stage 1: Personal-Tools internal architecture**, **Stage 2: ICC-System internal architecture**, **Stage 3: cross-repository source migration**. Phases are independently useful units within a stage; stage boundaries are not individual phases. Finish and verify every active Stage 1 phase before starting Stage 2, and finish Stage 2 before Stage 3. Each justified physical change must include its consumers, tests, documentation, merge and relevant publication verification. If a proposed movement has no demonstrated benefit, record a definite keep decision and close that candidate rather than inventing churn.

**Two-horizon value gate (mandatory for every Stage 1 change):** A proposed move or in-place repair must deliver a concrete, independently verifiable benefit **now** and remain a coherent ownership decision in the **final target architecture after Stages 2 and 3**. Trace the anticipated arrival of Triangles, Study Guide and eligible ICC tools before approving placement. Reject temporary staging folders, speculative shared abstractions, cosmetic relocations, and changes that would predictably be reversed during cross-repository migration. For each MOVE or REPAIR IN PLACE decision, record the present defect, immediate measurable benefit, final owner/location, future consumers, migration compatibility, and tests. If either horizon fails, KEEP the current structure and document why. Do not delay a justified, durable repair merely because later stages are unfinished.

**Stage 1 completion gate:** For every remaining `Core/`, `Tools/`, `ICC/`, `Benchmarks/`, `Maintenance/` and root execution source group, establish actual ownership and consumers, then record exactly one disposition: **KEEP** (correctly owned, with evidence), **MOVE** (demonstrable ownership/navigation defect and an atomic consumer-safe relocation), or **REPAIR IN PLACE** (a concrete defect best fixed without moving). Do not leave groups as indefinite relocation candidates. Complete any justified repairs and their focused regression/CLI/workflow checks, merge them to `main`, and verify any affected publication. Update this living plan in place with the verified current tree and ownership links; close Stage 1 only after all dispositions are resolved. No site publication is required for a tools-only change that does not affect a published site. Do not use paid or limited runner minutes.

### Phase 1: Personal-Tools internal tool and infrastructure source cleanup

**Stage:** 1 of 3 (Personal-Tools internal architecture). This is the only remaining active Stage 1 phase. It must finish before the ICC-System internal phases. The destination is the [target architecture](#target-architecture), not a temporary intermediate layout.

**Outcome:** Establish a definitive, evidence-based disposition for every cohesive Personal-Tools tool/infrastructure group and complete any durable repairs on `main`. A justified KEEP is a successful disposition, not a failed migration. A list of candidates or documentation-only audit is not phase completion.

#### Work package 1: Freeze actual ownership and consumers

1. Read the [root README](../../README.md), [root CLAUDE](../../CLAUDE.md), [Personal Tools documentation](../README.md), [Knowledge Web](../Knowledge%20Web.md), [execution index](../Execution/README.md), [Maintenance guide](../../Maintenance/README.md), applicable AGENTS files, tests and workflow instructions. Respect documented design decisions before diagnosing a defect.
2. Inventory tracked source under [Core](../../Core/), [Tools](../../Tools/), [ICC](../../ICC/), [Benchmarks](../../Benchmarks/), [Maintenance](../../Maintenance/), [Tests](../../Tests/), root batch entrypoints and relevant `.github/workflows/`. Distinguish portable reasoning modules, ICC controller, benchmark fixtures, host-side maintenance, Windows resource-monitor/qualification utilities and externally invoked entrypoints.
3. For each cohesive group, trace static and dynamic imports, file/path strings, CLI calls, test fixtures, package/build manifests, workflows, README/AGENTS/Knowledge Web links and known external consumers. Record what is verified versus unknown. A filename resemblance is not evidence of duplication or obsolescence.

**Output:** A current, reviewable ownership/consumer matrix tied to actual paths and evidence. Keep it in this living plan until Stage 1 closes; do not create a competing permanent architecture authority.

**Initial repository evidence (2026-12-31, partial; not a final disposition matrix):** The current tracked tree contains 10 `Core/` files, 31 `Tools/` files, 2 `ICC/` files, 2 `Benchmarks/` files, 28 `Maintenance/` files and 78 `Tests/` files. The [public batch workflow](../../.github/workflows/Public%20Batch%20v1.yml) and [private batch entrypoint](../../Private%20Batch%20v1.py) contain exact `Tools/` and `Core/` file/hash pins; the [portable export workflow](../../.github/workflows/portable-source-export.yml) packages these groups and references `Tools/Resource Monitor Evaluation v1.ps1` by path. The [quiet-window qualification script](../../Tools/Quiet%20Window%20Qualification%20v1.ps1) resolves `Tools/local_ai.py` by checkout-relative path. The [resource-monitor review](../../Tools/Resource%20Monitor%20Review%20v1.py) imports native reasoning tools and ICC and refers to the three resource-monitor files by their `Tools/` paths. These are verified direct consumers, **not evidence that relocation is approved**. Before any resource-monitor movement, trace remaining specifications, Windows invocations, tests, packaging, and any external callers; determine whether moving only host-side samplers while keeping policy/review interfaces would create a worse split. Root batch entrypoints remain protected by the [execution index](../Execution/README.md). No code movement or qualification is claimed by this initial inventory.

**Additional verified consumer constraints:** `Maintenance/portfolio_runner.py` imports `Tools.architect` and pins its own `Maintenance/portfolio_runner.py` path; `Maintenance/capability_inventory.py` classifies `Tools/` and `ICC/` paths explicitly. `Core/goal_host.py` imports `Tools.goal`. `Tests/test_local_ai.py` imports `Tools.local_ai` and exercises ICC and native tools. `Tests/test_continuity_resource.py` and `Tests/test_continuity_icc.py` import native `Tools/` interfaces. The [Knowledge Web](../Knowledge%20Web.md) already links the current tool, Core and host-side owners. These references further support retaining current public paths unless a concrete defect is demonstrated. **Qualification status:** a `main` push triggered portable-source-export run [53056083792](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53056083792), observed in progress; it is not counted as passed. Persistent-native-execution run [53056083791](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53056083791) completed successfully. Neither run by itself proves Windows resource-monitor external consumers or all Stage 1 dispositions. No source relocation is approved by this evidence.

#### Work package 2: Decide against both architectural horizons

For every group, record exactly one **KEEP**, **MOVE** or **REPAIR IN PLACE** disposition. The decision must name: current owner/path; present defect or reason to keep; verified consumers; immediate benefit and test; expected final owner/path after the arrival of Triangles, Study Guide and eligible ICC tools; migration compatibility; risk/rollback; and unresolved external consumers.

**Mandatory two-horizon gate:** A MOVE or REPAIR IN PLACE is permitted only when it is **independently beneficial now** and **still coherent in the final architecture**. Reject speculative `Shared/` abstractions, cosmetic grouping, temporary staging folders and movements that later migration would predictably undo. An unknown external consumer blocks deleting its current supported path until resolved. No requirement to manufacture a move when the existing boundary is correct.

**Known starting hypotheses, not approved moves:**
- `Core/` and `Tools/` have separate documented reasoning responsibilities; inspect before altering.
- `ICC/icc.py` is a bounded controller; `Benchmarks/` contains evaluation fixtures. Their distinction is intentional unless consumer evidence contradicts it.
- `Maintenance/` is host-side. The Windows resource-monitor and quiet-window scripts in `Tools/` merit consumer tracing, **not automatic relocation**.
- The root `Batch Execution v1.py`, `Batch Execution v1.1.py`, `Private Batch v1.py` and `Public Batch v1.json` are active, distinct entrypoints under the [execution contract](../Execution/README.md). Preserve their exact paths unless a fully traced, durable improvement passes both horizons.

#### Work package 3: Execute bounded, independently useful repairs

For each approved MOVE or REPAIR IN PLACE, make one complete change: source, imports, CLI callers, workflows, tests, packaging, README/AGENTS/Knowledge Web navigation and any required compatibility route. Avoid speculative forwarding layers; retain compatibility only for an identified live consumer. If there are multiple independent repairs, finish and verify one before starting the next. Do not modify Drawing Library, Gallery, Workshop, Triangles or Study Guide canonical source merely to satisfy a tools-folder reorganisation.

#### Work package 4: Qualify, merge and verify

1. Run the smallest sufficient existing focused unit and CLI tests for each affected group; verify real documented invocation paths and affected workflow selectors. Run broader regression only where the change warrants it.
2. Confirm unchanged external/public entrypoints, published routes, canonical artwork and generated mirrors. A tools-only change does not require a website deployment. If publication is affected, use its existing qualified release process and verify live behaviour.
3. Use only authorised free/local/self-hosted computing, never paid or limited runner minutes. Do not add new gates, workflows or infrastructure without demonstrated necessity.
4. Merge qualified changes into `main`; reread `main` to verify the resulting paths and references. Preserve rollback through Git history and existing releases. Report failures or unknown consumers explicitly rather than declaring success.

#### Work package 5: Close Stage 1 and hand off Stage 2

Check that every inventoried group has a final KEEP/MOVE/REPAIR IN PLACE decision, every approved repair is merged and verified, no broken references remain, and the resulting Personal-Tools layout makes sense both now and after the planned migrations. Update the **current** tree, ownership links and phase navigation in this living plan **in place**. Remove this completed active phase, renumber the remaining phases starting at 1, set the next action to ICC-System internal Study Guide/Triangle disentanglement, and mark Stage 1 closed. Historical commits/PRs are the audit trail; do not retain a stale active-phase checklist.

**Stop condition:** If a real consumer, privacy boundary, runner qualification or publication dependency blocks one repair, isolate and report that blocker; finish unrelated safe repairs without falsely marking Stage 1 complete.

### Phase 2: ICC-System internal Study Guide and Triangle source disentanglement

**Movement:** Within the **private** ICC-System repository, consolidate the Triangle resource/scaffold source boundaries into an explicit application-owned layout and isolate Study Guide/Purple Book/Companion ownership **without transferring anything publicly yet**. Inspect [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/triangle/manifest.json), [resource README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/README.md), [dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md), mixed tools/tests and Study Guide consumers. **Do not undo the intentional scaffold/resource split until a compatible build and both consumers pass.** Split this phase into separate complete moves if needed.

**Independent benefit:** The private applications become navigable and independently buildable even if the public migration is delayed.

**Confirmation:** Source ownership tests, Triangle browser/geometry/OBS checks, Study Guide startup and Companion/learner-state regression, manifest parity, self-hosted qualification and relevant current deployment readback. Preserve private rollback.

### Phase 3: ICC-System internal ICC runtime/tool-system grouping

**Movement:** Audit `architecture/`, `runtime/`, `integration/`, `semantic_objects/`, lowercase `projects/`, `Navigation/`, `validation/`, `Persistent Host Releases/` and historical/recovery areas against [ICC root README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and [Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Knowledge%20Web.md). Perform only verified, independently useful **internal** relocations that repair a concrete owner/consumer problem. Do not move sensitive history, unapproved runtime responsibilities or archival bundles as an assumed part of the Study Guide migration.

**Independent benefit:** Clear private infrastructure ownership and a tested classification of what can eventually be public.

**Confirmation:** ICC navigation, source-ownership and runtime/validation tests, operational route checks, rollback and an explicit public/private classification ledger. A justified keep decision is recorded, not falsely counted as a completed movement.

### Phase 4: Cross-repository Triangle application transfer

**Movement:** After private-source screening, transfer the **verified standalone Triangle application** from ICC-System into `Personal-Tools/Applications/Triangles/`, including its required source, manifest/build, tests and independent release workflow. Keep the existing [live Triangle route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) and [Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html). Retire ICC's standalone cross-repository export only **after** the Personal-Tools release is qualified and live.

**Independent benefit:** Public Triangle source and publication share one repository; no ICC→Personal-Tools renderer handoff.

**Confirmation:** Source edit→build→hash qualification→Pages publication; live navigation, animations, OBS, Gallery inspection and rollback. Retain Study Guide functionality while its own move remains pending.

### Phase 5: Cross-repository Study Guide application transfer

**Movement:** Transfer only **public-cleared** Study Guide/Purple Book/Learning Companion application source, tests and deployment tooling into `Personal-Tools/Applications/Study Guide/`. Keep [the existing Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and its independent publication process. Integrate the approved Drawing Library artwork sync locally, preserving variation mapping, overrides and learner data. If privacy screening fails for any required component, isolate it behind a documented private boundary instead of publishing it.

**Independent benefit:** Study Guide and all visual applications have adjacent source ownership without forcing simultaneous deployment.

**Confirmation:** [artwork map](../../docs/Question%20Card%20Map%20v1.json), [linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), variation/conflict/idempotency tests, Study Guide startup, actual live site publication and learner-data/override preservation. Do not consume ChatGPT Sites publication merely to exercise an unrelated Triangle release.

### Phase 6: Cross-repository eligible ICC tools and final ownership closure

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

- **Phase 1, Drawing Library:** Which `docs/` JavaScript and Python files are canonical editable sources versus generated publication? Which compatibility paths have real consumers? Verify that Library-only publishing does not accept an invalid Gallery release.
- **Phase 2, tools:** Which root scripts are pinned active execution entrypoints? [Execution README](../Execution/README.md) records their distinct contracts; don't move them for visual symmetry.
- **Phase 3, private educational source:** Which Triangle runtime/scaffold/education/markup files are truly standalone-owned, Study Guide-owned or shared? Verify the [lexical dependency map](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/TRIANGLE_DEPENDENCY_MAP.md) with real builds and browser tests.
- **Phase 4, ICC infrastructure:** What private/runtime/tool-system material is an independent governed project rather than an application migration candidate? What history must remain private?
- **Phase 5, public Triangles:** Can the complete renderer/build/test source be publicly imported without exposing private history, tokens or restricted material? Preserve OBS, hashes and Gallery behaviour.
- **Phase 6, public Study Guide:** Can all necessary source be publicly disclosed without exposing learner data, credentials or private operational records? What remains private? Confirm the existing [120-question/variation mapping evidence](../../docs/Job%203%20Evidence%20v1.md), live overrides and the on-demand sync contract before cutover.
- **Phase 7, closure:** Which eligible ICC tools merit actual movement, and which private ICC responsibilities make retaining the private repository necessary?
- **Release cadence:** Independent Gallery/Triangles/Library publication must never force a Study Guide ChatGPT Sites publication. Keep site URLs and source/release boundaries distinct even within one repository.

**Always preserve:** public-data/privacy gates, source hashes, approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.


## Definition of done

For each movement, establish canonical ownership and actual consumers, move the files, update every dependent path and existing documentation, pass positive and negative regression tests, merge into the intended main branch, publish where required and verify the live/operational route. Preserve rollback and privacy controls. **Never equate a successful commit with a successful deployment or a successful deployment with a browser test.**

**Living-document maintenance:** After completing a phase, edit this file **in place**: (1) refresh the current trees from the repository; (2) remove the finished phase and renumber unfinished phases starting at Phase 1; (3) refresh current source/owner links and remove stale questions and evidence; (4) revise the next action. Git and workflow history preserve prior movements, so do not accumulate completed-phase reports or historical folder diagrams here.

**Recently confirmed publication:** The Gallery source is in [Applications/Triangle Gallery](../../Applications/Triangle%20Gallery/README.md); [canonical source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052314811) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052283209) passed. The owner opened the live Gallery and reported it was 'working relatively well'. This is positive smoke-test evidence, not a full mobile/OBS/browser regression; follow up on any specific defect without reopening the finished source relocation.\n\n**Workshop status:** The canonical source is [Applications/Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). [Source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) passed. Independent browser readback of both public Workshop routes was **not** performed in this session; that is a verification limitation, **not a reason to re-run the completed migration as an active phase**.
