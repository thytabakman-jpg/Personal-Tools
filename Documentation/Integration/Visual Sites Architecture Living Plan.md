# Visual Sites Architecture: Living Execution Plan

**Mission:** Give every visual application one verified editing authority without breaking its existing website, consumers, private data, OBS use or rollback.

**Current position (audited 2026-12-31):** Drawing Library, Gallery, Workshop and standalone Triangles source transfers are recorded complete in their application contracts. The combined Study Guide is **not** migrated or live-verified. Its 36 public-reviewed files are already copied to Personal-Tools: 19 are confirmed pinned in ICC-System; public PR #72 moved archive model 09 into the 20-file public admission list, leaving 16 staged. ICC-System PR #82 is the pending private pin update.

**Next action: Job 2, finish the first private pin-admission qualification.** Begin with [archive model 09](../../Applications/Study%20Guide/Resources/purple-book/scripts/09-modules-archive-model.js). The private [source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py) already treats this as a canonical resource, and the [build manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/purple-book/manifest.json) consumes it. The current public and private Git blobs match (`b1087459213e80c92090f09ba0acfb33fe23d8b4`). Inspect the [private pin/mirror tool](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_mirror.py), qualify the change and admit only if checks pass. **Do not copy the 17 files again, change the live publisher or publish private data.**

**Stop rule:** A job counts as complete only when its specific exit evidence exists. If blocked, record the blocker and leave the job open; do not label a commit, a passing test or a queued workflow as a live release. Recheck source manifests and PR state before trusting the dated snapshot below.

## 1. Architecture at a glance

