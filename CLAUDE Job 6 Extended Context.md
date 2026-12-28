# Job 6 extended context: Dinosaur visual library

[Job 6](CLAUDE%20Job%206.md) · [Shared context](CLAUDE%20Extended%20Context.md) · [Release](CLAUDE%20Release.md)

## Preserved original anatomical scope (formerly Job 5J)

The owner wants to reuse targeted anatomical corrections possible with the Microraptor artwork for other dinosaurs, especially skulls. A skull consists of multiple bones and landmarks, not one editable bone. Separate semantic vector elements where supported by the source; retain sutures, teeth, fenestrae, relationships, specimen provenance and uncertain reconstruction explicitly. Do not assert that current Microraptor bones are separate until inspecting the SVG DOM/path structure. Preserve raster references and original art; automatic tracing alone does not establish scientifically accurate bone separation.

Initial inventory candidates: Microraptor, Wendiceratops, Daspletosaurus (asset existence to verify), and additional dinosaurs identified by an audit of existing artwork. Track each entry's source asset, species/specimen, reference, editable structure, completeness, uncertain anatomy and next repair. The initial framework and catalogue are Job 6; exhaustive reconstruction of every species remains separately tracked work.

## Independent execution and verification

- Audit actual existing artwork and source structure before designing a new dinosaur section. Preserve all useful assets and avoid duplicates.
- Catalogue dinosaur visuals by species/specimen, source, reference and completeness; distinguish scientifically supported reconstruction from inference.
- Build a reversible editable anatomy workflow for skull and skeletal SVG elements, using stable IDs, semantic grouping and preservation of original geometry and style.
- Demonstrate a Microraptor bone-level correction and a skull import or separation example, with anatomy review and uncertainty recorded.
- Where useful, reuse interactive renderer and transition technology from [Job 5](CLAUDE%20Job%205.md), without requiring Job 5 completion or duplicating the Triangle engine.
- Test Library navigation, responsive layout, asset preservation, rendering, edit reversibility and regression safety; record exact source revision and handoff to [shared release](CLAUDE%20Release.md).

## Source references

[Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) · [Drawings](docs/Drawings/) · [Library application](docs/Library%20App%20v1.js) · [Library instructions](docs/AGENTS.md) · [SVG component repair plugin](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) · [Job 5 interactive previews](CLAUDE%20Job%205.md).

## Repository layout cross-reference (current)

For Drawing Library assets, the canonical editable files are under `docs/Drawings/`, `docs/Feedback/` and the original files in `docs/`. The categorized `docs/Artwork/` and organized `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` folders are synchronized copies, not alternative editing sources. Consult [Organized Folders v1](docs/Organized%20Folders%20v1.md) and [Drawing Library Dependency Audit v1.0](Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md). After canonical edits, run `python3 "docs/Sync Library v1.py" --write` and `python3 "docs/Sync Artwork v1.py" --write`, then check both mirrors and catalogue integrity. Preserve legacy public artwork URLs and saved browser edits. This cross-reference supplements, rather than supersedes, the task-specific requirements and links above.
