# Visual Sites Architecture: Living Execution Plan

**Mission:** Give every visual application one verified editing authority without breaking its existing website, consumers, private data, OBS use or rollback.

**Current position (verified 2027-01-01):** All 36 previously public-reviewed Study Guide files are now explicitly pinned by Git blob in ICC-System. Public PRs #72 and #73 and private PRs #82 and #84 are merged. The final 16-file qualification [run 53085866823](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53085866823) passed. The public staged inventory is empty. The merged private pin points to public revision `e396855ab3ecdbda6a4a8e72e496d0af88bf1f35`. Post-merge public synthetic fixtures and private build/artifact checks passed in [run 53086408674](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53086408674). The post-merge full source qualification also passed in [run 53086281545](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53086281545). This source-pin migration changed no application source bytes and is not itself a production publication.

**Next action:** Source ownership, public fixture and private qualification are verified complete for the reviewed 36-file group. Job 4 remains a distinct live-release reconciliation task: inspect the actual deployed predecessor and source delta, select no-op or the existing private publisher as warranted, and verify exact live identity. Do not manufacture a new release for a pin-only change or assume unrelated unreleased source is already live.

**Stop rule:** A job counts as complete only when its specific exit evidence exists. If blocked, record the blocker and leave the job open; do not label a commit, a passing test or a queued workflow as a live release. Recheck source manifests and PR state before trusting the dated snapshot below.

**Current navigation:** [Public Triangles renderer, camera and release](../../Applications/Triangles/README.md) · [Terminal-object architecture](../../Applications/Triangles/Documentation/Terminal%20Object%20Audit.md) · [Gallery presentation](../../Applications/Triangle%20Gallery/README.md) · [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md). This living plan owns cross-application migration and private Study Guide reconciliation, not the public renderer's internal API or standalone release commands. Historical job evidence below is not a substitute for current source or live verification.

## 1. Architecture at a glance

