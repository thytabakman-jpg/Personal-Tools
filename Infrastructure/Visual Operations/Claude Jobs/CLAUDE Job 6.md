# Job 6: Dinosaur visual library

**For agents entering through this document:**

**Owner-approved execution decisions:** Follow [the five current decisions](../../../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.



**Cross-system authority:** [ICC-System Claude guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/CLAUDE.md) and [Study Guide source guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) describe the separate Study Guide/Triangles system. Job 6 owns editable dinosaur artwork in Personal-Tools; a Library asset is not automatically an approved Study Guide asset or a deployed Triangle component.

## Starting Point


### Start here

**Outcome:** My Drawing Library provides a discoverable dinosaur catalogue and a reversible, genuinely editable SVG anatomy workflow. Learners can identify supported bones, teeth, sutures, fenestrae and landmarks while distinguishing fossil evidence from inference; editors can correct a named structure without destroying the original artwork or adjacent anatomy.

| Stage | Work | Acceptance |
| --- | --- | --- |
| 6A | Source and candidate inventory | Actual asset status and scientific provenance |
| 6B | Anatomy data model and SVG structure | Stable semantic IDs, real editable groups and uncertainty |
| 6C | Dinosaur catalogue and Library integration | Discoverable entries without duplicate source ownership |
| 6D | Microraptor bone-level repair demonstration | Reversible, anatomically justified targeted change |
| 6E | Skull import/separation demonstration | Verified boundaries and explicit uncertain regions |
| 6F | Pedagogy and scientific QA | Accurate teaching labels and evidence/inference distinction |
| 6G | Rendering and regression verification | Actual desktop/mobile and preservation checks |
| 6H | Source alignment and release handoff | Revision-pinned evidence and independently releasable subset |

**Authoritative checklist:** Eight checkboxes, **6A–6H**, below. [Job 6 Evidence](../../../docs/Job%206%20Evidence%20v1.md) is the evidence register, not a competing task list. The original 6A anatomical framework and formerly 5J technical material remain below as reference procedures; the new 6A–6H tasks partition that work without deleting it. Inspect existing assets and implementation before creating anything. Zero verified tasks does not imply zero prior work.

**Workflow:** For each task, complete **Do → Deliver → Complete when**, record the exact source path/SHA, scientific source or limitation, before/after SVG and observed browser/editability tests in Job 6 Evidence, then check the task and commit. Work on independent tasks if a specimen, reference or owner decision is unavailable. Never invent a species list, a fossil-supported boundary or an owner approval.

**Primary links:** [Evidence register](../../../docs/Job%206%20Evidence%20v1.md) · [Extended anatomical context](../Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md) · [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) · [Canonical drawings](../../../docs/Drawings/) · [Library app](../../../docs/Library%20App%20v1.js) · [Library instructions](../../../docs/AGENTS.md) · [Shared release](../CLAUDE%20Release.md).

## Ownership and Authority


### Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](../../../docs/Organized%20Folders%20v1.md) and [the dependency audit](../../../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`; verify with both `--check` commands and `python3 "docs/Check Library v1.py"`. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

## Operating Instructions


### Active checklist

- [ ] **6A. Audit dinosaur assets and references**
  - **Do:** Inspect actual canonical Library SVGs, catalogue entries and references for Microraptor, Wendiceratops, Daspletosaurus and any other discovered dinosaurs. Distinguish confirmed editable asset, image/reference only and not located. Identify species/specimen, provenance, completeness and fossil-supported versus inferred anatomy.
  - **Deliver:** Source/SHA-linked candidate inventory and uncertainty register in [Job 6 Evidence](../../../docs/Job%206%20Evidence%20v1.md).
  - **Complete when:** All known candidates have an evidence-backed status and relevant existing assets are accounted for without inventing missing species or asserting anatomical completeness.
- [ ] **6B. Define and implement editable anatomical SVG structure**
  - **Do:** Inspect actual SVG DOM/path/group structure; design stable semantic IDs for supported bones, teeth, sutures, fenestrae and landmarks. Preserve original geometry, style and reference artwork. Distinguish directly supported boundaries, interpretive segmentation and unresolved regions; avoid falsely converting a silhouette or traced raster into separate verified bones.
  - **Deliver:** Reusable editable anatomy schema/workflow, mapping of source elements to semantic structures, reversible versions and tested edit operations.
  - **Complete when:** A named supported structure can be independently selected and changed without altering unrelated anatomy, with scientific confidence and original reconstruction retained.
- [ ] **6C. Integrate dinosaur catalogue and navigation**
  - **Do:** Organise inventory-confirmed assets into meaningful dinosaur/specimen entries, showing source, anatomy completeness, editable status and evidence/uncertainty. Preserve existing Library tabs, catalogue IDs and canonical-to-mirror ownership.
  - **Deliver:** Canonical catalogue/UI changes and browser-based discoverability evidence.
  - **Complete when:** All in-scope confirmed assets are findable with accurate labels and no duplicate canonical art, broken links or unrelated Library regressions.
- [ ] **6D. Demonstrate reversible Microraptor correction**
  - **Do:** Verify that the existing Microraptor asset contains actual editable structures; select a specific bone-level correction supported by anatomy evidence. Make a targeted non-destructive change, preserving adjacent structures and the original version.
  - **Deliver:** Before/after editable SVG, changed element IDs, anatomical basis, uncertainty, rollback and observed edit test.
  - **Complete when:** The correction is demonstrably bone-level, anatomically justified, reversible and rendered accurately; if source structure cannot support it, record the precise blocker instead of claiming success.
- [ ] **6E. Demonstrate skull import and anatomical separation**
  - **Do:** Choose an existing source-confirmed skull, inspect reference quality and distinguish independently editable bones from drawn lines, inferred sutures and obscured anatomy. Import or segment only where evidence permits; retain unresolved boundaries explicitly.
  - **Deliver:** Skull SVG and provenance, semantic bone/landmark map, supported/uncertain boundary annotations, editability demonstration and rollback.
  - **Complete when:** At least one supported skull structure can be selected and edited independently and anatomical uncertainty is accurately communicated; a flattened trace alone does not qualify.
- [ ] **6F. Review anatomical accuracy and teaching value**
  - **Do:** Check specimen attribution, label-to-structure alignment, fossil/inference status, visual hierarchy, readable relationships and likely learner misconceptions. Compare before/after teaching meaning and distinguish source-backed claims from reconstruction choices. When native Pedagogy can execute, record the actual run; otherwise label manual review.
  - **Deliver:** Revision-bound scientific/pedagogical QA matrix with sources, findings, corrections and rechecks.
  - **Complete when:** Each released teaching claim and visible anatomy label is source-grounded or explicitly qualified; actionable errors are repaired and rechecked. Native tool output alone does not certify anatomical correctness.
- [ ] **6G. Verify real Library rendering and safe edits**
  - **Do:** Test actual desktop/mobile navigation, source art fidelity, SVG edit/select/undo/redo/reload, visibility and grouping, unsupported structures, catalogue filters and canonical/mirror parity. Check Feedback, People, All Answers and Triangle regression safety.
  - **Deliver:** Expected/observed browser and editability tests, source SHAs, failed cases and repaired regressions.
  - **Complete when:** In-scope catalogue and anatomical operations work in the real Library without destructive edits or unrelated regressions; untested environments remain explicitly identified.
- [ ] **6H. Reconcile evidence, source and release handoff**
  - **Do:** Confirm the actual source revisions, catalogue IDs, reference/provenance records, semantic SVG structure, mirrored assets, regression checks, remaining uncertainty and rollback. Package an independently releasable verified subset for the shared release process.
  - **Deliver:** Final [Job 6 Evidence](../../../docs/Job%206%20Evidence%20v1.md) reconciliation, implementation SHAs, tested counts, limitations and publication instructions.
  - **Complete when:** 6A–6G have verified dispositions and a release operator can identify the exact accepted source and rollback without rediscovering undocumented work.

## Verification and Completion


### Completion and handoff

**Close a task** only when its acceptance evidence and source revision are recorded. **Close Job 6** only with **8/8 verified checkboxes**, corresponding evidence statuses DONE, independently editable source-confirmed anatomy demonstrations, scientific/pedagogical QA, browser regressions and release handoff. If incomplete, report verified count/8, remaining IDs, specimen-specific blockers and tested source SHA. An independently qualified subset may be handed off for early release without claiming all eight tasks are done.

**Ownership:** Job 6 owns dinosaur anatomy and its Library section. Job 5 owns shared Triangle preview/adapter infrastructure and can be reused without blocking independent dinosaur work. Job 4 owns production Triangle choreography. The **shared release process** owns publication and live verification, not Job 6. No paid or limited Actions allowances without explicit task-specific permission.

### Execution, documentation and handoff

**Blockers are costly incomplete work, not successful outcomes.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Recording a blocker never counts as completing the task. Do not ask the owner mid-run; continue independent work and revisit after all six jobs.

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Check only directly relevant files, linked instructions and obvious references. Make reasonable reversible choices. For a decision that cannot responsibly be made, document the exact question and missing information in this job's files, defer only dependent tasks and finish all independent work without asking the owner. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; retain checked 6A–6H tasks and revision-bound evidence; remove only obsolete duplicate queues without erasing durable procedures or essential links. At this job's end, record an explicit task inventory, verified completed count, defensible completion percentage, unfinished tasks, exact blockers and information needed to resolve them. Continue automatically to Job sequence complete even if this job remains partially incomplete. After all six jobs, revisit its blockers using later findings, update its report and leave unresolved questions in this job's files. Unresolved questions belong only in this job's documentation, never as questions in the owner's chat. Send no intermediate chat messages; after the six-job sequence and retry pass, send only one concise final chat message containing the verified completion percentage for each of Jobs 1–6; keep all detailed explanations and questions in the job files. Do not request routine approval. Use authorized free compute; paid or limited allowances require explicit task-specific permission.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

Build a dinosaur section within My Drawing Library, independently deliverable from the Triangle and study-card work. Reuse shared interactive visual technology when it fits; do not require the other jobs to finish first. [Drawing Library assets](../../../docs/Drawings/) · [Library validator](../../../docs/Check%20Library%20v1.py) · [Shared release process](../CLAUDE%20Release.md).

#### 6A — Dinosaur anatomical SVG framework and catalogue

- Build a reusable, **editable SVG** anatomy workflow for skeletons and skulls; preserve original source art and styles. Identify bones, teeth, sutures, fenestrae and landmarks where anatomically meaningful; give separable elements stable semantic IDs and sensible grouping.
- Record articulations, anatomical constraints, provenance, reference species/specimen, uncertainty and fossil-supported vs inferred reconstruction. Never treat a traced silhouette or flattened raster as already separated bones; flag ambiguous/hidden boundaries for manual scientific review.
- Support targeted evidence-based changes to individual structures while keeping adjacent anatomy and reference geometry consistent; retain reversible versions and verify editability, not just rendered appearance.
- Establish a dinosaur work queue by **auditing the existing artwork inventory**, not inventing a definitive species list. Initial candidates from the conversation: Microraptor (existing skeleton), Wendiceratops (existing skull/card), Daspletosaurus (verify whether a usable asset exists), then additional inventory-confirmed dinosaurs. Mark every candidate as confirmed asset / reference only / not yet located, with source link and anatomical-completeness status.
- Acceptance: verify an existing Microraptor SVG's real object structure, demonstrate one non-destructive bone-level correction, demonstrate a skull import with explicit separation/uncertainty status, and show the dinosaur catalogue without affecting Triangle functionality.


#### Anatomical SVG and dinosaur inventory — detailed context (formerly 5J)

The owner wants to reuse the kind of targeted anatomy correction possible with the Microraptor artwork for other dinosaurs, especially skulls. A skull consists of multiple bones and landmarks, not one editable bone. Separate semantic vector elements where supported by the source; retain sutures, teeth, fenestrae, relationships, specimen provenance and uncertain reconstruction explicitly. Do not assert that current Microraptor bones are separate until inspecting the SVG DOM/path structure. Preserve raster references and original art; automatic tracing alone does not establish scientifically accurate bone separation.

Initial inventory candidates: Microraptor, Wendiceratops, Daspletosaurus (asset existence to verify), and additional dinosaurs identified by an audit of existing artwork. Track each entry's source asset, species/specimen, reference, editable structure, completeness, uncertain anatomy and next repair. The initial framework and catalogue are owned by Job 6; exhaustive reconstruction of every species remains separately tracked work.


Completion requires integrated source, documented evidence and limitations. Queue a useful subset for the shared release process when ready.


### Job 6 detailed source and acceptance

[Detailed dinosaur requirements](../Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md). The original Microraptor anatomy guidance, source audit, skull/skeleton segmentation, semantic IDs, uncertainty and anatomical QA are retained there. Job 6 owns dinosaur work only, not publication. Deliver a tested, usable dinosaur section independently, and hand release evidence to [shared release](../CLAUDE%20Release.md).
