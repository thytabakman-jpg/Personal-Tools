# Job 2: Technical infrastructure

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Follow [CLAUDE.md](CLAUDE.md); no runner minutes, deployment or unrelated changes without applicable authorisation.

**Identity:** The canonical visual asset reference, editing, rendering and publishing infrastructure connecting My Drawing Library and Study Guide.

**Mission:** Author once, reuse everywhere, update with minimal manual effort, and prevent stale or competing copies.

**Vision:** An approved asset can be revised once, reliably appear in every intended learning context, and survive reloads and future deployments without old art returning.

**Goal:** Connect existing working components through an explicit, traceable, revision-aware lifecycle, not a second content store or a rewrite of the renderer.

| Subjob | Outcome | Evidence/status |
|---|---|---|
| ~~2A Live SVG references~~ | ~~Establish and test reusable source slots~~ | **DONE (Library scope)**: source-slot implementation, reusable fixture and Chromium evidence verified. Cross-application parity belongs to 2D–2G. |
| 2B Asset identity/dependencies | Resolve stable canonical IDs, revisions and dependency graph | Path references and catalogue checks exist; rename/revision contract open |
| 2C Destination mapping | Connect original question/answer/concept/variation to exact tab or resource | Existing data and mappings; full verified crosswalk open |
| 2D Renderer compatibility | Verify fidelity and source-slot/export behaviour across Library and Study Guide | Library evidence only; renderer integration open |
| 2E Transfer | Use existing revision-aware rich-answer, Companion and resource editing routes | Existing tools; end-to-end workflow open |
| 2F Synchronisation | Detect changed approved assets and propagate only affected destinations | Open; investigate rather than assert automatic sync |
| 2G Fast publishing | Minimal-step live updates without ordinary site redeployment | Existing live editing capabilities; unified bridge open |
| 2H Legacy retirement | Replace superseded art; eliminate stale active references and reintroduction paths | Targeted prior work; complete inventory and cleanup open |
| 2I Verification | Automated checks and end-to-end readback/render/reconciliation | Existing local checks; integrated regression evidence open |
| 2J Documentation reconciliation | Refresh dated inventories, links, technical contracts and ownership after verified infrastructure changes | Study Guide Knowledge Web inventory dated 2026-12-24; current revalidation open |

## Persistent progress and evidence (update after every assigned task)
A checked box means the **specified acceptance evidence** exists, not merely that code was written. Keep completed boxes checked across agent sessions; re-open only when a regression, changed contract, or failed verification is documented. Record the evidence URL/path, tested source SHA, destination revision, date, and remaining scope in the extended context. `[~]` is not a Markdown checkbox: use `[ ]` with **PARTIAL** or **BLOCKED** in the status text.

| Subjob | Done | Status at documentation review (2026-12-27) | Evidence needed to check off |
|---|---|---|---|
| ~~2A Library source slots~~ | [x] | **DONE**, Library scope; implementation and local Chromium evidence verified | Existing 874-card comparison and source-change reload evidence in extended context |
| 2D Published Library / Study Guide parity | [ ] | OPEN, integration verification outside completed 2A Library scope | Published Library and Study Guide readback/render tests |
| 2B Identity and dependencies | [ ] | OPEN | Stable ID/rename/delete migration and reverse dependency tests |
| 2C Destination crosswalk | [ ] | OPEN | Verified original-answer/variation/target mapping sample and unresolved counts |
| 2D Renderer compatibility | [ ] | PARTIAL | Target-specific visual, export, font, colour and accessibility tests |
| 2E Revision-aware transfer | [ ] | OPEN | Authorised dry run, native write, receipt and readback |
| 2F Synchronisation | [ ] | OPEN | Changed-source propagation, idempotence and conflict evidence |
| 2G Fast publishing | [ ] | OPEN | Confirmed live activation without routine redeploy, plus reconciliation |
| 2H Legacy retirement | [ ] | OPEN | Dependency audit, effective-view and redeploy fallback checks |
| 2I Integrated verification | [ ] | OPEN | Regression matrix evidence, including failure recovery |
| 2J Documentation reconciliation | [ ] | PARTIAL | Link/branch/source inventory verified and dated after implementation |