| Application | Edit here | Release authority | Transfer state |
| --- | --- | --- | --- |
| [Drawing Library](../../Applications/Drawing%20Library/README.md) | `Applications/Drawing Library/` builder; canonical SVGs in `docs/Drawings/` and `docs/Feedback/`; Library runtime originals in `docs/` | [Public Pages](https://thytabakman-jpg.github.io/Personal-Tools/) | Source ownership complete |
| [Triangle Gallery](../../Applications/Triangle%20Gallery/README.md) | `Applications/Triangle Gallery/` | [Gallery Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Source transfer complete |
| [Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/) | `Applications/Exposure Therapy Workshop/` | [Workshop Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) | Source transfer complete |
| [Standalone Triangles](../../Applications/Triangles/README.md) | `Applications/Triangles/` | [Standalone Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Source transfer complete; physical OBS Interact unverified |
| [Combined Study Guide](../../Applications/Study%20Guide/README.md) | Public-reviewed code in Personal-Tools; private code, datasets and build in [ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Existing private publisher](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) at [existing site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | **In progress; no verified cutover** |

**Non-negotiable boundaries:** Public Pages and the private Study Guide publisher are different release systems. Keep private question banks, learner records, component IDs, browser-saved state, OBS navigation, existing URLs, overrides, rollback and verified compatibility consumers intact. Never remove a mirror solely because it looks duplicated.

## 2. Current Study Guide evidence

| Question | Verified answer | Source to recheck |
| --- | --- | --- |
| Has the public source been copied? | **Yes. 36 reviewed files.** | [Inventory](../../Applications/Study%20Guide/owned-source.json) |
| What does the private build pin? | **19 modules at the previous private pin; 20 listed in the updated public manifest**, pinned to public revision `bfab32f8bf7d3bbdeba733973fedc249538572fc` at audit time. | [Admitted modules](../../Applications/Study%20Guide/modules.json), [private pin](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json) |
| What remains? | **16 staged public-reviewed files**, not yet pinned. All 17 matched the corresponding ICC-System Git blobs in the audit. | [Staged paths](../../Applications/Study%20Guide/staged-source.json) |
| What has merged? | [Public source/fixture PR #68](https://github.com/thytabakman-jpg/Personal-Tools/pull/68), [private boundary PR #76](https://github.com/thytabakman-jpg/ICC-System/pull/76), [private pin PR #77](https://github.com/thytabakman-jpg/ICC-System/pull/77), [workflow repair PR #78](https://github.com/thytabakman-jpg/ICC-System/pull/78), [public inventory PR #69](https://github.com/thytabakman-jpg/Personal-Tools/pull/69), [navigation repair PR #70](https://github.com/thytabakman-jpg/Personal-Tools/pull/70). | Each linked PR and its check history |
| Is the private integrated release live? | **Not established.** | [Private deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) and actual live read-back |

The original 17 staged files spanned bootstrap/host code, glue, HTML/CSS and archive/exam/repository/learning modules. **Important distinction verified against private `source_layout.py` and the Purple Book build manifest:** several staged scripts and markup/styles are **already physically admitted as canonical ICC-System resources and consumed by the existing build**, but they are **not yet admitted to the 19-entry public-source pin**. Physical build admission, public-source authority, and production publication are three different states. Their public copies are **not** proof of public-pin admission. The synthetic fixture uses invented data and cannot certify real private inputs. ICC-System remains the owner of private datasets, mixed modules, assembly and publication. Its intentional Triangle compatibility paths remain protected until their consumers are independently verified.

## 3. Jobs: each leaves a usable improvement

Jobs are **ordered by migration dependency**, not by the value of their outcomes. Job 3's workflow simplification can be performed independently of full Job 2 admission. Job 5's administrative cleanup can remove demonstrably obsolete material before publication, but final migration closure waits for Job 4.

### Job 1. Reconcile public source ownership

**State: Repair merged; fixture execution outstanding.**

- **Already delivered:** 36 = 20 public-listed for admission + 16 staged (private pin remains 19 until PR #82 merges); disjoint manifests, public/private blob comparison and new fixture assertions in [PR #69](https://github.com/thytabakman-jpg/Personal-Tools/pull/69).
- **Outstanding check:** Execute `node "Applications/Study Guide/test-integrated-fixture.mjs"` on the merged revision; record the result. This is a test confirmation, **not** a reason to repeat the source transfer.
- **Independent value:** Future agents can identify exact owners and avoid duplicate work.
- **Close when:** The updated fixture passes and the private production build remains unchanged. Until then, mark **repair merged, test unverified**, not fully complete.

### Job 2. Admit the remaining public-safe modules

**State: In progress. First evidence-backed candidate: `Resources/purple-book/scripts/09-modules-archive-model.js` (one-file group). This is a candidate for qualification, not an approved pin change.**

**Open first:** [staged paths](../../Applications/Study%20Guide/staged-source.json), [private source resolver](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/source_layout.py), [Purple Book build manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/src/purple-book/manifest.json), [private pin](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json), [source mirror tool](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_mirror.py), [private ownership tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py).

1. For archive model 09 (public inventory PR #72 merged; private pin PR #82 pending), confirm the existing manifest consumer, `PB.raw`/`PB.util`/`PB.storage` dependencies, exact public/private blob match and private data boundary. The module has no direct browser globals, and the invented-data fixture already exercises `PB.archiveModel`; these facts narrow the test scope but do not replace private qualification. Then classify the remaining 16 by actual imports, private host assumptions, source resolver ownership and output paths.
2. Select the smallest coherent dependency group with an identifiable private consumer. Classify every candidate as **admit**, **retain private** (with reason), or **defer** (with named blocker). A file being public does not automatically mean it is safe to pin.
3. For an admitted group, update the existing pin/mirror mechanism and affected consumer wiring, preserving original logical paths. Keep mixed private inputs in ICC-System.
4. Extend synthetic tests for that group; run relevant source, ownership, privacy and private build checks using authorised local/self-hosted Windows execution.
5. Merge the qualified group and update inventories to reflect the **actual** private pin. Repeat for remaining safe groups without recopying public files.

**Independent value:** Each merged pin-admission group establishes public source authority for code that the private build already consumes, while keeping the existing private assembly functional.

**Close when:** Every one of the original 17 staged paths has a verified **public-pinned / intentionally private / deferred** disposition, admitted groups pass private integration, and no private educational data enters the public repository. Do not confuse the private source resolver's resource admission with public-pin admission. A deferred path with a real blocker is reported, not silently counted as transferred.

### Job 3. Make qualification and release gates proportionate

**State: Partially repaired by [private PR #78](https://github.com/thytabakman-jpg/ICC-System/pull/78).**

1. Inspect the current workflow, required checks and release conditions. **Do not repeat** PR #78's Markdown-only trigger and superseded-run fixes.
2. Identify only demonstrably redundant checks. Preserve source integrity, privacy, reproducibility and release approvals.
3. Distinguish targeted development tests from full integrated release qualification.
4. Prove the relevant workflow path works on an authorised runner; document one unambiguous candidate-to-release route.

**Independent value:** Faster, clearer validation even if migration stops here.

**Close when:** A representative relevant change passes the intended checks and the required release protections remain intact.

### Job 4. Qualify, publish and verify the combined Study Guide

**State: Not verified complete. Depends on a qualified integrated build.**

1. Record exact public pin, private commit, candidate digest, live predecessor and rollback.
2. Compare the candidate to the predecessor: component IDs, educational artwork, 120-question/variation mappings, Companion and learner state, navigation, mirroring and OBS.
3. Use the **existing private publisher** and its required approval/reconciliation steps. Do not deploy through Personal-Tools Pages.
4. Read back the existing live URL; verify startup, intended changes, unaffected state and rollback.

**Independent value:** A functioning production Study Guide using the qualified source arrangement.

**Close when:** Exact live release identity and protected behaviour are verified. A build, PR or queued workflow alone does not close this job.

### Job 5. Remove obsolete migration administration

**State: Not complete. Scoped cleanup can happen earlier; final closure follows Job 4.**

1. Compare actual owners, pins, deployed release, consumers and navigation before editing instructions.
2. Remove or archive **verified obsolete** migration-only notes and unused editable copies; retain consumed compatibility routes.
3. Keep reusable Git migration and file-history techniques in the existing GitHub operations documentation, not duplicated in this plan.
4. Update local README/AGENTS instructions and this page with exact canonical owners, release identity and rollback.

**Independent value:** Less misleading documentation and fewer competing editing locations.

**Close when:** No known active navigation contradicts verified ownership, and the final release and rollback are documented. Never claim final closure before Job 4.

## 4. Technical entry points

| Task | Read this |
| --- | --- |
| Public application contract and invented-data tests | [Study Guide README](../../Applications/Study%20Guide/README.md), [AGENTS](../../Applications/Study%20Guide/AGENTS.md), [fixture](../../Applications/Study%20Guide/test-integrated-fixture.mjs) |
| Private pin, build and release | [Pin manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json), [deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), [qualification workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/study-guide-main-qualification.yml) |
| Artwork, variations and Companion | [Question Card Map](../../docs/Question%20Card%20Map%20v1.json), [source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) |
| Public visual application contracts | [Triangles](../../Applications/Triangles/README.md), [Gallery](../../Applications/Triangle%20Gallery/README.md), [Drawing Library](../../Applications/Drawing%20Library/README.md) |

## 5. Maintenance contract

After each merged and verified milestone, update **only** the dated current position, next action, affected job state and evidence. Recalculate 36/19/17 from the linked manifests; do not assume these counts remain true. Never treat documentation as stronger evidence than source, consumer graph, checks or live deployment. Keep implementation history in PRs and detailed release procedures in their owning READMEs.

Use existing local/self-hosted Windows execution where required; no paid hosted minutes without task-specific authorisation. Keep public and private release systems isolated. Preserve private datasets, saved learner state, public asset URLs, OBS and verified rollback. If a job cannot meet its exit evidence, name the exact blocker and leave it open.
