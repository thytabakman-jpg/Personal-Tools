# Job 6: Dinosaur visual library

## Execution, documentation and handoff

Once the owner approves the six-job sequence, execute this job autonomously, including in-scope edits, moves, refactors, tests, integration and applicable release steps. Resolve uncertainties from existing evidence before asking. Defer only genuinely decision-dependent tasks, complete every independent task, and ask about remaining blockers at the end. Keep this plan, its extended context, shared indexes and cross-job references accurate as tasks close; remove finished work from active queues without erasing durable procedures or essential links. On verified completion, record completion consistently and automatically continue to Job sequence complete. Do not request another routine approval. GitHub-hosted runner minutes still require explicit task-specific permission; use authorised alternatives.

The current job assignment and numbering in this document take precedence over historical job numbers in the linked detailed context. Keep all applicable procedures, links and acceptance criteria; route release to the shared release process.

Build a dinosaur section within My Drawing Library, independently deliverable from the Triangle and study-card work. Reuse shared interactive visual technology when it fits; do not require the other jobs to finish first. [Drawing Library assets](docs/Drawings/) · [Library validator](docs/Check%20Library%20v1.py) · [Shared release process](CLAUDE%20Release.md).

### 6A — Dinosaur anatomical SVG framework and catalogue

- Build a reusable, **editable SVG** anatomy workflow for skeletons and skulls; preserve original source art and styles. Identify bones, teeth, sutures, fenestrae and landmarks where anatomically meaningful; give separable elements stable semantic IDs and sensible grouping.
- Record articulations, anatomical constraints, provenance, reference species/specimen, uncertainty and fossil-supported vs inferred reconstruction. Never treat a traced silhouette or flattened raster as already separated bones; flag ambiguous/hidden boundaries for manual scientific review.
- Support targeted evidence-based changes to individual structures while keeping adjacent anatomy and reference geometry consistent; retain reversible versions and verify editability, not just rendered appearance.
- Establish a dinosaur work queue by **auditing the existing artwork inventory**, not inventing a definitive species list. Initial candidates from the conversation: Microraptor (existing skeleton), Wendiceratops (existing skull/card), Daspletosaurus (verify whether a usable asset exists), then additional inventory-confirmed dinosaurs. Mark every candidate as confirmed asset / reference only / not yet located, with source link and anatomical-completeness status.
- Acceptance: verify an existing Microraptor SVG's real object structure, demonstrate one non-destructive bone-level correction, demonstrate a skull import with explicit separation/uncertainty status, and show the dinosaur catalogue without affecting Triangle functionality.


### Anatomical SVG and dinosaur inventory — detailed context (formerly 5J)

The owner wants to reuse the kind of targeted anatomy correction possible with the Microraptor artwork for other dinosaurs, especially skulls. A skull consists of multiple bones and landmarks, not one editable bone. Separate semantic vector elements where supported by the source; retain sutures, teeth, fenestrae, relationships, specimen provenance and uncertain reconstruction explicitly. Do not assert that current Microraptor bones are separate until inspecting the SVG DOM/path structure. Preserve raster references and original art; automatic tracing alone does not establish scientifically accurate bone separation.

Initial inventory candidates: Microraptor, Wendiceratops, Daspletosaurus (asset existence to verify), and additional dinosaurs identified by an audit of existing artwork. Track each entry's source asset, species/specimen, reference, editable structure, completeness, uncertain anatomy and next repair. The initial framework and catalogue are owned by Job 6; exhaustive reconstruction of every species remains separately tracked work.


Completion requires integrated source, documented evidence and limitations. Queue a useful subset for the shared release process when ready.


## Job 6 detailed source and acceptance

[Detailed dinosaur requirements](CLAUDE%20Job%206%20Extended%20Context.md). The original Microraptor anatomy guidance, source audit, skull/skeleton segmentation, semantic IDs, uncertainty and anatomical QA are retained there. Job 6 owns dinosaur work only, not publication. Deliver a tested, usable dinosaur section independently, and hand release evidence to [shared release](CLAUDE%20Release.md).