| Application | Edit here | Release authority | Transfer state |
| --- | --- | --- | --- |
| [Drawing Library](../../Applications/Drawing%20Library/README.md) | `Applications/Drawing Library/` builder; canonical SVGs in `docs/Drawings/` and `docs/Feedback/`; Library runtime originals in `docs/` | [Public Pages](https://thytabakman-jpg.github.io/Personal-Tools/) | Source ownership complete |
| [Triangle Gallery](../../Applications/Triangle%20Gallery/README.md) | `Applications/Triangle Gallery/` | [Gallery Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Source transfer complete |
| [Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/) | `Applications/Exposure Therapy Workshop/` | [Workshop Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) | Source transfer complete |
| [Standalone Triangles](../../Applications/Triangles/README.md) | `Applications/Triangles/` | [Standalone Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Source transfer complete; physical OBS Interact unverified |
| [Combined Study Guide](../../Applications/Study%20Guide/README.md) | Public-reviewed code in Personal-Tools; private code, datasets and build in [ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Existing private publisher](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) at [existing site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | **Source transfer complete; live publication independently unverified** |

**Non-negotiable boundaries:** Public Pages and the private Study Guide publisher are different release systems. Keep private question banks, learner records, component IDs, browser-saved state, OBS navigation, existing URLs, overrides, rollback and verified compatibility consumers intact. Never remove a mirror solely because it looks duplicated.

## 2. Current Study Guide evidence

| Layer | Verified state | Evidence |
| --- | --- | --- |
| Public reviewed inventory | 36 files; all 36 listed for admission; 0 staged | [owned](../../Applications/Study%20Guide/owned-source.json), [modules](../../Applications/Study%20Guide/modules.json), [staged](../../Applications/Study%20Guide/staged-source.json) |
| Private exact source pin | 36 entries at public revision `e396855ab3ecdbda6a4a8e72e496d0af88bf1f35` | [private pin](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json), [PR #84](https://github.com/thytabakman-jpg/ICC-System/pull/84) |
| Qualification | Final 16-file qualification and post-merge public fixtures, private build and full source qualification all passed | [qualification run](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53085866823) |
| Private integrated live release | Not established as current; live publisher separate from source pin | [private deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) |

**Three distinct states:** physical build ownership in ICC-System, exact public source pin authority, and live ChatGPT Sites publication. The first two are verified for this 36-file reviewed group. The third requires independent live reconciliation. The private datasets and release host remain private. No application source bytes changed in the pin-admission operation.

## 3. Jobs: each leaves a usable improvement

**Scope of the remaining jobs:** Public standalone Triangles and its Gallery already have their own [current source and release authority](../../Applications/Triangles/README.md). The work below tracks the distinct public/private Study Guide source-pin, qualification, publication and migration-administration concerns. Historical run IDs document evidence at their dates, not an instruction to rebuild the public renderer.

Jobs are **ordered by migration dependency**, not by the value of their outcomes. Job 3's workflow simplification can be performed independently of full Job 2 admission. Job 5's administrative cleanup can remove demonstrably obsolete material before publication, but final migration closure waits for Job 4.

### Job 1. Reconcile public source ownership

**State: Complete for the reviewed 36-file inventory.** The 36 = 36 admitted + 0 staged partition is enforced by the public synthetic fixture. Both public invented-data fixtures and private ownership/build/artifact checks passed in [post-merge run 53086408674](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53086408674). The private full source qualification passed in [run 53086281545](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53086281545). These checks verify source admission, not live publication.

### Job 2. Admit the remaining public-safe modules

**State: Complete for the 36 reviewed files.** Public inventory PRs #72/#73 and private pin PRs #82/#84 merged. The final 16-file exact-byte, ownership and private build audit passed in run 53085526934; the expanded 36-file private source qualification passed in run 53085866823. No staged paths remain. Public source is admitted through the existing explicit mirror pin, while the physical private build paths remain unchanged. This is source ownership completion, not live publication.

### Job 3. Make qualification and release gates proportionate

**State: Relevant qualification route working. [Private PR #78](https://github.com/thytabakman-jpg/ICC-System/pull/78).**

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

**State: Active-navigation cleanup complete for the reviewed source migration; historical records retained in place and explicitly labelled. Final release/rollback reconciliation remains Job 4.**

1. Compare actual owners, pins, deployed release, consumers and navigation before editing instructions.
2. Label historical migration records as historical in place where they contain valuable provenance. Do not relocate files or break inbound links merely to create an archive folder. Retain consumed compatibility routes.
3. Keep reusable Git migration and file-history techniques in the existing GitHub operations documentation, not duplicated in this plan.
4. Update local README/AGENTS instructions and this page with exact canonical owners, release identity and rollback.

**Independent value:** Less misleading documentation and fewer competing editing locations.

**Close when:** No known active navigation contradicts verified ownership, and the final release and rollback are documented. The historical-document classification is complete for the reviewed Study Guide/Triangle records, but final closure awaits Job 4.

## 4. Technical entry points

| Task | Read this |
| --- | --- |
| Public application contract and invented-data tests | [Study Guide README](../../Applications/Study%20Guide/README.md), [AGENTS](../../Applications/Study%20Guide/AGENTS.md), [fixture](../../Applications/Study%20Guide/test-integrated-fixture.mjs) |
| Private pin, build and release | [Pin manifest](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json), [deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), [qualification workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/study-guide-main-qualification.yml) |
| Artwork, variations and Companion | [Question Card Map](../../docs/Question%20Card%20Map%20v1.json), [source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) |
| Public visual application contracts | [Triangles](../../Applications/Triangles/README.md), [Gallery](../../Applications/Triangle%20Gallery/README.md), [Drawing Library](../../Applications/Drawing%20Library/README.md) |

## 5. Maintenance contract

After each merged and verified milestone, update **only** the dated current position, next action, affected job state and evidence. Recalculate the owned/admitted/staged counts from the linked manifests; do not assume these counts remain true. Never treat documentation as stronger evidence than source, consumer graph, checks or live deployment. Keep implementation history in PRs and detailed release procedures in their owning READMEs.

For the public Personal-Tools Triangles release, use the existing standard GitHub-hosted Windows workflow or equivalent authorized free execution; inspect the current workflow and runner availability. Private ICC-System work follows its own documented runner and privacy requirements. No paid or limited computing without task-specific authorisation. Keep public and private release systems isolated. Preserve private datasets, saved learner state, public asset URLs, OBS and verified rollback. If a job cannot meet its exit evidence, name the exact blocker and leave it open.
