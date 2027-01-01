# Shared release and deployment process

**For agents entering through this document:**

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run `Prepare Library v1.py --write` and `--check` on source; commit only canonical edits and updated browse indexes.

**Owner-approved execution decisions:** Follow [the five current decisions](../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


## Operating Instructions

### GitHub Actions execution rule

**Computing authorization:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. References: [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners). Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.

[Shared context](../Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md) · [Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md) · [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) · [Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) · [Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) · [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md) · [Job 6](../Claude%20Jobs/CLAUDE%20Job%206.md)

**Authority:** This document owns cross-job release status and live publication. Job plans own implementation acceptance; `docs/README.md` owns the Drawing Library GitHub Pages publishing mechanics. An explicitly assigned Git merge is not a publication approval. Use an authorized free runner, including a standard GitHub-hosted runner for a public repository or the owner's computer.

**Identity:** Single owner for release preparation, publication and live verification of completed work from Jobs 1 through 6, where publication is needed.

**Mission:** Publish integrated and qualified changes to their **existing** websites, with a safe **DEPLOY EARLY** option. Never make publication a prerequisite for implementation completion in Jobs 2, 4 or 5.

## Ownership and Authority

### Cross-repository source and publication boundaries

- Drawing Library canonical source: `Personal-Tools` `main:/docs`. Edit original SVGs in `docs/Drawings/` and `docs/Feedback/`, plus canonical application and catalogue sources under `docs/`; organized folders are generated mirrors.
- Study Guide canonical source: `ICC-System` `main:/Projects/Study Guide/`, including its `Resources` and `Deployment/src` source layout. Its release pointer and ChatGPT Sites publication are separate from Personal-Tools GitHub Pages.
- Updating a Drawing Library SVG, syncing its mirrors or publishing GitHub Pages does **not** automatically update a separately bundled Study Guide answer diagram. Verify the exact question-to-card mapping, the consumer's source selection and both live publications before claiming cross-site parity.
- Connector or GitHub website edits do not install or invoke an optional local pre-commit hook. After editing canonical library sources, refresh source browse indexes with `python3 "docs/Prepare Library v1.py" --write` and verify with `--check`; the custom Pages build generates compatibility paths. Check the revision deployed to Pages rather than relying on queued workflow status.
- For branch retirement, inspect the *current* branch ref and merge base, unique commits, PRs, protections and workflow consumers. Historical branch counts are not deletion authorization.

## Navigation

### Relevant links

- **Study Guide:** [authoritative source and project instructions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md), [deployment instructions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) and [existing live site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/).
- **Drawing Library:** [repository](https://github.com/thytabakman-jpg/Personal-Tools), [library publishing guidance](../../docs/README.md) and [existing live site](https://thytabakman-jpg.github.io/Personal-Tools/).
- **Workstream handoffs:** [Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md), [Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md), [Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) and [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md).

## Verification and Completion

### Independent completion and handoff

- Jobs 1 through 6 are **IMPLEMENTATION COMPLETE — AWAITING RELEASE** when their own implementation acceptance passes, changes are committed and integrated into the documented authoritative source target, tests are recorded and an exact release handoff exists. Live publication and post-publication verification are not upstream completion gates. Existing authorised direct content and card rollout routes remain available.
- Each handoff records completed subjobs, repository, exact source SHA, working/integration branches and merge evidence, changed paths/components, target destination, tests and limits, dependencies, and rollback considerations. If source integration is incomplete, use **READY FOR INTEGRATION** instead.
- the shared release process maintains a separate release ledger for each job and release: **NOT QUEUED / QUEUED / QUALIFYING / READY FOR APPROVAL / READY TO DEPLOY / READY TO DEPLOY EARLY / PUBLISHED / LIVE VERIFIED / BLOCKED**, with exact source and destination revisions. Publication does not retroactively change upstream implementation status.
- Complete authorized Git integration without repeat approval: if the assignment explicitly includes merge/integration to the authoritative target, resolve conflicts, verify the exact diff and checks, merge, and confirm the resulting SHA in the same task. A PR, review packet, or `READY FOR INTEGRATION` status is not the requested final outcome when merging was assigned. Do not mistake publication approval for Git merge approval. Before Git writes inspect workflow triggers and use authorized free compute. If a protected rule or workflow makes the merge unsafe or impossible, report that precise blocker rather than asking for routine reconfirmation.
- Merge into `main` where it is the authoritative integration target. For the Study Guide, ICC-System documents `main` as the canonical Git source after retirement of the former recovery branch; recheck current repository instructions before merging. Never force a main merge, discard unrelated changes or equate a merge with deployment.
- Job 2 compositions, Job 3 integration, Job 4 Triangle production, Job 5 interactive library and Job 6 dinosaurs retain independent implementation acceptance. Job 5's shared runtime integration coordinates with Job 3's interface contract, not with all of Job 2.

### Job 6 release handoff contract

[Job 6](../Claude%20Jobs/CLAUDE%20Job%206.md) owns source-confirmed dinosaur inventory, editable skull/skeleton SVG anatomy, scientifically qualified structure IDs, teaching labels, browser regressions and independent implementation handoff. [Job 6 Evidence](../../docs/Job%206%20Evidence%20v1.md) records specimen provenance, evidence versus inference, original and changed SHAs, non-destructive edit/rollback, qualified release subset and outstanding uncertainty. A source commit or static illustration is not proof of anatomical editability or live publication. Shared release owns destination deployment and live readback. No paid computing or limited computing allowances without explicit task-specific permission.

### Job 5 release handoff contract

[Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md) owns source-linked interactive Triangle catalogue, shared adapter, previews, transition inspector and Library-specific performance. [Job 5 Evidence](../../docs/Job%205%20Evidence%20v1.md) records exact canonical/authoritative revisions, interactive versus static coverage, actual browser and intermediate-frame tests, experimental isolation, regressions, rollback and publication handoff. A successful Library source commit is not proof of GitHub Pages or ChatGPT Sites publication. Release owns the actual destination and live readback. No paid computing or limited computing allowances without explicit task-specific permission.

### Job 4 release handoff contract

[Job 4](../Claude%20Jobs/CLAUDE%20Job%204.md) owns Triangle runtime implementation, exhaustive directed-edge and semantic-element acceptance, real renderer tests and proportionate performance/visual parity. [Job 4 Evidence](../../docs/Job%204%20Evidence%20v1.md) supplies integrated ICC-System source SHA, tested coverage, outstanding failures, regression commands, frames, rollback and release issue if useful. **An implementation pass is not live publication.** The shared release process owns deployment and live readback. No paid computing or limited computing allowances without explicit task-specific permission.

### Job 3 release handoff contract

[Job 3](../Claude%20Jobs/CLAUDE%20Job%203.md) owns native Study Guide selection, adaptive width and accepted-card update propagation; [Job 3 Evidence](../../docs/Job%203%20Evidence%20v1.md) records source/target SHAs, original/variation identity, approved composition, render evidence, fallback, conflicts and rollback. Qualify a tested integration subset separately from publication. Verify the actual target revision and live readback before declaring a deployment successful. Do not use paid computing or limited computing allowances without explicit task-specific permission.

### Job 2 release handoff contract

[Job 2](../Claude%20Jobs/CLAUDE%20Job%202.md) owns the educational compositions and [Job 2 Evidence](../../docs/Job%202%20Evidence%20v1.md) records their review, source revisions and handoff. Accept a composition release candidate only with exact canonical IDs/paths, original question/variation identity, source-slot dependencies, owner approval state, mirror parity, rendered Library verification and rollback. An approved first-six subset may qualify for early release without claiming that later 120/1,100 expansion batches are complete. Native Study Guide selection, width and integration remain Job 3. GitHub source, published Library assets and Study Guide deployment are separately verified states. No paid computing or limited computing allowances without explicit task-specific permission.

### Job 1 release handoff contract

[Job 1](../Claude%20Jobs/CLAUDE%20Job%201.md#completion-and-handoff) owns **individual card production and verified implementation status**; its [evidence register](../../docs/Job%201%20Evidence%20v1.md#completion-register) owns its task/stage statuses. The release process does not change or infer those checkboxes. For a Job 1 release candidate, accept only the exact integrated source SHA, changed canonical SVG paths, catalogue/question-map changes, synchronized mirror status, check results, render evidence, known exclusions, destination and rollback plan. A subset may be independently qualified for early release without declaring Job 1 DONE.

For Drawing Library GitHub Pages, source integration, Pages publication and live asset freshness are **distinct**. Inspect the published catalogue script version, SVG URL version, served SVG bytes and actual normal library view before recording LIVE VERIFIED. A successful source commit is not evidence that the page has updated. Use authorized free compute for qualification and report any publication blockers accurately.

## Operating Instructions

### Drawing Library publishing-speed investigation

Measure the current Drawing Library path from source integration through GitHub Pages build, deployment and live readback, including queueing, build steps, overlapping deployments and relevant cache behavior. Use actual run and revision evidence; distinguish GitHub processing from editing, validation and verification time. Investigate whether the existing Jekyll build is required for the current site, and compare feasible faster approaches using permitted free computing. Preserve the existing site, routes, canonical assets, deployment integrity and live verification; measure before and after and record trade-offs and remaining delays. Coordinate any implementation with the existing Drawing Library release contract. A backend connection alone does not prove faster publication. Do not treat this investigation as complete without observed evidence.

### Subjobs

| Subjob | Deliverable | Status |
|---|---|---|
| **RA Intake and ledger** | Receive exact integrated handoffs from Jobs 1–6; group compatible changes by destination and dependencies | OPEN |
| **RB Source/live reconciliation** | Fresh live inspection, authoritative source/base, overrides and dependency reconciliation | OPEN |
| **RC Release qualification** | Scoped build/tests, preview, compatibility and rollback plan; no silent unrelated changes | OPEN |
| **RD Publication** | Obtain exact required publication authorisation, use existing-site route, record release identity and source commit | OPEN |
| **RE Live verification** | Inspect published revision and behaviour; record results, limits and rollback availability | OPEN |
| **RF Early deployment** | Publish an independently qualified subset before all upstream jobs are complete | AVAILABLE WHEN AUTHORISED |

### Normal path

1. Each upstream job or independently qualified subset completes and integrates its implementation, then sends a precise handoff to the shared release process; no other job must finish first.
2. the shared release process assembles compatible release candidates for the appropriate existing site. Prefer a consolidated release when practical, but never impose an all-jobs completion lock.
3. Inspect current live state, reconcile overrides, verify candidate dependencies, build, test, prepare preview and rollback.
4. For Drawing Library GitHub Pages, publish through the authorised `main` integration and verified Pages route without a separate routine approval request; for Study Guide ChatGPT Sites, obtain any exact native-site publication approval required by that platform.
5. Verify the actual live revision and key behaviours, then record per-job publication and live status.

### DEPLOY EARLY: no global completion lock

An owner-authorised early release may contain a **completed, independently testable subset** from any upstream job even while other subjobs or jobs remain unfinished. Require a pinned SHA, correct integration, relevant passing tests, compatible dependencies, source/live reconciliation, a defined destination, rollback plan and applicable publication authorisation. Do not wait for all jobs to finish. Record included and excluded changes. An early release does **not** mark unfinished upstream implementation complete.

### Transferred Feelings Triangle tasks

The original plan's **1A** source/live baseline, **8A** source reconciliation, **8B** publish and **8C** live verification now belong to the shared release process (RB–RE). The other **23** transition tasks remain Job 4 implementation/qualification work. Job 5I provides optional inspector tooling without production ownership. Job 2 no longer owns these four deployment tasks.

## Verification and Completion

### Boundaries and completion

- No new site, invented predecessor commit, bypassed approval, or overwrite of unrelated live edits.
- **the shared release process RELEASE COMPLETE** applies to a particular release only after publication and independent live verification, with source SHA, release ID, destination, checks and limitations recorded.
- Blocked deployment does not block upstream implementation-complete status. Documentation assignment alone is not approval to publish.

### Dot deployment contract — minimal ChatGPT-only role (2026-12-28)

**GitHub owns everything possible before deployment:** source integration, testing, packaging, release manifest, dependencies, release notes, candidate SHA, destination, rollback instructions and the `READY TO DEPLOY` or `READY TO DEPLOY EARLY` status. A ready release must be self-contained and point to the exact immutable source commit and documented ChatGPT Sites deployment route. Never require Dot to investigate unfinished GitHub implementation work.

**For the Study Guide's ChatGPT Sites releases, Dot owns only ChatGPT-side actions:** read the prepared GitHub handoff, inspect the current existing ChatGPT Site, reconcile any live-only overrides that cannot be handled in GitHub, use the native ChatGPT Sites publishing action with applicable exact approval, then inspect the live result and report the deployed release identity, source SHA and any blocker. Do not build or repair production code in Dot. Do not create a replacement site.

**Study Guide only — one-line owner command:** “Dot, deploy the latest GitHub release marked READY TO DEPLOY to my existing ChatGPT site. Follow its exact manifest, preserve live edits, verify the result, and report the deployed commit. Use authorized free compute.”

**Early release:** The same command applies to `READY TO DEPLOY EARLY` when explicitly requested. Dot deploys only the designated qualified subset, not all open branches.

**Safety:** If multiple ready releases have incompatible destinations, no exact candidate exists, or live reconciliation reveals a conflict, stop and report the precise blocker instead of guessing. Publication authorisation remains required where the site demands it; the command does not bypass that gate.


### Owner shorthand and release packet (2026-12-28)

**Study Guide ChatGPT Sites owner command: “Dot, deploy the shared release process.”** This is an instruction to find the latest **unambiguous READY TO DEPLOY** GitHub release packet for the existing target, not blanket authorisation to skip an exact release approval required by ChatGPT Sites. If no packet exists, multiple incompatible packets exist, or a live conflict appears, report the precise blocker.

**GitHub-only preparation, retained in full:** finish source work and integration, tests and visual qualification, dependency mapping, candidate build, exact immutable source SHA, affected components, destination/site identity, release scope, known live overrides, preview/rollback information and status. The packet distinguishes regular and **READY TO DEPLOY EARLY** releases and records which upstream tasks are still open. GitHub never treats a merge as proof of live publication.

**Study Guide ChatGPT Sites Dot-only steps:** retrieve the packet and exact source, inspect existing live site and reconcile ChatGPT-only overrides, use native Sites publication route and any required approval, then inspect live release and report release ID, source SHA, checks, and limitations. Dot does not repair upstream code, run GitHub Actions, create a new site or guess a predecessor commit.

**Non-loss rule:** Moving publication into the shared release process changes ownership only. No source-card QA, composition design, variation selection, responsive layout, full Triangle transition matrix, performance optimisation, library preview/inspector, dinosaur anatomy or acceptance test is cancelled. Maintain the detailed upstream checklists as the implementation contracts.


### Shared runtime dependency and release grouping

Job 5 supplies the shared interactive renderer/adapter, identity, synchronization and compatibility contract. Job 5D–5F and 5I depend on the relevant verified shared runtime interface; library-specific 5G profiling depends on the preview being available. Job 5A–5C and Job 6 can progress independently, subject to their own tests. Job 5 does not depend on completion of Job 2 compositions. Job 5H consolidates all applicable acceptance evidence. Inventory from 5A–5B informs Job 3's runtime integration contract; coordinate this without a circular completion gate.

the shared release process records exact compatible Job 3 integration and Job 5 runtime source revisions for dependent releases. Include the required runtime in the same release or verify that a compatible version is already available at the destination. Independent qualified subsets (including Job 2 compositions and Job 6 dinosaur work) may release early without waiting for all of Job 3 or Job 5. Keep the public/private source boundary and existing destination intact. GitHub prepares the dependency-qualified packet; Dot retains only ChatGPT-side publication and live verification. No new global completion lock.


### Drawing Library asset replacement and cache regression (2026-12-28)

**Review boundary:** The [Drawing Library one-pass contract](../../docs/README.md#one-pass-edit--live-verification-contract) is the operational checklist; the details here are a regression reference, not a second publishing sequence.

**Technical boundary:** Drawing Library `main:/docs` is the canonical input to the GitHub Actions Pages publication workflow; ICC-System `main:/Projects/Study Guide` is the separately governed Study Guide Git source. Never equate canonical source integration, generated mirror parity, Pages build completion, live browser asset freshness or ChatGPT Sites publication. Use `Prepare Library v1.py --write` then `--check` for Drawing Library source qualification, followed by the actual destination-specific publication verification.

**Execution owner:** [Drawing Library README: required sequence](../../docs/README.md#live-page-and-github-pages-publication) and [one-command preparation](../../docs/README.md#phase-5-one-command-edit-preparation-and-regression-gates) are the canonical, detailed instructions. The checklist below preserves the known cache regression without creating a competing release route.

**Local cache and asset-replacement procedure (self-contained release entry point):**

1. `docs/index.html` loads the versioned catalogue and application scripts in that order. Keep stable, explicit version query strings; avoid runtime `document.write` cache busting or special-case visibility overrides.
2. When replacing an SVG at the same path, update that card's `sourceUrl` in `docs/Library Catalogue v1.js` with a new stable version query. Changing SVG bytes alone may leave an old cached preview.
3. For catalogue changes, verify unique numeric IDs, category and question mapping, source URLs, search/status behaviour and the normal Combined People view. Preserve user filters and localStorage deletion state.
4. Update the static catalogue script version when catalogue content changes, and the application script version when application code changes. Validate JavaScript syntax and referenced SVG paths.
5. Verify the actual GitHub Pages build for the merged `main` revision, compare published page, scripts and SVG bytes with the revision, and inspect the normal UI. A merge is not proof of publication. Use only authorised free computing.
6. If the live view differs from GitHub, inspect HTML, catalogue, application script, SVG URL and browser cache separately before modifying artwork or adding rendering exceptions. Preserve unrelated working code.

These are local release-entry instructions, not an additional gate or a competing publication workflow. [Drawing Library agent instructions](../../docs/AGENTS.md#drawing-library-asset-replacement-and-cache-regression-2026-12-28) provide the corresponding editing-level procedure. Historical incident receipts do not establish current publication status.

## Ownership and Authority

### Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](../../docs/Organized%20Folders%20v1.md) and [the current dependency checks](../../docs/README.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets. For normal edits run `python3 "docs/Prepare Library v1.py" --write` followed by `python3 "docs/Prepare Library v1.py" --check`; use the separate `docs/Sync Library v1.py`, `docs/Sync Artwork v1.py` and `docs/Check Library v1.py` scripts for targeted diagnosis. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

### Library dependency reference

See [dependency audit procedure](../Drawing%20Library%20Dependency%20Audit%20v1.0.md) and [organized folders](../../docs/Organized%20Folders%20v1.md). Canonical artwork: `docs/Drawings/` and `docs/Feedback/`; generated public artwork: `docs/Artwork/`. Targeted staging diagnostics: `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py`. Standalone Triangles and Drawing Library use GitHub Pages; Study Guide publication is separate.
