# Visual Sites Architecture: Living Execution Plan

**Verified baseline:** 2026-12-31 repository audit. **Status:** Standalone Triangles, Triangle Gallery, Drawing Library and Exposure Therapy Workshop source-ownership transfers are complete according to their linked application contracts; Study Guide public-source transfer is partially admitted into the private build. Production Study Guide migration is **not** complete or live-verified.

**Current next job:** Job 2, admit the 17 already-public-reviewed Study Guide files into the private pinned build by dependency group. Do **not** copy them again. First trace their private consumers, source graph, host coupling and disclosure boundaries. Use the current Git revisions rather than trusting this status sentence after future changes.

**Purpose:** A short execution router with independently useful jobs, verified ownership and completion gates. Completed implementation detail belongs in the linked PRs and source contracts, not a second migration diary.

## 1. Target and protected boundaries

One canonical editable owner for each public-safe application component; keep the existing production routes and compatibility consumers until verified replacement.

| Application | Canonical source | Publication authority | Current assessment |
| --- | --- | --- | --- |
| [Drawing Library](../../Applications/Drawing%20Library/README.md) | Public site builder in `Applications/Drawing Library/`, SVG originals in `docs/Drawings/` and `docs/Feedback/`, Library runtime originals in `docs/` | [Public Pages](https://thytabakman-jpg.github.io/Personal-Tools/) | Source ownership repaired; individual live behaviour requires release-specific verification |
| [Triangle Gallery](../../Applications/Triangle%20Gallery/README.md) | `Applications/Triangle Gallery/` | [Gallery Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Source transfer complete; preserve legacy URL consumers |
| [Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/) | `Applications/Exposure Therapy Workshop/` | [Workshop Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) | Source transfer complete |
| [Standalone Triangles](../../Applications/Triangles/README.md) | `Applications/Triangles/` | [Standalone Pages route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Source transfer complete; physical OBS Interact unverified |
| [Combined Study Guide](../../Applications/Study%20Guide/README.md) | Reviewed public-safe source in Personal-Tools; private datasets, mixed modules and assembly in [ICC-System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Existing private Study Guide publisher](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) and [live URL](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) | **In progress; no verified production cutover** |

Public Pages publishing is not private Study Guide publishing. Preserve private question banks, learner records, component IDs, saved state, existing URLs, browser/OBS behaviour, overrides, rollback, historical source identities and required protections. Do not delete an apparent mirror without tracing its consumers.

## 2. Verified Study Guide source boundary

- [Public reviewed inventory](../../Applications/Study%20Guide/owned-source.json): **36** files, already present in Personal-Tools.
- [Public admitted module list](../../Applications/Study%20Guide/modules.json): **19** files; [private pin](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json) confirms **19** source entries pinned to public revision `bfab32f8bf7d3bbdeba733973fedc249538572fc`.
- [Public staged source list](../../Applications/Study%20Guide/staged-source.json): **17** reviewed public files not yet admitted into that private pin. At the 2026-12-31 audit, all 17 matched their ICC-System counterparts by Git blob identity. This is historical comparison evidence, **not** a live synchronisation guarantee.
- The 17 include bootstrap/host, shell glue, HTML/CSS, archive/exam, repository and learning modules. A synthetic fixture consuming one of them does not imply the production private build consumes the public copy.
- [Public PR #68](https://github.com/thytabakman-jpg/Personal-Tools/pull/68) established reviewed source and invented-data fixtures. [Private PR #76](https://github.com/thytabakman-jpg/ICC-System/pull/76) established the assembly boundary; [private PR #77](https://github.com/thytabakman-jpg/ICC-System/pull/77) merged the 19-module pin and qualification; [private PR #78](https://github.com/thytabakman-jpg/ICC-System/pull/78) reduced qualification workflow friction. [Public PR #69](https://github.com/thytabakman-jpg/Personal-Tools/pull/69) merged the 36 = 19 + 17 inventory and its assertions.
- [Public PR #70](https://github.com/thytabakman-jpg/Personal-Tools/pull/70) repaired six stale root/navigation references and passed its checks. These are documentation repairs, **not** Study Guide release evidence.
- ICC-System `Projects/Study Guide/Resources/` retains authored private data and compatibility resources; `Deployment/` owns assembly, tests, hosting and release. The intentional Triangle `Resources/triangle/` and `Deployment/src/triangle/` split and its pinned compatibility consumers remain out of scope for deletion. The enumerated private educational input boundary remains private.

**Evidence rule:** A merged PR, passing source test, completed workflow, published Pages artifact and verified live Study Guide release are distinct states. Reinspect exact refs and live release before claiming the last two.

## 3. Five independently valuable jobs

### Job 1: Reconcile reviewed public source ownership

**Status: Ownership inventory repair merged; full fixture execution not independently verified in this audit.**

- [x] Compare the reviewed inventory with the admitted group and staged group.
- [x] Verify the 17 staged public file blobs against their private counterparts at audit time.
- [x] Record the 36 = 19 + 17 nonoverlapping ownership boundary and update application navigation.
- [x] Add manifest-partition and file-existence assertions to the invented-data integrated fixture.
- [ ] Confirm the updated fixture assertions actually pass on the merged revision.

**Independent benefit:** No duplicate transfer work, explicit ownership and a mechanically checked inventory. **Exit:** Verify the updated synthetic fixture passes; the existing private production build remains unchanged. Fixture confirmation can accompany Job 2 without reopening the completed ownership repair.

### Job 2: Admit staged source into the private build

**Status: Not complete.** The 17 staged files are already public; admission, not copying, is the remaining work.

1. Trace the actual private source graph, host/worker coupling, consumers, disclosure status and exact revisions of each staged file.
2. Group by safe dependency boundaries (for example exam/repository/learning logic versus markup, styles and combined shell glue); retain mixed/private integrations behind ICC-System ownership.
3. Extend the existing private pin and compatibility mirror mechanism only for approved groups; preserve logical paths and historical lookup.
4. Extend invented-data tests for affected modules; run scoped tests and the complete private build on authorised local/self-hosted Windows execution.
5. Merge each independently qualified group; update the ownership lists only when the actual private pin changes.

**Independent benefit:** Each admitted group eliminates another competing editable private copy while preserving a functioning build. **Exit:** All approved public-safe files are pinned or explicitly excluded with a verified private-owner rationale; no unreviewed private data is exposed.

### Job 3: Simplify qualification and release gates

**Status: Partially complete; private PR #78 already removed two workflow frictions. Do not redo that work.**

1. Inspect the actual current required checks, workflow triggers and release-specific safety gates.
2. Remove only verified redundant gates or unrelated blockers; keep source integrity, private data, build reproducibility and release safety.
3. Run targeted tests for routine changes and integrated qualification for changes that cross the build boundary.
4. Confirm a single documented route to qualify a candidate without altering branch protections or paid-runner policy.

**Independent benefit:** Less repeat testing and a clearer release route even if no publication follows. **Exit:** Current workflow passes for a representative relevant change, and essential protections remain intact.

### Job 4: Publish and verify the integrated Study Guide

**Status: Not verified complete.**

1. Record exact private target commit, public source pin, candidate digest, current live predecessor and rollback.
2. Qualify the complete integrated application with original private inputs. Compare component identities and justified output differences, artwork/variation mapping, Companion/learning state, navigation and OBS behaviour.
3. Use the **existing private Study Guide publisher**, not public Pages or a new site. Follow the required owner approval and preview/reconciliation process.
4. Read back the live release and confirm the existing URL, startup, changed components, unaffected learner state and rollback.

**Independent benefit:** The actual production Study Guide runs the qualified migrated source. **Exit:** Live read-back confirms the candidate and protected behaviours; a successful build alone is insufficient.

### Job 5: Close migration and retire obsolete administration

**Status: Not complete.**

1. Compare source, deployed release, manifests, consumer graph and navigation against actual repository state.
2. Retire only verified unused *Study Guide application* editable duplicates and superseded migration-only instructions. Keep compatibility routes with real consumers.
3. Preserve reusable Git migration and history-handling techniques in the existing GitHub operations documentation rather than duplicating them here.
4. Update root README, local AGENTS/README contracts and this living plan; record the final owner, source revision, release identity and rollback path.

**Independent benefit:** Future agents have one accurate operating map and less obsolete migration administration. **Exit:** No conflicting canonical source or active stale navigation; current live and rollback identities are recorded.

## 4. Where to verify the work

| Need | Source of evidence |
| --- | --- |
| Public application ownership and invented-data tests | [Study Guide application README](../../Applications/Study%20Guide/README.md), [AGENTS](../../Applications/Study%20Guide/AGENTS.md), [integrated fixture](../../Applications/Study%20Guide/test-integrated-fixture.mjs) |
| Private pin and source verification | [Source pin](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_pin.json), [mirror tool](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/study_guide_source_mirror.py), [ownership tests](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py) |
| Private build and release instructions | [Deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), [qualification workflow](https://github.com/thytabakman-jpg/ICC-System/blob/main/.github/workflows/study-guide-main-qualification.yml) |
| Artwork, question variations and Companion edits | [Question Card Map](../../docs/Question%20Card%20Map%20v1.json), [library source linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) |
| Public visual app ownership and releases | [Triangles](../../Applications/Triangles/README.md), [Gallery](../../Applications/Triangle%20Gallery/README.md), [Drawing Library](../../Applications/Drawing%20Library/README.md) |

## 5. Rules for keeping this plan alive

- **Evidence before prose:** Compare manifests, Git revisions, consumers, workflow runs and live state before changing any status.
- **One job, one useful outcome:** Do not create preparation-only phases or reperform a completed migration. Close each job with merged changes, relevant tests and exact evidence.
- **No automatic disclosure:** Public-safe code is individually reviewed; private educational records, credentials, learner data and mixed content stay private.
- **No speculative cleanup:** Distinguish canonical editable source, pinned compatibility mirrors, generated output and private assembly.
- **Release isolation:** Public Pages releases never imply a private Study Guide release. Preserve the existing live predecessor and rollback until verified cutover.
- **Compute:** Prefer local and existing self-hosted Windows runners; never use paid GitHub-hosted minutes without task-specific authorisation.
- **Maintain this page at each milestone:** Change the status, exact next action and evidence links; avoid appending historical logs or repeating detailed deployment procedures.
