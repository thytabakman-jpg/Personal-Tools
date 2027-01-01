# Visual Sites Architecture: Living Execution Plan

**Status:** Stage 1 (Personal-Tools internal architecture) complete: previously qualified application source migrations remain intact; remaining tool/infrastructure groups have resolved KEEP decisions and the documentation navigation repair is merged. Stage 2 (ICC-System internal architecture) complete: ownership and private boundaries are classified, targeted repairs merged, and focused source qualification passed on main. Stage 3 (cross-repository source migration) is ACTIVE; its first phase is the public-eligible Triangle application transfer.
**Last updated:** 2027-01-01.  
**Next action:** Stage 3 Phase 1 Job 2: resolve rollback integrity failure from [run 53069328708](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53069328708), then complete the bounded execution checklist below. New candidate generation, public-data checks and full native browser suite passed; no final receipt or retained release candidate yet.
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



**Stage 2 ownership disposition (closed 2027-01-01):** [ICC PR #70](https://github.com/thytabakman-jpg/ICC-System/pull/70) established exact shared Companion data, renderer, SVG and host editor owners; [ICC PR #71](https://github.com/thytabakman-jpg/ICC-System/pull/71) recorded KEEP dispositions for private ICC infrastructure, reserved scaffold, historical recovery, navigation and host release assets in the [ICC Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Knowledge%20Web.md). The protected Triangle resource/scaffold split and the distinct uppercase educational/lowercase ICC projects are intentional, so no physical relocation was justified within the private repository. The [initial self-hosted source qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53057616687) passed. [ICC PR #72](https://github.com/thytabakman-jpg/ICC-System/pull/72) merged navigation-link repairs, Windows-safe Companion test cleanup and isolated focused source qualification at commit `dfe7bcbc03ce473c846766172cd9f259d1ca7d53`. The [PR qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53059213239) and [main qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53059388228) both passed. The private [navigation registry](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/repository-registry.json) distinguishes public/private repositories, [synchronizer](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) defaults to dry-run and fails closed on visibility drift, and [host-release manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Persistent%20Host%20Releases/manifest.json) references six retained files under `Persistent Host Releases/files/`. These files were confirmed present; their contents were not independently hash-recomputed in this closure. Take-5 remains the working ICC controller. **Stage 2 internal architecture is closed without a source move, runtime cutover or website deployment.** Browser/OBS live interaction, learner-data migration, host-service execution and full private-to-public disclosure screening are not certified by this stage; they remain scoped to the affected Stage 3 transfers and releases.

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

**Three stages, in order:** **Stage 1: Personal-Tools internal architecture**, **Stage 2: ICC-System internal architecture**, **Stage 3: cross-repository source migration**. Phases are independently useful units within a stage; stage boundaries are not individual phases. Stages 1 and 2 are closed; Stage 3 is active. Each justified physical change must include its consumers, tests, documentation, merge and relevant publication verification. If a proposed movement has no demonstrated benefit, record a definite keep decision and close that candidate rather than inventing churn.

**Two-horizon value gate (mandatory for Stage 3 changes):** A proposed move or in-place repair must deliver a concrete, independently verifiable benefit **now** and remain a coherent ownership decision in the **final target architecture after Stage 3**. Trace the anticipated arrival of Triangles, Study Guide and eligible ICC tools before approving placement. Reject temporary staging folders, speculative shared abstractions, cosmetic relocations, and changes that would predictably be reversed during cross-repository migration. For each MOVE or REPAIR IN PLACE decision, record the present defect, immediate measurable benefit, final owner/location, future consumers, migration compatibility, and tests. If either horizon fails, KEEP the current structure and document why. Do not delay a justified, durable repair merely because later stages are unfinished.

**Stage 1 disposition, verified against the current source and final target (2026-12-31):** No internal source relocation was warranted. The separate ownership boundaries remain useful after public-eligible applications migrate into `Applications/`; they do not imply an invented `Shared/` layer. Final group decisions:

| Group | Disposition | Present consumers and final-architecture reasoning |
|---|---|---|
| [Core](../../Core/) (10 modules) | **KEEP** | Shared reasoning primitives, semantic admission and collaboration; imported by Tools, ICC and host adapters. Remains shared infrastructure, not an application. The batch workflow and private batch pin specific source paths/hashes. |
| [Tools](../../Tools/) (26 reasoning/local-AI modules plus 5 resource-monitor/quiet-window scripts) | **KEEP** | Named native tool interfaces are imported by Core/goal_host, ICC callers, Maintenance, tests and batch/export workflows. They remain eligible tools, not a replacement application source. |
| [Resource-monitor group](../../Documentation/Resource%20Monitor%20Evaluation%20v1.md) (5 files within Tools) | **KEEP** | The read-only sampler, pure policy, cross-tool review and qualification experiment are documented as a bounded evaluation, not an installed persistent host service. The review uses exact Tools paths, portable export packages the evaluation and the quiet-window script resolves Tools/local_ai.py. A move to Maintenance would split the current evaluation contract, break known paths and provide no demonstrated two-horizon gain. Any future production monitor is a separate owner decision. |
| [ICC](../../ICC/) (controller + specification) | **KEEP** | Bounded controller imports Core semantic/finding support and is exercised by native tools/tests. This portable Personal-Tools ICC module is not proof that private ICC-System governance or history can be moved. Remains distinct from future application folders. |
| [Benchmarks](../../Benchmarks/) (2 files) | **KEEP** | Source-bound Goal evaluation and package identity remain distinct from production tools; portable export includes Benchmarks. No demonstrated competing application owner. |
| [Maintenance](../../Maintenance/README.md) (28 files) | **KEEP** | Host-side release, native execution, inventory and portfolio utilities have their own tests and operational guide; portfolio_runner imports Tools.architect and inventory classifies Tools/ICC paths. Remains host-side after migrations. |
| [Root execution](../Execution/README.md) (4 active files) | **KEEP** | The v1 adapter, v1.1 implementation, private batch and public request file are separately documented; private/public batch pins and workflow triggers require stable paths. |
| [Tests](../../Tests/) and [.github/workflows](../../.github/workflows/) | **KEEP** | Existing test/package/qualification consumers preserve the above ownership and paths; not competing canonical source groups. |
| [Tool documentation index](../README.md) | **REPAIR IN PLACE** | Added direct ownership/navigation for the monitor experiment, pure policy, quiet-window and host Maintenance boundary in [PR #55](https://github.com/thytabakman-jpg/Personal-Tools/pull/55), without changing runtime interfaces. This helps current navigation and remains valid after migration. |

**Qualification basis:** [Portable source export run 53056083792](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53056083792) and [persistent native execution run 53056083791](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53056083791) both completed successfully on the source-inventory update. Documentation repairs [#53](https://github.com/thytabakman-jpg/Personal-Tools/pull/53), [#54](https://github.com/thytabakman-jpg/Personal-Tools/pull/54) and [#55](https://github.com/thytabakman-jpg/Personal-Tools/pull/55) merged to main. No runtime code or pinned paths changed, so no new Windows execution or website deployment was required. **Limit:** External Windows invocations were not independently executed; this does not validate unobserved external consumers. The KEEP decisions intentionally preserve their current paths, avoiding a claim that unknown consumers were migrated. Git history provides rollback.

## Stage 3 cross-repository source migration (active)

Stages 1 and 2 are complete. Stage 3 is active, beginning with Phase 1; later phases remain pending and retain independent qualification, publication and verification. Each must be independently qualified, published and verified.

### Phase 1: Cross-repository Triangle application transfer (copy first, verify, then cut over)

**Architectural decision:** The intended permanent editable owner of the public-cleared Triangle application is `Personal-Tools/Applications/Triangles/`. The standalone presentation site remains the parent interactive Triangle experience; the Triangle Gallery inspects its qualified component; Drawing Library remains the canonical Study Guide SVG artwork inspector. No website is eliminated or merged. `docs/Triangles/` remains published output, not editable application source.

**Why this is a copy, not an immediate move:** The current ICC-System Triangle resources, protected scaffold and shared Companion read/render code also serve the combined Study Guide. Copy the public-eligible application into its intended new home **without deleting, moving, rewiring or freezing the ICC originals**. Keep the existing ICC standalone publishing and Study Guide paths operational while the new copy is built and verified. Temporary parallel source trees are a deliberate migration condition, not evidence of two permanent canonical owners. Do not require a pinned Study Guide consumer merely to complete the initial copy.

**Source and privacy boundary:** The [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [standalone builder](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/build_triangle_component.py), standalone manifest and shared Companion contract define the source set. **Do not blindly copy all files into the public repository.** Inspect originals for secrets, private research links, clinical/learner data and owner-only editing functionality. The existing builder removes editor capabilities and private references from *generated output*; public source requires equivalent source-level clearance. Copy a reviewed public-safe source variant where necessary. Keep private originals in ICC-System.

**Execution model:** Three bounded jobs, each independently beneficial if later work never happens. A completed job must leave a usable, tested, maintainable result in its permanent destination, without requiring the next job to recover value. Inventory, documentation and scaffolding are tasks within a deliverable job, not separate completion milestones. If a boundary cannot pass this stop-here test, combine it with the next dependent job instead of claiming artificial completion. Preserve existing qualified releases and rollback throughout.

1. **Job 1 — Copy and establish a working public Triangle application (qualified candidate; complete at the copy-first boundary).** Trace the exact manifest, Triangle resources, protected scaffold, Companion read/render interface, data and build dependencies; classify public-safe copies versus private retained sources. Copy the cleared Triangle application into `Applications/Triangles/` with the minimum required local builder and tests, adjusting source paths for the new location. Leave every ICC original and production consumer untouched. **Immediate benefit and finish line:** Personal-Tools contains a runnable, locally buildable standalone and component Triangle application that a developer can inspect, modify and test without checking out ICC-System; public-disclosure and functional smoke checks pass. This is an explicitly non-production migration candidate until cutover. An inventory, folder copy without a working build or untested source snapshot does not finish Job 1.
   **Job 1 qualification (2026-12-31):** PASS on the non-production [candidate branch](https://github.com/thytabakman-jpg/Personal-Tools/tree/stage3-triangles-copy-first/Applications/Triangles), exact tested revision `f7626fc6703573bee3cd311d2f0b152548e538f4`. [Self-hosted Windows run 53068173084](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53068173084) independently cloned public source, built both pages, passed generated-page checks and all 14 supplied browser checks (12 component, normal standalone and transparent OBS query). Source clearance was reviewed during copying; comprehensive release public-data qualification, portable regression suite, Gallery integration and physical OBS/live checks remain later-job work. Candidate remains unmerged and unpublished; ICC originals and production consumers remain unchanged. Next: Job 2, including integrating reusable qualification into Personal-Tools and merging only when safe.

2. **Job 2 — Independently prepare qualified releases in Personal-Tools (active).** Extend the working copy with Triangle-specific regression tests, public-data qualification, native Gallery integration, reproducible release receipts and authorised local/self-hosted Windows release preparation. Preserve the immutable Gallery template receipt and existing Pages URLs. Compare generated artifacts and explain intentional differences. **Immediate benefit and finish line:** Personal-Tools can independently build, test and stage a complete qualified Triangle release candidate with exact source revision and rollback candidate, even if the project stops before publication. **Do not change live Pages, disable the ICC export or alter Study Guide source ownership in this job.**
   **Job 2 execution checklist (authoritative):**
   - [x] Reuse existing native release builder, transport, catalogue, public-data gate and browser suite with local source paths. No permanent ICC build dependency.
   - [x] Generate standalone, component and Gallery from the same candidate revision and immutable Gallery template; public-data audit passes.
   - [x] Exercise native browser suite: 108 catalogue identities, 71 Gallery cards, isolated rendering, playback, normal standalone and OBS query. [Run 53069328708](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53069328708), candidate `347767ef27d61037e51a149a2d33fd7694752628`. Full run failed only at subsequent rollback hash verification.
   - [ ] Resolve rollback mismatch: compare canonical Git blob bytes, checkout bytes and existing receipt; distinguish Windows line-ending translation from actual stale or corrupted release. Use the existing immutable qualified release fallback if needed; never rewrite hashes to make mismatches pass.
   - [ ] Reconcile candidate with current main, preserving unrelated changes and production output. Review source closure, exact-byte reproducibility and intentional differences against existing release; remove obsolete migration-only tooling or redundant checks where safe.
   - [ ] Run the complete local release command on the final candidate using existing authorized Windows execution. Retain exact candidate artifacts, receipt, rollback revision and verified rollback bytes beyond temporary runner cleanup. Confirm existing Gallery consumer accepts the receipt and unchanged endpoint. No new publication infrastructure.
   - [ ] Merge the non-production source and reusable release tools safely, without changing published output; document tested revision, local invocation, rollback and Job 3 handoff. If merge changes build inputs, requalify the affected final revision. Close only when the release can be reproduced and retrieved independently.

   **Alternatives and decision:** Reusing the proven release machinery in Personal-Tools preserves existing contracts and reduces regression risk. Rewriting the system adds needless risk; retaining permanent ICC build dependence defeats ownership transfer; publishing now conflates qualification with cutover; adding another CI system has no demonstrated benefit. Use the existing ICC Windows runner only as a temporary execution host, or direct authorized Windows execution if unavailable. Job 2 ends with a usable non-production release capability, not live publication. Physical OBS and live URL checks remain Job 3.

3. **Job 3 — Controlled publishing and ownership cutover.** Publish the qualified Personal-Tools Triangle release through the existing Pages process; verify live navigation, animations, OBS `?obs=1`, Gallery inspection, unchanged URLs and rollback. Keep the combined Study Guide and its protected scaffold, Companion data, publisher, overrides and learner state working. Document the remaining ICC compatibility copy and a safe, read-only pinned refresh/retirement path for the later Study Guide migration; implement pinned consumption now only when it is proven safe and necessary for eliminating a competing Triangle release authority. **Immediate benefit and finish line:** Personal-Tools independently owns and publishes the public Triangle application, with a verified rollback and no ICC-to-Personal-Tools standalone export dependency. Only after successful verification retire the redundant ICC standalone publishing trigger. ICC may retain its working Study Guide compatibility copy until Stage 3 Phase 2; do not mislabel that copy as a second independently maintained public Triangle application.

**Why this division is durable:** Job 1 creates a real local application; Job 2 creates a real independent release capability; Job 3 creates a real independent live publication. Each benefit persists if the next job is cancelled. We do not introduce temporary abstractions or disturb the Study Guide to accelerate the copy.

**Phase 1 completion criteria:** All three independently useful job outcomes verified; public-safe Triangle application and independent Personal-Tools build/release; stable live Triangle/Gallery/OBS routes; rollback; no ICC standalone publishing dependency; Study Guide remains operational; remaining ICC compatibility ownership and Stage 3 Phase 2 retirement documented; relevant README/CLAUDE/AGENTS/Knowledge Web links updated **in place in both repositories** as actual ownership changes. No paid hosted runners, unnecessary infrastructure or extra generic CI gates. If source disclosure, build independence or safe cutover fails, keep the relevant job and Phase 1 open and preserve the old working system.

### Phase 2: Cross-repository Study Guide application transfer

**Movement:** Transfer only **public-cleared** Study Guide/Purple Book/Learning Companion application source, tests and deployment tooling into `Personal-Tools/Applications/Study Guide/`. Keep [the existing Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and its independent publication process. Integrate the approved Drawing Library artwork sync locally, preserving variation mapping, overrides and learner data. If privacy screening fails for any required component, isolate it behind a documented private boundary instead of publishing it.

**Independent benefit:** Study Guide and all visual applications have adjacent source ownership without forcing simultaneous deployment.

**Confirmation:** [artwork map](../../docs/Question%20Card%20Map%20v1.json), [linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), variation/conflict/idempotency tests, Study Guide startup, actual live site publication and learner-data/override preservation. Do not consume ChatGPT Sites publication merely to exercise an unrelated Triangle release.

### Phase 3: Cross-repository eligible ICC tools and final ownership closure

**Movement:** Transfer each independently cleared and genuinely useful ICC tool/infrastructure component into its appropriate Personal-Tools owner; split into separate completed phases as needed. Remove obsolete cross-repository adapters and duplicated editing authorities only after both old and new consumers are proven. Retain private or historically governed ICC material in the private repository. Update [Personal-Tools README](../../README.md), [CLAUDE](../../CLAUDE.md), [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md), [ICC README](https://github.com/thytabakman-jpg/ICC-System/blob/main/README.md) and affected AGENTS/release instructions **in place**.

**Independent benefit:** A verified one-primary-repository architecture without losing private security boundaries or working applications.

**Confirmation:** Complete old→new ledger, no unexplained duplicate owners, both repository navigation checks, all affected application builds/tests, independently published live routes, private-history and rollback disposition, and explicit recorded final ICC-System status.



## Evidence and dependencies

The following is source evidence, not proof that every application has been browser-tested. File counts are snapshot figures and require refreshing after repository changes.

| Verified finding | Impact |
| --- | --- |
| [Personal-Tools recursive `main` tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main): approximately 6,629 tracked file paths at the inventory snapshot, 44 directory entries, maximum file depth 5. | Large canonical artwork folders dominate counts; do not equate file volume with duplicate architecture. |
| [ICC-System recursive `main` tree](https://github.com/thytabakman-jpg/ICC-System/tree/main): approximately 453 tracked file paths at the inventory snapshot, 67 directory entries, maximum file depth 8. | Existing source, tests and nested agent documentation are substantial. |
| [Library builder](../../docs/Build%20Library%20Site.py) invokes [Gallery builder](../../docs/Build%20Triangle%20Gallery.py). [Three verification workflows](../../.github/workflows/verify-library-sources.yml) also use the combined builder: [layout](../../.github/workflows/verify-library-layout.yml), [mirror](../../.github/workflows/verify-artwork-mirror.yml). | Gallery publication isolation requires a consumer-wide regression matrix, not one changed workflow. |
| [ICC standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/triangle-standalone-release.yml) pins Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`; [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) checks the current template blob. | Check cross-repository template/receipt compatibility before changing release gates. |
| [Library live verification](../../.github/workflows/verify-library-live.yml) compares staged source revision and live output, including Triangle artifacts. | Preserve deterministic staging and revision readback. |
| [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [cross-origin browser test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) already exist. | Complete existing synchronization; do not invent a second pipeline. |
| [Study Guide source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [education inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) and [Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) already exist. | Reuse safeguards and distinguish lexical/static inventory from actual browser behaviour. |
| [Sync Library](../../docs/Sync%20Library%20v1.py), [Sync Artwork](../../docs/Sync%20Artwork%20v1.py), [Prepare Library](../../docs/Prepare%20Library%20v1.py) and [source verification](../../.github/workflows/verify-library-sources.yml) distinguish canonical originals from generated compatibility output. | Do not delete mirrors as apparent duplicates. |
| [Personal Tools ZIP release helper](../../Maintenance/library_release.py) and [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) serve **different** workflows. | Exclude them from visual-sites publishing and artwork synchronization repairs. |

**Migration implication:** The existing ICC-System Triangle source split and cross-repository standalone release are documented **current-state facts**, not a decision to preserve that ownership permanently. Their tests, dependency maps and workflow contracts are evidence to use when executing the planned file and repository move.

**Evidence limit:** ICC `main` has 453 tracked files at the Stage 2 closure snapshot, including 346 under `Projects/Study Guide/`; this is a source-tree count, not current live output. Relevant source files were selectively inspected, not every file body or full Git history.


## Open questions and safeguards

- **Stage 3 Phase 1, public Triangles:** Can the complete renderer/build/test source be publicly imported without exposing private history, tokens or restricted material? Preserve OBS, hashes and Gallery behaviour.
- **Stage 3 Phase 2, public Study Guide:** Can all necessary source be publicly disclosed without exposing learner data, credentials or private operational records? What remains private? Confirm the existing [120-question/variation mapping evidence](../../docs/Job%203%20Evidence%20v1.md), live overrides and the on-demand sync contract before cutover.
- **Stage 3 Phase 3, closure:** Which eligible ICC tools merit actual movement, and which private ICC responsibilities make retaining the private repository necessary?
- **Release cadence:** Independent Gallery/Triangles/Library publication must never force a Study Guide ChatGPT Sites publication. Keep site URLs and source/release boundaries distinct even within one repository.

**Always preserve:** public-data/privacy gates, source hashes, approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.


## Definition of done

For each movement, establish canonical ownership and actual consumers, move the files, update every dependent path and existing documentation, pass positive and negative regression tests, merge into the intended main branch, publish where required and verify the live/operational route. Preserve rollback and privacy controls. **Never equate a successful commit with a successful deployment or a successful deployment with a browser test.**

**Living-document maintenance:** After completing a phase, edit this file **in place**: (1) refresh the current trees from the repository; (2) remove the finished phase and renumber unfinished phases starting at Phase 1; (3) refresh current source/owner links and remove stale questions and evidence; (4) revise the next action. Git and workflow history preserve prior movements, so do not accumulate completed-phase reports or historical folder diagrams here.

**Recently confirmed publication:** The Gallery source is in [Applications/Triangle Gallery](../../Applications/Triangle%20Gallery/README.md); [canonical source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052314811) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052283209) passed. The owner opened the live Gallery and reported it was 'working relatively well'. This is positive smoke-test evidence, not a full mobile/OBS/browser regression; follow up on any specific defect without reopening the finished source relocation.\n\n**Workshop status:** The canonical source is [Applications/Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). [Source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) passed. Independent browser readback of both public Workshop routes was **not** performed in this session; that is a verification limitation, **not a reason to re-run the completed migration as an active phase**.
