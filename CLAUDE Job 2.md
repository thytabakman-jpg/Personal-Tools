# Job 2: Technical infrastructure

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Follow [CLAUDE.md](CLAUDE.md); no runner minutes, deployment or unrelated changes without applicable authorisation.

**Identity:** The canonical visual asset reference, editing, rendering and integration infrastructure connecting My Drawing Library and Study Guide. **Job 6 owns deployment and live publication.**

**Mission:** Author once, reuse everywhere, update with minimal manual effort, and prevent stale or competing copies.

**Vision:** An approved asset can be revised once, reliably appear in every intended learning context, and survive reloads and future deployments without old art returning.

**Goal:** Connect existing working components through an explicit, traceable, revision-aware lifecycle, not a second content store or a rewrite of the renderer.

| Subjob | Outcome | Evidence/status |
|---|---|---|
| ~~2A Live SVG references~~ | ~~Establish and test reusable source slots~~ | **DONE (Library scope)**: source-slot implementation, reusable fixture and Chromium evidence verified. Cross-application parity belongs to 2D–2G. |
| ~~2B Asset identity/dependencies~~ | ~~Resolve stable card addresses, renames and dependencies~~ | **DONE**: the card path is the permanent address; `docs/Card Links v1.py` finds uses, renames and replaces |
| ~~2C Destination mapping~~ | ~~Connect original question/answer/concept/variation to exact tab or resource~~ | **DONE** 2026-12-28: 120 of 120 questions and all variations mapped and live |
| ~~2D Renderer compatibility~~ | ~~Verify fidelity and source-slot/export behaviour across Library and Study Guide~~ | **DONE** 2026-12-28: the live site matches the source build |
| ~~2E Transfer~~ | ~~Put library cards in the Study Guide~~ | **DONE** 2026-12-28: releases 1 and 2 are live |
| ~~2F Synchronisation~~ | ~~A changed card shows in every place that uses it~~ | **DONE** 2026-12-28: changed People cards show their new version on the live site |
| ~~2G Fast publishing~~ | ~~Minimal-step live updates without ordinary site redeployment~~ | **DONE** 2026-12-28: a library change needs no Study Guide release |
| ~~2H Legacy retirement~~ | ~~Replace superseded art; eliminate stale active references and reintroduction paths~~ | **DONE** 2026-12-28 |
| ~~2I Verification~~ | ~~Automated checks and end-to-end readback/render/reconciliation~~ | **DONE** 2026-12-28 |
| ~~2J Documentation reconciliation~~ | ~~Refresh dated inventories, links, technical contracts and ownership after verified infrastructure changes~~ | **DONE** 2026-12-28 |

## Persistent progress and evidence (update after every assigned task)
A checked box means the **specified acceptance evidence** exists, not merely that code was written. Keep completed boxes checked across agent sessions; re-open only when a regression, changed contract, or failed verification is documented. Record the evidence URL/path, tested source SHA, destination revision, date, and remaining scope in the extended context. `[~]` is not a Markdown checkbox: use `[ ]` with **PARTIAL** or **BLOCKED** in the status text.

| Subjob | Done | Status at documentation review (2026-12-28) | Evidence needed to check off |
|---|---|---|---|
| ~~2A Library source slots~~ | [x] | **DONE**, Library scope; implementation and local Chromium evidence verified | Existing 874-card comparison and source-change reload evidence in extended context |
| ~~2D Published Library / Study Guide parity~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2B Identity and dependencies~~ | [x] | **DONE** 2026-12-27 | Rename, second rename, replace, refused cases and reverse lookup tested on a full copy of the library |
| ~~2C Destination crosswalk~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2D Renderer compatibility~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2E Transfer~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2F Synchronisation~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2G Fast publishing~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2H Legacy retirement~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2I Integrated verification~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2J Documentation reconciliation~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |

## Current status
The owner chose the **live link** on 2026-12-27. It is built. Details and the dated live check are in "Live link" in the extended context.

**Original Job 2 scope (2A–2J) is complete (2026-12-28).** Releases 1, 2 and 3 (ICC-System issues 44, 45 and 46) are live and checked. A changed library card shows in the Study Guide without a release. Do Job 2 work again only for a new kind of link, or if a live check fails.

**Stop condition:** stop before a live edit, deletion, deployment, paid runner, or private-data transfer unless separately authorised. An unavailable permission, ambiguous mapping or revision conflict is a blocker, not permission to improvise.

## End-of-session handoff (maintain, do not reset)
- Last review: 2026-12-28. **All of 2A to 2J are done; new 2K–2L are open.**
- Study Guide source and release: resolve the current authoritative branch and inspect the live release for any new task. The dated release 3 check is recorded in the extended context; it does not establish the current live state.
- At handoff, append: completed subjob IDs; checked acceptance criteria; evidence links/SHAs; blocked decisions; exact next action; and whether live, Git, and rendered states match.

## Historical implementation sequence and continuing safeguards

