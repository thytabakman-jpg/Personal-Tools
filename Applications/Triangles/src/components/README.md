# Triangles component ownership

**For agents entering through this document:** Choose the subsystem below, then trace its manifest order and consumers before changing code.

This directory contains the editable, manifest-assembled components of the standalone Triangles application. The authoritative assembly and load order is [../manifest.json](../manifest.json). The application entry point and release boundaries are documented in [../../README.md](../../README.md).

## Where to make a change

| Directory | Owns | Does not own |
| --- | --- | --- |
| [model/](model/) | Concept graph, semantic identity, topology, object registry, visual definitions and palettes | Canvas projection or teaching UI |
| [runtime/](runtime/) | Main Canvas renderer, 3D terminal glyphs, state, navigation, animation, input and OBS presentation | Map-specific camera or authored concept identity |
| [education/](education/) | Learner panels, curriculum, activities, research, review and companion interactions | Core projection and graph authority |
| [map/](map/) | Map camera, occupancy, map view and transitions | Main terminal-object camera |
| [styles/](styles/) | CSS presentation | Canvas-drawn geometry |

For runtime file-by-file ownership, common failure routes and the main runtime responsibilities, use the [runtime README](runtime/README.md). This map is scoped to the runtime and does not replace the application release procedure.

The bundle prefix/suffix files at this level are assembly boundaries. Keep them at the root unless the build contract is deliberately changed and verified.

## Find and repair

1. Identify the observable defect and its owner above. For a terminal-object visual, begin with [runtime/object-definitions.js](runtime/object-definitions.js) and the named artwork file, then [runtime/geometry.js](runtime/geometry.js), [runtime/semantic-geometry.js](runtime/semantic-geometry.js) and [model/visual-definitions.js](model/visual-definitions.js) as relevant.
2. Follow the actual assembly sequence in [../manifest.json](../manifest.json). These files share bindings in a concatenated browser runtime; changing file order or moving code can alter behaviour.
3. Check the existing consumer and relevant test before changing an interface. The [Gallery adapter](../component-gallery-adapter.js) consumes the shared renderer; the Study Guide is published separately.
4. Repair existing tests when they are obsolete or misleading. Do not add duplicate tests or extra gates merely because a file changed.
5. Build and verify through the [application procedures](../../README.md), distinguishing source changes from publication. Generated Pages output is not editable authority.

## Ownership rules

- Model defines what a concept means; runtime determines how it is projected; education determines how it is taught.
- The map camera and the native Canvas camera are separate owners.
- Prefer a focused repair in the existing owner over a new subsystem, wrapper or duplicated implementation.
- Preserve the OBS presentation and Gallery transport contracts.
- Keep this document as a current navigation map, not a historical change log.


## Subsystem entry points

- [Model](model/README.md) and [model agent boundaries](model/AGENTS.md): identity and semantic ownership.
- [Runtime](runtime/README.md) and [runtime agent boundaries](runtime/AGENTS.md): 3D object drawing and scene presentation.
- [Education](education/README.md) and [education agent boundaries](education/AGENTS.md): learning views and curriculum.
- [Map](map/README.md): map camera, presentation and occupancy.
- Styles: [base.css](styles/base.css) owns shared styling; [companion.css](styles/companion.css), [motion-map.css](styles/motion-map.css) and [presentation.css](styles/presentation.css) own their named views. CSS assembly order is in the [manifest](../manifest.json).