## Next executable task (documentation-only work is authorised in this request)
1. **Read** the 2A result and the operational source map in the extended context. Inspect current `docs/Library App v1.js`, the slot validator, and the actual Study Guide renderer/editing contracts. Do not recreate the already-tested Library demo.
2. **Produce** a target-capability table: Feedback original answer, Companion authored tab, independent SVG block, and static SVG resource; mark whether each supports live source slots, revisioned native content, or materialised snapshots. Record exact current branch and source revision.
3. **Investigate** the documented live-to-Git reconciliation algorithm and fallback precedence in Study Guide source. Report verified steps, missing bridge pieces, and a proposed minimal pilot. No live writes or deployment merely from reading this job.
4. **Finish** by updating the progress table, evidence register and handoff. If a task is already verified with applicable evidence, do not rerun it without a reason.

**Stop condition:** stop before a live edit, deletion, deployment, paid runner, or private-data transfer unless separately authorised. An unavailable permission, ambiguous mapping or revision conflict is a blocker, not permission to improvise.

## End-of-session handoff (maintain, do not reset)
- Last documentation review: 2026-12-27; **2A DONE (Library scope)**. Library source-slot code and reusable fixture re-inspected; historical Chromium evidence retained in extended context. Study Guide and published parity remain open under 2D–2G.
- Current confirmed capability: Library page resolves `data-source` slots; exported composites are snapshots.
- Not confirmed: cross-repository automatic propagation, Study Guide slot support, production parity, source reconciliation automation.
- Next task: build and verify the target-capability table and reconciliation route, then prepare a three-family dry-run pilot.
- At handoff, append: completed subjob IDs; checked acceptance criteria; evidence links/SHAs; blocked decisions; exact next action; and whether live, Git, and rendered states match.

## Priority and dependency order
- **2A DONE for Library reusable source slots.** Do not redo the known reference-slot demo. Carry published parity, Study Guide renderer compatibility and exported-snapshot limitations into 2D–2G.
- Specify 2B and 2C before broad transfers. Job 1 approves assets; Job 3 approves teaching compositions. Both may develop in parallel.
- In 2B, define canonical identity across rename/delete/replacement, reverse dependencies and revision history. In 2D–2F, distinguish a live Library slot from a flattened/exported SVG snapshot: an exported Study Guide copy does not automatically inherit source changes; design and verify explicit regeneration, transfer and reconciliation.
- In 2H, separate historical copied `<g>` components and obsolete All Answers documentation from live-slot composition; preserve useful existing standalone artwork until verified replacement, and update README guidance without implying conversion is already complete.
- Pilot 2E–2G on a small representative approved set, including Feedback, All Answers/Companion and a combined People composition. Determine whether live references or deterministic materialised snapshots are supported at each destination. Do not promise automatic sync unless demonstrated.
- Apply 2H only after replacement readback, dependency checks and safe retirement planning. 2I is a gate on every stage, not just the last step.
- As part of 2J, refresh the Study Guide Knowledge Web's dated inventory against its current authoritative branch, reconcile cross-repository documentation links and examples, and record the exact verified revision and remaining unknowns. Documentation updates follow verified implementation, not assumed success.
- Expand from first-six pilots to the priority 120, then in bounded changed-family batches as mapping and approval allow. Respect existing API/batch limits, revision conflicts, private-source boundaries and budget.

## Definition of done
Given an approved canonical change, the system identifies precisely affected destinations, validates their mapping and revisions, uses the correct documented route, verifies visible rendering and stored revision, reconciles deployable source, and prevents stale fallback resurrection. Repeating the same update is a no-op; conflicts halt safely; failure is recorded and recoverable. Completion must be evidenced by actual tests and readback, not a document or commit. See [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) for test results, architecture requirements and existing tool references.
