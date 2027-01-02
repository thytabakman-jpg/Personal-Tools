# Native Triangles runtime agent entry

## Ownership and task routing
Read [README.md](README.md) and the [component map](../README.md). This file is an explicit entry point and is not automatically loaded in every ChatGPT environment.

- `object-definitions.js` owns the canonical object inventory, contracts and dispatch.
- `object-geometry.js` owns shared 3D object geometry.
- `semantic-geometry.js` owns scene layouts and relationship-level drawing.
- `geometry.js` owns main Canvas camera and global scene rendering.
- `relationship-rendering.js` owns relationship glyph sampling and painting.
- `focus-rendering.js` paints keyboard and parent-return focus; `input.js` owns keyboard interaction state.
- Identity and ancestry are governed by [model/detail-topology.js](../model/detail-topology.js).
- Individual object artwork belongs to its actual runtime source file; confirm dispatch before editing.
- Artwork files currently live directly in this folder. For a move, follow the [file-move routes](README.md#artwork-and-file-moves) and update manifest paths, direct test consumers and navigation together while preserving assembly order.

## Safe object workflow
1. Trace the selected object from gallery identity through dispatch to its actual artwork and consumer.
2. Inspect all relevant source and contract files before changing shared rendering.
3. Preserve per-object identity and distinct geometry; never replace missing dispatch with a generic triangle fallback without explicit design approval.
4. For native Architect, Pedagogy, Multi-Object or Show Me the Math assessments, follow the [real tool implementations](../../../../../Reasoning/Tools/README.md) and their specifications. Report unsupported input types rather than substituting an invented tool result.
5. Run relevant regression checks and inspect both standalone object view and Gallery where applicable.

## Completion
Use the [Triangles release guide](../../../README.md). A source commit, merge, build, publication and live verification are separate milestones. Avoid unrelated Study Guide changes.
