# Native runtime ownership and navigation

The editable runtime is assembled in the exact order specified by [../../manifest.json](../../manifest.json). It uses shared browser lexical bindings, not independent ES modules. This folder owns the main Canvas presentation and interactions; [../model/](../model/) owns semantic identity, [../education/](../education/) owns teaching content, and [../map/](../map/) owns the map-specific camera.

## Manifest-listed runtime inputs

| File | Primary ownership |
| --- | --- |
| `bootstrap.js` | Runtime startup and binding setup |
| `colour.js` | Runtime colour presentation |
| `state.js` | Shared navigation and camera state |
| `object-hit.js` | Object hit testing |
| `geometry.js` | Main Canvas camera, projection, drawing primitives and scene composition |
| `relationship-rendering.js` | Relationship glyph path sampling and painting |
| `focus-rendering.js` | Canvas focus outlines for keyboard selection and parent return |
| `object-definitions.js` | Canonical object contracts and terminal and Ought detail artwork dispatch |
| `object-geometry.js` | Shared 3D object geometry, semantic models, motion parameters and painter |
| `object-rendering.js` | Terminal composition, motion context and fallback; artwork lives in named object files |
| `labels.js` | Runtime label presentation |
| `pad.js` | On-screen navigation pad |
| `semantic-geometry.js` | Semantic stage geometry |
| `animation.js` | Animation timing and frame behaviour |
| `navigation.js` | Containment routes, selection and return context |
| `input.js` | Keyboard/pointer interaction routing |
| `presentation-display.js` | Presentation and OBS output |

This table highlights runtime responsibilities; the manifest lists every assembled input.

## Artwork and file moves

The named `*-object.js` files and `ought-*-detail.js` files currently live directly in this folder. They are assembled into the same shared runtime as the renderers; the [manifest](../../manifest.json) is the load-order authority. [object-definitions.js](object-definitions.js) routes identities to artwork; [object-geometry.js](object-geometry.js) and [object-rendering.js](object-rendering.js) provide shared geometry and composition. Not every inventory entry is an individually authored artwork file.

When grouping artwork or rendering files, preserve the order of the corresponding manifest entries and update actual consumers in the same change. In particular, [the terminal contract test](../../../tests/test_terminal_object_contract.js) discovers `*-object.js` files directly in this folder; [the object ownership tests](../../../tests/test_object_definition_ownership.py) and [neural ownership tests](../../../tests/test_neural_object_ownership.py) use explicit paths. [The contextual navigation check](../../../tools/check_contextual_navigation.py) also names rendering paths and manifest entries. Search for other path consumers, including documentation and Gallery references, before each move; this list is a starting point, not a complete inventory.

## Change routing

- **Wrong 3D terminal image:** inspect `object-definitions.js` identity dispatch, then `geometry.js` projection and `semantic-geometry.js`. Check [the terminal audit](../../../Documentation/Terminal%20Object%20Audit.md) before changing meaning.
- **Every Gallery object looks identical:** trace the selected identity through the [Gallery adapter](../../component-gallery-adapter.js), `object-definitions.js` dispatch and `geometry.js` fallback. Do not add a second Gallery renderer.
- **Incorrect camera, depth, occlusion or zoom:** begin at `geometry.js`. Its camera/projection is canonical for native terminals.
- **Wrong selection, arrow navigation or Back:** inspect `navigation.js`, then `state.js`, `input.js` and `pad.js`.
- **Incorrect motion:** inspect `animation.js` and the specific terminal motion model; preserve reduced-motion semantics.
- **OBS differs from the site:** inspect `presentation-display.js` and the existing presentation consumer. Do not duplicate the scene renderer.

## Boundaries and verification

1. Before relocating a runtime file, trace its manifest position, top-level declarations, shared bindings, tests, Gallery and OBS consumers. A file move is not inherently an architectural improvement.
2. Keep concept identity in model, projection in geometry, teaching interactions in education, and the map camera in map.
3. Preserve all 27 reviewed terminal identities, the generic fallback for unknown identities, semantic distinctions, camera parity, reduced motion and small/expanded renderings.
4. Run focused source tests and build qualification, then inspect native Triangles, Gallery and OBS for any affected presentation change.
5. Follow the [application release and verification route](../../../README.md). Never edit generated `docs/Triangles/` pages as source. Report merge, publication and live read-back as separate outcomes.

This guide is an ownership map, not an additional build or publication authority.
