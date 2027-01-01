# Job 6 extended context: Dinosaur visual library

**For agents entering through this document:**

[Job 6](../Claude%20Jobs/CLAUDE%20Job%206.md) · [Shared context](CLAUDE%20Extended%20Context.md) · [Release](../Integration/CLAUDE%20Release.md)


**Cross-system authority:** [ICC-System Claude guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/CLAUDE.md) and [Study Guide source guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) describe the separate Study Guide/Triangles system. Job 6 owns editable dinosaur artwork in Personal-Tools; a Library asset is not automatically an approved Study Guide asset or a deployed Triangle component.

## Role and Scope


### Role and Scope

#### Preserved original anatomical scope (formerly Job 5J)

The owner wants to reuse targeted anatomical corrections possible with the Microraptor artwork for other dinosaurs, especially skulls. A skull consists of multiple bones and landmarks, not one editable bone. Separate semantic vector elements where supported by the source; retain sutures, teeth, fenestrae, relationships, specimen provenance and uncertain reconstruction explicitly. Do not assert that current Microraptor bones are separate until inspecting the SVG DOM/path structure. Preserve raster references and original art; automatic tracing alone does not establish scientifically accurate bone separation.

Initial inventory candidates: Microraptor, Wendiceratops, Daspletosaurus (asset existence to verify), and additional dinosaurs identified by an audit of existing artwork. Track each entry's source asset, species/specimen, reference, editable structure, completeness, uncertain anatomy and next repair. The initial framework and catalogue are Job 6; exhaustive reconstruction of every species remains separately tracked work.

## Starting Point


### Starting Point

#### Current task routing and educational acceptance

The authoritative [Job 6 checklist](../Claude%20Jobs/CLAUDE%20Job%206.md#active-checklist) contains **eight tasks, 6A–6H**. [Job 6 Evidence](../../docs/Job%206%20Evidence%20v1.md) records source-confirmed asset availability, specimen/provenance, anatomy element IDs, uncertainty, targeted edits, browser tests, scientific/Pedagogy QA and release handoff. The older single **6A** anatomical framework and historical **5J** content are preserved below as detailed requirements, not a second active task queue.

**Anatomical evidence contract:** For each named bone, suture, tooth, fenestra or landmark, connect the SVG ID to an actual source path/group, scientific reference and specimen context. Distinguish fossil-supported geometry, inferred reconstruction and unresolved/occluded regions. Keep original artwork, exact reference provenance, reversibility and adjacent anatomy. Do not infer that a raster trace or one merged path is a scientifically separated skull.

**Pedagogical acceptance:** A learner must be able to identify what structure a label refers to, how it relates to neighbouring structures and what remains uncertain. Test the actual label-to-structure relationship and likely misconceptions rather than only SVG syntax or aesthetic quality. Native Pedagogy may supplement, but cannot certify scientific correctness or actual browser behaviour.

**Source and release boundary:** Job 6 is independent dinosaur catalogue/anatomy implementation. Job 5 owns shared interactive Library runtime where useful; no dependency on Job 5 completion for independent dinosaur work. The [shared release process](../Integration/CLAUDE%20Release.md) alone owns publication/live verification. For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task.

## Ownership and Authority


### Ownership and Authority

#### Source references

[Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) · [Drawings](../../docs/Drawings/) · [Library application](../../docs/Library%20App%20v1.js) · [Library instructions](../../docs/AGENTS.md) · [SVG component repair plugin](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) · [Job 5 interactive previews](../Claude%20Jobs/CLAUDE%20Job%205.md).

## Navigation


### Navigation

#### Repository layout cross-reference (current)

For Drawing Library assets, the canonical editable files are under `docs/Drawings/`, `docs/Feedback/` and the original files in `docs/`. The categorized `docs/Artwork/` and organized `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` folders are synchronized copies, not alternative editing sources. Consult [Organized Folders v1](../../docs/Organized%20Folders%20v1.md) and [Drawing Library Dependency Audit v1.0](../Drawing%20Library%20Dependency%20Audit%20v1.0.md). After canonical edits, run `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`, then check both mirrors and catalogue integrity. Preserve legacy public artwork URLs and saved browser edits. This cross-reference supplements, rather than supersedes, the task-specific requirements and links above.

## Verification and Completion


### Verification and Completion

#### Independent execution and verification

- Audit actual existing artwork and source structure before designing a new dinosaur section. Preserve all useful assets and avoid duplicates.
- Catalogue dinosaur visuals by species/specimen, source, reference and completeness; distinguish scientifically supported reconstruction from inference.
- Build a reversible editable anatomy workflow for skull and skeletal SVG elements, using stable IDs, semantic grouping and preservation of original geometry and style.
- Demonstrate a Microraptor bone-level correction and a skull import or separation example, with anatomy review and uncertainty recorded.
- Where useful, reuse interactive renderer and transition technology from [Job 5](../Claude%20Jobs/CLAUDE%20Job%205.md), without requiring Job 5 completion or duplicating the Triangle engine.
- Test Library navigation, responsive layout, asset preservation, rendering, edit reversibility and regression safety; record exact source revision and handoff to [shared release](../Integration/CLAUDE%20Release.md).
