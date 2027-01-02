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

## Task routes

| Task | Start here | Also trace |
| --- | --- | --- |
| Change an individual 3D object | [Runtime artwork index](runtime/README.md#artwork-ownership-index) | [Object contracts and dispatch](runtime/object-definitions.js), shared rendering and the actual scene consumer |
| Change identity, ancestry or concept relationships | [Model guide](model/README.md), [detail topology](model/detail-topology.js) | [Runtime inventory](runtime/object-definitions.js) and actual callers |
| Change floating words or label placement | [Runtime label route](runtime/README.md#floating-words-and-labels) | [Graph content](model/graph.js), special scenes and [map labels](map/map.js) |
| Change camera or scene | [Main geometry](runtime/geometry.js) or [map camera](map/camera.js) | [Runtime boundaries](runtime/README.md#assembly-and-boundaries) and the affected consumer |
| Change selection or navigation | [Navigation](runtime/navigation.js) and [input](runtime/input.js) | [State](runtime/state.js), [hit testing](runtime/object-hit.js) and [focus rendering](runtime/focus-rendering.js) |
| Change learning content or activities | [Education guide](education/README.md) | Its referenced model and runtime consumers |
| Change OBS presentation | [Presentation display](runtime/presentation-display.js) | [Presentation styles](styles/presentation.css) and the actual OBS consumer |
| Change Gallery rendering or identity | [Gallery adapter](../component-gallery-adapter.js) | [Runtime object dispatch](runtime/object-definitions.js) and the [Gallery guide](../../../Triangle%20Gallery/README.md) |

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
