# Job 6: Release and deployment

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 1](CLAUDE%20Job%201.md) · [Job 2](CLAUDE%20Job%202.md) · [Job 4](CLAUDE%20Job%204.md) · [Job 5](CLAUDE%20Job%205.md)

**Identity:** Single owner for release preparation, publication and live verification of completed work from Jobs 1, 2, 4 and 5, where publication is needed.

**Mission:** Publish integrated and qualified changes to their **existing** websites, with a safe **DEPLOY EARLY** option. Never make publication a prerequisite for implementation completion in Jobs 2, 4 or 5.

## Relevant links

- **Study Guide:** [authoritative source and project instructions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/AGENTS.md), [deployment instructions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/README.md) and [existing live site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/).
- **Drawing Library:** [repository](https://github.com/thytabakman-jpg/Personal-Tools), [library publishing guidance](docs/README.md) and [existing live site](https://thytabakman-jpg.github.io/Personal-Tools/).
- **Workstream handoffs:** [Job 1](CLAUDE%20Job%201.md), [Job 2](CLAUDE%20Job%202.md), [Job 4](CLAUDE%20Job%204.md) and [Job 5](CLAUDE%20Job%205.md).

## Two distinct publication routes

- **Drawing Library (GitHub Pages):** `Personal-Tools` `main` → `/docs` → [existing public website](https://thytabakman-jpg.github.io/Personal-Tools/). See the [operational publishing and troubleshooting procedure](docs/README.md#live-page-and-github-pages-publication). There is **no Dot or ChatGPT Sites publishing step** for this destination. Verify actual Pages configuration, workflow/build state, and served content before marking LIVE VERIFIED. A GitHub commit alone is not publication evidence.
- **Study Guide (ChatGPT Sites):** Follow the separate ICC-System release packet and native ChatGPT Sites publication procedure below. The Dot-only handoff and release approvals in that section apply to this destination, **not** to GitHub Pages.
- Never trigger a GitHub-hosted runner without explicit task-specific permission. A GitHub Pages site may use Actions internally even when publishing from a branch; check triggers and runner assignment before attempting to force publication. Do not equate a `[skip ci]` commit with a published update.

## Independent completion and handoff

- Jobs 1, 2, 4 and 5 are **IMPLEMENTATION COMPLETE — AWAITING JOB 6 RELEASE** when their own implementation acceptance passes, changes are committed and integrated into the documented authoritative source target, tests are recorded and an exact release handoff exists. Live publication and post-publication verification are not upstream completion gates. Existing authorised direct content and card rollout routes remain available.
- Each handoff records completed subjobs, repository, exact source SHA, working/integration branches and merge evidence, changed paths/components, target destination, tests and limits, dependencies, and rollback considerations. If source integration is incomplete, use **READY FOR INTEGRATION** instead.
- Job 6 maintains a separate release ledger for each job and release: **NOT QUEUED / QUEUED / QUALIFYING / READY FOR APPROVAL / READY TO DEPLOY / READY TO DEPLOY EARLY / PUBLISHED / LIVE VERIFIED / BLOCKED**, with exact source and destination revisions. Publication does not retroactively change upstream implementation status.
- Merge into `main` where it is the authoritative integration target. For the Study Guide, `study-guide-source-recovery` has been the authoritative branch; verify its current authority and any promotion to `main` from ICC-System's instructions before merging. Never force a main merge, discard unrelated changes or equate a merge with deployment.
- Job 2A, 2B and 2C, Job 4 and Job 5 retain their own implementation acceptance. Job 5 partially depends on 2C, not on all of Job 2.

## Subjobs

| Subjob | Deliverable | Status |
|---|---|---|
| **6A Intake and ledger** | Receive exact integrated handoffs from Jobs 1/2/4/5; group compatible changes by destination and dependencies | OPEN |
| **6B Source/live reconciliation** | Fresh live inspection, authoritative source/base, overrides and dependency reconciliation | OPEN |
| **6C Release qualification** | Scoped build/tests, preview, compatibility and rollback plan; no silent unrelated changes | OPEN |
| **6D Publication** | Obtain exact required publication authorisation, use existing-site route, record release identity and source commit | OPEN |
| **6E Live verification** | Inspect published revision and behaviour; record results, limits and rollback availability | OPEN |
| **6F Early deployment** | Publish an independently qualified subset before all upstream jobs are complete | AVAILABLE WHEN AUTHORISED |

## Normal path

1. Each upstream job or independently qualified subset completes and integrates its implementation, then sends a precise handoff to Job 6; no other job must finish first.
2. Job 6 assembles compatible release candidates for the appropriate existing site. Prefer a consolidated release when practical, but never impose an all-jobs completion lock.
3. Inspect current live state, reconcile overrides, verify candidate dependencies, build, test, prepare preview and rollback.
4. Obtain the target site's required exact release approval and publish using its documented route.
5. Verify the actual live revision and key behaviours, then record per-job publication and live status.

## DEPLOY EARLY: no global completion lock

An owner-authorised early release may contain a **completed, independently testable subset** from any upstream job even while other subjobs or jobs remain unfinished. Require a pinned SHA, correct integration, relevant passing tests, compatible dependencies, source/live reconciliation, a defined destination, rollback plan and applicable publication authorisation. Do not wait for all jobs to finish. Record included and excluded changes. An early release does **not** mark unfinished upstream implementation complete.

## Transferred Feelings Triangle tasks

The original plan's **1A** source/live baseline, **8A** source reconciliation, **8B** publish and **8C** live verification now belong to Job 6 (6B–6E). The other **23** transition tasks remain Job 4 implementation/qualification work. Job 5I provides optional inspector tooling without production ownership. Job 2 no longer owns these four deployment tasks.

## Boundaries and completion

- Never consume GitHub-hosted runner minutes without explicit task-specific permission. Use approved local/self-hosted checks when available.
- No new site, invented predecessor commit, bypassed approval, or overwrite of unrelated live edits.
- **Job 6 RELEASE COMPLETE** applies to a particular release only after publication and independent live verification, with source SHA, release ID, destination, checks and limitations recorded.
- Blocked deployment does not block upstream implementation-complete status. Documentation assignment alone is not approval to publish.

## Dot deployment contract — minimal ChatGPT-only role (2026-12-28)

**GitHub owns everything possible before deployment:** source integration, testing, packaging, release manifest, dependencies, release notes, candidate SHA, destination, rollback instructions and the `READY TO DEPLOY` or `READY TO DEPLOY EARLY` status. A ready release must be self-contained and point to the exact immutable source commit and documented ChatGPT Sites deployment route. Never require Dot to investigate unfinished GitHub implementation work.

**Dot owns only ChatGPT-side actions:** read the prepared GitHub handoff, inspect the current existing ChatGPT Site, reconcile any live-only overrides that cannot be handled in GitHub, use the native ChatGPT Sites publishing action with applicable exact approval, then inspect the live result and report the deployed release identity, source SHA and any blocker. Do not build or repair production code in Dot. Do not create a replacement site.

**One-line owner command:** “Dot, deploy the latest GitHub Job 6 release marked READY TO DEPLOY to my existing ChatGPT site. Follow its exact manifest, preserve live edits, verify the result, and report the deployed commit. No GitHub-hosted runner minutes.”

**Early release:** The same command applies to `READY TO DEPLOY EARLY` when explicitly requested. Dot deploys only the designated qualified subset, not all open branches.

**Safety:** If multiple ready releases have incompatible destinations, no exact candidate exists, or live reconciliation reveals a conflict, stop and report the precise blocker instead of guessing. Publication authorisation remains required where the site demands it; the command does not bypass that gate.


## Owner shorthand and release packet (2026-12-28)

**Owner command: “Dot, deploy Job 6.”** This is an instruction to find the latest **unambiguous READY TO DEPLOY** GitHub release packet for the existing target, not blanket authorisation to skip an exact release approval required by ChatGPT Sites. If no packet exists, multiple incompatible packets exist, or a live conflict appears, report the precise blocker.

**GitHub-only preparation, retained in full:** finish source work and integration, tests and visual qualification, dependency mapping, candidate build, exact immutable source SHA, affected components, destination/site identity, release scope, known live overrides, preview/rollback information and status. The packet distinguishes regular and **READY TO DEPLOY EARLY** releases and records which upstream tasks are still open. GitHub never treats a merge as proof of live publication.

**Dot-only steps:** retrieve the packet and exact source, inspect existing live site and reconcile ChatGPT-only overrides, use native Sites publication route and any required approval, then inspect live release and report release ID, source SHA, checks, and limitations. Dot does not repair upstream code, run GitHub Actions, create a new site or guess a predecessor commit.

**Non-loss rule:** Moving publication into Job 6 changes ownership only. No source-card QA, composition design, variation selection, responsive layout, full Triangle transition matrix, performance optimisation, library preview/inspector, dinosaur anatomy or acceptance test is cancelled. Maintain the detailed upstream checklists as the implementation contracts.


## Shared runtime dependency and release grouping

Job 2C supplies the shared interactive renderer/adapter, identity, synchronization and compatibility contract. Job 5D–5F and 5I depend on the relevant verified 2C interface; library-specific 5G profiling depends on the preview being available. Job 5A–5C and 5J can progress independently, subject to their own tests. Job 5 does not depend on 2A or 2B. Job 5H consolidates all applicable acceptance evidence. Inventory from 5A–5B informs 2C; coordinate this without a circular completion gate.

Job 6 records exact compatible 2C and Job 5 source revisions for dependent releases. Include the required runtime in the same release or verify that a compatible version is already available at the destination. Independent qualified subsets (including 2A, 2B and dinosaur work) may release early without waiting for 2C or all of Job 5. Keep the public/private source boundary and existing destination intact. GitHub prepares the dependency-qualified packet; Dot retains only ChatGPT-side publication and live verification. No new global completion lock.
