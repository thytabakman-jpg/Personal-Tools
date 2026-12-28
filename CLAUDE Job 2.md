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
| ~~2B Asset identity/dependencies~~ | ~~Resolve stable card addresses, renames and dependencies~~ | **DONE**: the card path is the permanent address; `docs/Card Links v1.py` finds uses, renames and replaces |
| 2C Destination mapping | Connect original question/answer/concept/variation to exact tab or resource | 120 of 120 questions mapped to original answers; all 164 variations show library cards |
| 2D Renderer compatibility | Verify fidelity and source-slot/export behaviour across Library and Study Guide | Passed in a local build; live check open |
| 2E Transfer | Put library cards in the Study Guide | The live link replaces routine transfer; release open |
| 2F Synchronisation | A changed card shows in every place that uses it | Live link at page load, tested locally; live check open |
| 2G Fast publishing | Minimal-step live updates without ordinary site redeployment | After the first release, a library change needs no Study Guide release; live check open |
| 2H Legacy retirement | Replace superseded art; eliminate stale active references and reintroduction paths | Stored copies refreshed on a branch; removal of unused old drawings open |
| 2I Verification | Automated checks and end-to-end readback/render/reconciliation | Automated link test added; live check open |
| 2J Documentation reconciliation | Refresh dated inventories, links, technical contracts and ownership after verified infrastructure changes | Study Guide Knowledge Web inventory dated 2026-12-24; current revalidation open |

## Persistent progress and evidence (update after every assigned task)
A checked box means the **specified acceptance evidence** exists, not merely that code was written. Keep completed boxes checked across agent sessions; re-open only when a regression, changed contract, or failed verification is documented. Record the evidence URL/path, tested source SHA, destination revision, date, and remaining scope in the extended context. `[~]` is not a Markdown checkbox: use `[ ]` with **PARTIAL** or **BLOCKED** in the status text.

| Subjob | Done | Status at documentation review (2026-12-27) | Evidence needed to check off |
|---|---|---|---|
| ~~2A Library source slots~~ | [x] | **DONE**, Library scope; implementation and local Chromium evidence verified | Existing 874-card comparison and source-change reload evidence in extended context |
| 2D Published Library / Study Guide parity | [ ] | OPEN: after the release, compare the live Study Guide with the published library | Published Library and Study Guide readback/render tests |
| ~~2B Identity and dependencies~~ | [x] | **DONE** 2026-12-27 | Rename, second rename, replace, refused cases and reverse lookup tested on a full copy of the library |
| 2C Destination crosswalk | [ ] | PARTIAL: all 120 questions mapped and checked; variations with the same answers use the same cards; the 50 variations with other answers have their own cards | Release of the 80 approved variation questions |
| 2D Renderer compatibility | [ ] | PARTIAL: passed in a local build, including cards with more than one part | Same check on the live site |
| 2E Transfer | [ ] | PARTIAL: the owner reported on 2026-12-28 that release 1 (issue 44) is live; release 2 (issue 45) is in progress | Live check results; both releases merged into `study-guide-source-recovery` |
| 2F Synchronisation | [ ] | PARTIAL: local change, offline, unsafe, missing and forwarding cases passed | Open question 816 on the live site, answer A: the subtitle must be "Is sadness the only concern?" (the copy stored in release 1 has the old subtitle) |
| 2G Fast publishing | [ ] | PARTIAL: same evidence as 2F | Same live check, without a Study Guide release |
| 2H Legacy retirement | [ ] | PARTIAL: all linked stored copies are current on the second branch; old answer drawings remain in the source. The owner left the decision to the agent on 2026-12-28. Removed 552 unused drawings on `study-guide-source-recovery` (`550baf3`) | Release 3 (ICC-System issue 46), then a live check |
| 2I Integrated verification | [ ] | PARTIAL: `test_library_link.mjs` and 480 answer checks pass locally | Live check after each release |
| 2J Documentation reconciliation | [ ] | PARTIAL | Link/branch/source inventory verified and dated after implementation |

## Next executable task
The owner chose the **live link** on 2026-12-27. It is built. Details: "Live link" in the extended context.

1. Release 1 (`claude/library-feedback-120`, `4ff6590`, ICC-System issue 44): live, as reported by the owner on 2026-12-28. 
2. Release 2 (`claude/library-variations-80`, `34fa0eb`, issue 45): the 80 approved variation questions. Both are merged into `study-guide-source-recovery` (`f897ea6`). The owner reported that the publication is in progress.
3. Get the live check results of issues 44 and 45, and the question 816 check (2F).
4. After issue 45 is live: release 3 (`study-guide-source-recovery`, `550baf3`, issue 46). It removes 552 unused old drawings. Do not release `4d28f9c`: it also removed 456 drawings that Theory & Concepts uses.

**Stop condition:** stop before a live edit, deletion, deployment, paid runner, or private-data transfer unless separately authorised. An unavailable permission, ambiguous mapping or revision conflict is a blocker, not permission to improvise.

## End-of-session handoff (maintain, do not reset)
- Last review: 2026-12-27. **2A and 2B are done.** 2C to 2I have local evidence and wait for the live check.
- Study Guide branches: see "Next executable task".
- Not confirmed: publication and the state of the live site. This session has no access to the live Study Guide.
- At handoff, append: completed subjob IDs; checked acceptance criteria; evidence links/SHAs; blocked decisions; exact next action; and whether live, Git, and rendered states match.

## Priority and dependency order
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