The sequence below describes how the completed Job 2 work was planned. Treat pilots, expansion and documentation refresh as historical steps, not outstanding assignments. Apply the safeguards to new work when relevant.
- **2A DONE for Library reusable source slots.** Do not redo the known reference-slot demo. Carry published parity, Study Guide renderer compatibility and exported-snapshot limitations into 2D–2G.
- Job 1 approves assets; Job 3 approves teaching compositions. Both may develop in parallel.
- In 2D–2F, distinguish a live Library slot from a flattened/exported SVG snapshot: an exported Study Guide copy does not automatically inherit source changes; design and verify explicit regeneration, transfer and reconciliation.
- In 2H, separate historical copied `<g>` components and obsolete All Answers documentation from live-slot composition; preserve useful existing standalone artwork until verified replacement, and update README guidance without implying conversion is already complete.
- Pilot 2E–2G on a small representative approved set, including Feedback, All Answers/Companion and a combined People composition. Determine whether live references or deterministic materialised snapshots are supported at each destination. Do not promise automatic sync unless demonstrated.
- Apply 2H only after replacement readback, dependency checks and safe retirement planning. 2I is a gate on every stage, not just the last step.
- As part of 2J, refresh the Study Guide Knowledge Web's dated inventory against its current authoritative branch, reconcile cross-repository documentation links and examples, and record the exact verified revision and remaining unknowns. Documentation updates follow verified implementation, not assumed success.
- Expand from first-six pilots to the priority 120, then in bounded changed-family batches as mapping and approval allow. Respect existing API/batch limits, revision conflicts, private-source boundaries and budget.

## Definition of done
Given an approved canonical change, the system identifies precisely affected destinations, validates their mapping and revisions, uses the correct documented route, verifies visible rendering and stored revision, reconciles deployable source, and prevents stale fallback resurrection. Repeating the same update is a no-op; conflicts halt safely; failure is recorded and recoverable. Completion must be evidenced by actual tests and readback, not a document or commit. See [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) for test results, architecture requirements and existing tool references.

## Newly assigned scope (2026-12-28)

The owner moved technical variation selection (formerly Job 3D) and adaptive Learning Companion width (formerly Job 3B's layout requirement) into Job 2. This does not reopen the verified 2A–2J infrastructure work.

| Subjob | Deliverable | Status |
|---|---|---|
| **2K Variation-aware composition selection** | Map original question and variation identity to the correct approved reusable composition/source slots, independent of shuffled answer letters; verify rendering, fallback and revision consistency | **OPEN — new scope** |
| **2L Adaptive Learning Companion layout** | Allow wide compositions to use more horizontal room and ordinary tabs to return to a practical width, preserving question readability, responsive behaviour and tab switching | **OPEN — new scope** |

**Boundary:** Job 3 owns educational content, composition choices and owner visual approval. Job 2 owns selection logic, technical mappings, layout implementation, integration, and regression verification. Do not imply a variation composition is approved merely because its technical mapping works. See the extended context for acceptance checks. Neither new task is implemented or deployed by this documentation update.


## Transferred Triangle Transition Plan tasks — historical routing superseded by Job 6

**Primary ownership: baseline, release and live reconciliation.** These executable tasks were transferred from [Feelings Triangle Transition Plan](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Feelings%20Triangle%20Transition%20Plan%20v1.2.md). Original task IDs, deliverables, acceptance criteria and dependencies are preserved. Transfer is **not completion evidence**. Reconcile existing repairs and tests before assigning work. Job 4 handles production repairs; deployment still requires separate authorisation.

### Transferred task 1A: Identify authoritative source and live release

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Record branch, commit, live component versions and edits requiring preservation.
- **Deliverable:** Source/live baseline record.
- **Done when:** Exact source and live identities are documented; any uncertainty is explicitly flagged.
- **Dependencies:** None.

### Transferred task 8A: Reconcile release source

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Compare candidate with authoritative live base and preserve unrelated intentional edits.
- **Deliverable:** Release-ready source and reconciliation record.
- **Done when:** No unrelated live change is silently overwritten.
- **Dependencies:** 1A, 7C.

### Transferred task 8B: Publish qualified release

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Use the established deployment route; avoid GitHub-hosted runner minutes without task-specific permission.
- **Deliverable:** Published version and source commit.
- **Done when:** Deployment completed through an authorised route.
- **Dependencies:** 8A.

### Transferred task 8C: Verify live rendering

- **Status:** OPEN / RECONCILE with existing evidence; do not recreate previously verified work.

- [ ] **Work:** Confirm live commit/version and recheck both directions, pointer cleanup, heartbeat, Behaviours and performance/OBS where accessible.
- **Deliverable:** Live verification report with links or captures.
- **Done when:** Published version matches qualified source; remaining limits are explicit.
- **Dependencies:** 8B.


## Job 6 deployment separation (2026-12-28)

**Job 2 owns implementation and integration, not deployment.** Complete 2K/2L and any assigned technical work with relevant tests, documented evidence and appropriate merge/integration into the authoritative source branch. Record **IMPLEMENTATION COMPLETE — AWAITING JOB 6 RELEASE** and hand exact repository, source SHA, integration evidence, changed paths, destination, tests and limitations to [Job 6](CLAUDE%20Job%206.md). No live publication or post-publication acceptance is needed to close Job 2 implementation. Historical 2A–2J completed status remains intact.

**Supersession:** Transferred plan tasks 1A, 8A, 8B and 8C and any source/live reconciliation or publication steps described above are now owned by Job 6. The historical task text remains for provenance only, **not an active Job 2 checklist**. Job 2 may supply implementation facts to Job 6. Early releases are Job 6 decisions under its own gate, not blockers to Job 2 completion.
