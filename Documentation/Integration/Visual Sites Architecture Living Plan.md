# Visual Sites Architecture: Living Execution Plan

**Status:** Stages 1 and 2 complete. Stage 3 active: the standalone Triangle public ownership cutover is operationally complete; the remaining phases are Study Guide application transfer and eligible ICC tools/final closure. Physical OBS Interact acceptance remains an explicitly unverified device-level check.
**Last updated:** 2027-01-01.  
**Next action:** Confirm the merged preparatory Job 3 main qualification, then begin Study Guide source transfer Job 1: pinned disclosure review and a buildable public-safe application with original synthetic fixtures. Preparatory Jobs 1 and 2 are complete and Job 3 is merged at the exact passed PR tree.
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
│   │   │   ├── triangle/                  [STUDY GUIDE COMPATIBILITY TRIANGLE RESOURCES]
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
└── ...private host and Study Guide workflows (standalone export retired)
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

Stages 1 and 2 are complete. Stage 3 is active; the completed Triangle cutover has been removed from the active phases, and the remaining phases are renumbered. Each must be independently qualified, published and verified.

**Completed standalone Triangle transfer:** [Personal-Tools application](../../Applications/Triangles/README.md) is now the canonical public source. [PR #66](https://github.com/thytabakman-jpg/Personal-Tools/pull/66) promoted the four exact qualified assets from [run 53071056378](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53071056378); [Pages publication](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53072941330), [live asset verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53073139918), and [browser regression](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53073140020) passed. Live Gallery showed source revision `a6d6fb870aad89bb8d9ee9167ac04f2d67df8906`; normal navigation, object inspector and OBS query smoke checks passed. Study Guide opened directly and Companion opened; exact live release/component vector and study Companion defaults matched before and after. No learner answer was entered. ICC standalone and temporary transfer workflow triggers were retired at [private commit 252b652](https://github.com/thytabakman-jpg/ICC-System/commit/252b6522798ef45fc8dab889a30226d217bf9d35). Private compatibility source and Study Guide publisher remain intact; [post-retirement Study Guide source qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53073385338) passed the full existing build, worker syntax, ownership, focused regression and navigation checks. Rollback is the exact prior Git release at `2fe960f3c51f8d3a02857347bffe39d3feaa8780`; its artifact hashes passed qualification. Physical OBS Interact was not tested; the device-level check is retained as an acceptance limitation, not an additional source migration.

### Phase 1: Cross-repository Study Guide application transfer

**Concrete execution boundary:** The current Study Guide manifest declares 21 JSON datasets; `Resources/shared/data/companion-tabs.json` and server-only pedagogy records are additional content owners. The Purple Book original assessment, learning/feedback/case banks, embedded concepts data and Companion records must remain private unless disclosure rights and privacy clearance are established. The default plan is therefore to separate reviewed application code from private content and owner-only deployment configuration, retain the private data in ICC-System, and use the existing private build/publisher boundary. Do not copy the entire private project or expose production credentials, private URLs or learner state. The current `source_layout.py` resolves fixed and admitted resources and rejects duplicate owners; preserve component identities and adapt that resolver only with explicit tests.

**Initial source screening (not clearance):** At private revision `252b6522798ef45fc8dab889a30226d217bf9d35`, the recursive tree identifies the 21 manifest JSON owners, shared Companion records, server pedagogy assets, and 244 code/markup/style/script files. A lexical screen of those files (one transient read failure recovered) flagged 28 authentication-related and 123 state-related files, and the 1.56 MB `Resources/purple-book/scripts/11-concepts-data.js` contains embedded educational records. These flags indicate review priorities, not secrets or approved disclosure. Default private: all 21 JSON inputs, shared tab records, embedded concepts payload, server pedagogy inputs, production hosting/plugin configuration and any fixtures containing real content. Review auth/host/editor code and remaining source individually; no production content has been copied publicly. Prefer a private assembly of exact existing logical component paths using public-reviewed code plus private data over a second runtime or a new publishing service; compare the assembled build to its private predecessor before changing the live release. Preserve existing `source_layout.py` identity and duplicate-owner checks. Use genuinely synthetic fixtures for any public build, and keep the old combined build operational until integration succeeds.

### Preparatory architecture repair (implemented; final main confirmation pending)

**Evidence basis:** ICC main `252b6522798ef45fc8dab889a30226d217bf9d35`; Personal-Tools main `b6726d84f511f04fb928e2b5089a822f60e61816`. The Study Guide project has 346 tracked files (244 code/markup/style/script, 68 Markdown, 33 JSON, one other), approximately 27.0 MB. The current Resources/Deployment division is deliberate: editable/admitted components and fixed host mechanisms have different delivery contracts. A reference scan of 293 source/document/workflow files below 500 KB and targeted readings of larger/mixed components support the dispositions below; this is not a full disclosure audit or new runtime qualification.

| Candidate | Finding and disposition |
| --- | --- |
| Former standalone release machinery | **REPAIR / RETIRE.** The old private branch-verification workflow checks out two historical commits, not current main. Six private standalone tools form a historical release cluster: `build_triangle_component.py`, `build_native_gallery_preview.py`, `check_triangle_component.py`, `qualify_triangle_library_release.py`, `qualify_triangle_public_export.py`, `triangle_release_catalogue.py`. The old historical workflow and internal tools/docs reference the cluster; no current combined build or Study Guide qualification consumer was found in the scanned references. The public Triangles builder now owns the active release. Retire the old request and historical trigger only after confirming remaining on-demand consumers; preserve their exact historical Git paths in pinned documentation. **Confirmed defect:** the foundation-integrity workflow's exact SUPPORT_FILES set requires the already-retired `triangle-standalone-release.yml`; one missing required support file exists in the current tree. Reconcile the list, do not weaken admission. |
| Shared Triangle renderer | **REPAIR with parity proof, then retire duplicate editing source.** Of 68 corresponding public/private Triangle or shared files, 67 have identical Git blob IDs; the sole differing file is `data/visuals.json`: exactly 16 detail-object source-link values differ. The remaining public-only files are the read-only Companion script and public-scope Companion records. Preserve those variants and private records, rather than replacing the combined app wholesale. The scan identified 31 private tests/tools with direct Triangle resource-path references. In addition, `refresh_components.py` uses historical `git show` and logical blob comparisons; a simple filesystem symlink or directory deletion would break those contracts. |
| Embedded educational data | **TARGETED REPAIR only if useful.** `Resources/purple-book/scripts/11-concepts-data.js` is about 1.56 MB and combines authored concept/people/case/visual records with executable rendering. It is admitted as a single logical component and accessed by `svg_resource.py` for exact named SVG editing; historical refresh tests cover its identity. Separate code and private record ownership only with byte-preserving assembly and named-slot edit parity. If not feasible, retain the whole component privately as the smallest safe unit; migration does not require exposing it. |
| Host/worker/editor/learner state | **KEEP.** Fixed implementations are already organized in `Deployment/src/host` and shared contracts in `Deployment/src/shared`; the browser storage layer, host sync, context bridge, component store, publisher and glue are intentionally coupled. Preserve endpoint names, storage schemas, authorization, live component identities and deployment flow. Do not introduce another host service or cosmetic split. |
| Data bank, artwork and tests | **KEEP.** 21 manifest data owners, the shared tab records, server pedagogy assets and all real content stay private by default. The Drawing Library remains the canonical artwork source. The flat current test layout preserves workflow invocations; three explorations have explicit qualification-tool consumers, so they are not dead merely because they are under explorations. |

**Execution order, each job independently useful:**

1. **Complete: obsolete private standalone release retirement and foundation repair.** [PR #73](https://github.com/thytabakman-jpg/ICC-System/pull/73), qualified [PR](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53076542694) and [main Study Guide](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53076657829), removed only six superseded standalone tools, a historical pinned trigger and inert request. All 154 non-document private source/resource blobs remained identical. The first foundation run exposed the root README status-marker mismatch; corrected label without changing meaning and [strict foundation check passed](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53076747163). Historical exact source remains at private commit `252b6522798ef45fc8dab889a30226d217bf9d35`. No deployment.
2. **Complete: one canonical editable Triangle renderer.** [ICC PR #74](https://github.com/thytabakman-jpg/ICC-System/pull/74) was merged at `16d44374702238b657a49f613e1acb891e5b7fd3` after the [self-hosted source qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53077188026) passed source ownership, local build, focused regressions, navigation, artifact contracts and clean-source checks. The 67 identical existing private paths are tracked generated compatibility mirrors pinned to public revision `7a5ccc5ec1956b1cdf462ae3e7259fc9ef8ca384`, with explicit hash verification and refresh from a verified public checkout. No application source path or byte was changed by this PR; the private data/Companion variants and current build remain intact. The physical mirrors remain until their consumers are removed safely during migration. No deployment. A separate before/after binary artifact comparison and device-level live acceptance were not performed; the existing build and artifact-contract checks passed. The first main qualification exposed a Windows checkout path-casing difference; [PR #75](https://github.com/thytabakman-jpg/ICC-System/pull/75) corrected Git path spelling without weakening hash validation. The corrected [PR](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53077528755) and [main qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53077708623) passed.
3. **Implemented and qualified; merged tree verified; main confirmation running:** [ICC PR #76](https://github.com/thytabakman-jpg/ICC-System/pull/76) merged at `45815762bb2338e02d3480b5d64ca95859545699`. The contract enumerates 26 private logical inputs and defines original synthetic fixture scenarios; all real data remains at the existing private paths. The mixed module stays wholly private: its embedded array reconstructs byte-for-byte, and a named SVG edit round-trips with unchanged component identity. Qualification exposed a pre-existing CRLF slot-parser defect; the offline editor now accepts LF/CRLF without normalising surrounding bytes, with exact offset regressions. The [qualified PR](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53077973423) passed private ownership, local build, named SVG, historical refresh, Companion editor, variation, references, navigation and artifact checks. The merged tree has no difference from the qualified head, and all application source and authored resource bytes remain unchanged across the mirror/private-input prep. [Main confirmation](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53078386543) is in progress. No release or public content transfer occurred. Runnable synthetic fixtures and reviewed public application are the next migration job, not a claimed result of this prep.

**Alternative comparison:** A blind copy/move is rejected because it permanently reproduces 67 exact files, risks publishing private content and breaks historical lookup. Wholesale folder renaming is rejected because Resources/Deployment is an existing operational admission boundary. A new shared framework/rewrite is rejected: it would add runtime coupling and diverging release authority without an independently proven need. Prefer a narrowly scoped, deterministic pinned compatibility assembly that reuses existing tests and the existing private publishing boundary. If the exact assembly cannot qualify without disproportionate changes, retain private compatibility source temporarily, and complete the consumer cutover alongside the Study Guide migration rather than writing a second source architecture.

**Job sequence:** (1) Review source at a pinned Git revision; establish a buildable public-safe application with synthetic fixtures and explicit private-data inputs, preserving the current production application. (2) Prove a private integrated build using the same actual data/overrides, component IDs, artwork sync, question variations, and live predecessor; qualify the existing deployment route independently. (3) Perform controlled publication to the existing Study Guide, verify mirroring and learning state, then retire duplicate code and route editing to the new owner; keep private data and publisher authority where necessary. Each job must deliver an independently useful working result; no production cutover until the prior results are verified.

**Movement:** Transfer only **public-cleared** Study Guide/Purple Book/Learning Companion application source, tests and deployment tooling into `Personal-Tools/Applications/Study Guide/`. Keep [the existing Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and its independent publication process. Integrate the approved Drawing Library artwork sync locally, preserving variation mapping, overrides and learner data. If privacy screening fails for any required component, isolate it behind a documented private boundary instead of publishing it.

**Independent benefit:** Study Guide and all visual applications have adjacent source ownership without forcing simultaneous deployment.

**Confirmation:** [artwork map](../../docs/Question%20Card%20Map%20v1.json), [linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), variation/conflict/idempotency tests, Study Guide startup, actual live site publication and learner-data/override preservation. Do not consume ChatGPT Sites publication merely to exercise an unrelated Triangle release.

### Phase 2: Cross-repository eligible ICC tools and final ownership closure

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
| [Retired historical ICC standalone workflow](https://github.com/thytabakman-jpg/ICC-System/blob/e875f08ed9f74ee099c5e571afc7a12d6d48342c/.github/workflows/triangle-standalone-release.yml) pins Gallery template commit `85765d5e26aa261b5c0da4a3c69549e9dc74746f`; [Gallery builder](../../docs/Build%20Triangle%20Gallery.py) checks the current template blob. | Check cross-repository template/receipt compatibility before changing release gates. |
| [Library live verification](../../.github/workflows/verify-library-live.yml) compares staged source revision and live output, including Triangle artifacts. | Preserve deterministic staging and revision readback. |
| [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py) and [cross-origin browser test](../../Maintenance/Study%20Guide%20Library%20Link%20v1.py) already exist. | Complete existing synchronization; do not invent a second pipeline. |
| [Study Guide source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py), [education inventory](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/inventory_education.py) and [Gallery browser test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_triangle_gallery_browser.py) already exist. | Reuse safeguards and distinguish lexical/static inventory from actual browser behaviour. |
| [Sync Library](../../docs/Sync%20Library%20v1.py), [Sync Artwork](../../docs/Sync%20Artwork%20v1.py), [Prepare Library](../../docs/Prepare%20Library%20v1.py) and [source verification](../../.github/workflows/verify-library-sources.yml) distinguish canonical originals from generated compatibility output. | Do not delete mirrors as apparent duplicates. |
| [Personal Tools ZIP release helper](../../Maintenance/library_release.py) and [ICC repository directory sync](https://github.com/thytabakman-jpg/ICC-System/blob/main/Navigation/sync_repository_directory.py) serve **different** workflows. | Exclude them from visual-sites publishing and artwork synchronization repairs. |

**Migration implication:** The ICC-System Triangle source split remains a private Study Guide compatibility boundary; the public standalone release now uses Personal-Tools source. Their tests, dependency maps and workflow contracts are evidence to use when executing the planned file and repository move.

**Evidence limit:** ICC `main` has 453 tracked files at the Stage 2 closure snapshot, including 346 under `Projects/Study Guide/`; this is a source-tree count, not current live output. Relevant source files were selectively inspected, not every file body or full Git history.


## Open questions and safeguards

- **Stage 3 Phase 1, public Study Guide:** Can all necessary source be publicly disclosed without exposing learner data, credentials or private operational records? What remains private? Confirm the existing [120-question/variation mapping evidence](../../docs/Job%203%20Evidence%20v1.md), live overrides and the on-demand sync contract before cutover.
- **Stage 3 Phase 2, closure:** Which eligible ICC tools merit actual movement, and which private ICC responsibilities make retaining the private repository necessary?
- **Release cadence:** Independent Gallery/Triangles/Library publication must never force a Study Guide ChatGPT Sites publication. Keep site URLs and source/release boundaries distinct even within one repository.

**Always preserve:** public-data/privacy gates, source hashes, approved artwork, learner state, live overrides, rollback, OBS, published URLs, and the distinction between **committed**, **qualified**, **deployed** and **live-verified**.


## Definition of done

For each movement, establish canonical ownership and actual consumers, move the files, update every dependent path and existing documentation, pass positive and negative regression tests, merge into the intended main branch, publish where required and verify the live/operational route. Preserve rollback and privacy controls. **Never equate a successful commit with a successful deployment or a successful deployment with a browser test.**

**Living-document maintenance:** After completing a phase, edit this file **in place**: (1) refresh the current trees from the repository; (2) remove the finished phase and renumber unfinished phases starting at Phase 1; (3) refresh current source/owner links and remove stale questions and evidence; (4) revise the next action. Git and workflow history preserve prior movements, so do not accumulate completed-phase reports or historical folder diagrams here.

**Recently confirmed publication:** The Gallery source is in [Applications/Triangle Gallery](../../Applications/Triangle%20Gallery/README.md); [canonical source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052314811) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53052283209) passed. The owner opened the live Gallery and reported it was 'working relatively well'. This is positive smoke-test evidence, not a full mobile/OBS/browser regression; follow up on any specific defect without reopening the finished source relocation.\n\n**Workshop status:** The canonical source is [Applications/Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). [Source verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717357) and [Pages deployment](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53051717310) passed. Independent browser readback of both public Workshop routes was **not** performed in this session; that is a verification limitation, **not a reason to re-run the completed migration as an active phase**.
