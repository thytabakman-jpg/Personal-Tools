# Native runtime ownership and navigation

The editable runtime is assembled in the exact order specified by [../../manifest.json](../../manifest.json). It uses shared browser lexical bindings, not independent ES modules. This folder owns the main Canvas presentation and interactions; [../model/](../model/) owns semantic identity, [../education/](../education/) owns teaching content, and [../map/](../map/) owns the map-specific camera.

**For agents entering through this document:** Choose the task below, then trace the actual caller and [assembly order](../../manifest.json) before editing.

## Shared runtime owners

| File | Primary ownership |
| --- | --- |
| [bootstrap.js](bootstrap.js) | Runtime startup and binding setup |
| [colour.js](colour.js) | Runtime colour presentation |
| [state.js](state.js) | Shared navigation, camera state and motion phase engine |
| [object-hit.js](object-hit.js) | Object hit testing |
| [geometry.js](geometry.js) | Main Canvas camera, projection, drawing primitives and scene composition |
| [relationship-rendering.js](relationship-rendering.js) | Relationship glyph path sampling and painting |
| [focus-rendering.js](focus-rendering.js) | Canvas focus outlines for keyboard selection and parent return |
| [object-definitions.js](object-definitions.js) | Canonical object contracts and terminal and Ought detail artwork dispatch |
| [object-geometry.js](object-geometry.js) | Shared 3D object geometry, semantic models and painter |
| [object-rendering.js](object-rendering.js) | Terminal composition, per-object pacing, motion context and fallback; artwork lives in named object files |
| [labels.js](labels.js) | Runtime label presentation |
| [pad.js](pad.js) | Feelings PAD frame, artwork and axis rendering |
| [semantic-geometry.js](semantic-geometry.js) | Semantic stage geometry |
| [animation.js](animation.js) | Animation timing and frame behaviour |
| [navigation.js](navigation.js) | Containment routes, selection and return context |
| [input.js](input.js) | Keyboard/pointer interaction routing |
| [presentation-display.js](presentation-display.js) | Presentation and OBS output |

This table covers shared runtime responsibilities. The artwork index below covers the remaining manifest-listed runtime inputs. The [manifest](../../manifest.json) is the authoritative complete ordering; entries from model, education and map are interleaved.


## Floating words and labels

- [labels.js](labels.js) measures, positions and paints shared scene labels: vertex names remain horizontal; relationship words follow their projected edge and stay upright. It also handles viewport and portal clearance.
- [geometry.js](geometry.js) collects ordinary scene labels and their anchors. [semantic-geometry.js](semantic-geometry.js) and [pad.js](pad.js) supply special-scene and PAD labels. [graph.js](../model/graph.js) supplies many names and relationship words.
- [is-object.js](is-object.js) draws the Is gyroscope's arc words and central word directly. [affect-object.js](affect-object.js) positions affect lens and model captions directly.
- [object-rendering.js](object-rendering.js) provides the screen-aligned `lab` helper. Individual object painters supply its caption and local anchor; [defence-object.js](defence-object.js) paints response names directly. [thoughts-product-object.js](thoughts-product-object.js) owns the Is × Ought display's text.
- For the Full Triangle map, [map.js](../map/map.js) creates SVG text and [map/camera.js](../map/camera.js) updates its position and orientation, sharing the upright edge rule from labels.js.

## Artwork ownership index

These links identify starting points, not standalone modules. Confirm the paint path and shared dependencies before editing.

**Reviewed terminal identities:** [be-object.js](be-object.js) · [do-object.js](do-object.js) · [reason-object.js](reason-object.js) · [actuality-object.js](actuality-object.js) · [possibility-object.js](possibility-object.js) · [necessity-object.js](necessity-object.js) · [desire-object.js](desire-object.js) · [goal-object.js](goal-object.js) · [value-object.js](value-object.js) · [pleasant-object.js](pleasant-object.js) · [unpleasant-object.js](unpleasant-object.js) · [neutral-object.js](neutral-object.js) · [self-object.js](self-object.js) · [situation-object.js](situation-object.js) · [others-object.js](others-object.js) · [neural-object.js](neural-object.js) · [bodily-object.js](bodily-object.js) · [felt-object.js](felt-object.js) · [choice-object.js](choice-object.js) · [planning-object.js](planning-object.js) · [execution-object.js](execution-object.js) · [context-object.js](context-object.js) · [repetition-object.js](repetition-object.js) · [automaticity-object.js](automaticity-object.js) · [orienting-object.js](orienting-object.js) · [approach-object.js](approach-object.js) · [defence-object.js](defence-object.js).

**Other authored artwork and helpers:** [is-object.js](is-object.js) · [thoughts-product-object.js](thoughts-product-object.js) · [affect-object.js](affect-object.js) · [ought-object.js](ought-object.js) · [valence-object.js](valence-object.js) · [ought-detail-geometry.js](ought-detail-geometry.js). Valence's terminal glyph uses its named terminal painter and the shared valence helper; Feelings and dimensional scenes also use affect artwork.

**Ought detail artwork:** [ought-g-detail.js](ought-g-detail.js) · [ought-c-detail.js](ought-c-detail.js) · [ought-i-detail.js](ought-i-detail.js) · [ought-q-detail.js](ought-q-detail.js) · [ought-sdl-be-detail.js](ought-sdl-be-detail.js) · [ought-sdl-do-detail.js](ought-sdl-do-detail.js) · [ought-sdl-reason-detail.js](ought-sdl-reason-detail.js) · [ought-g3-be-detail.js](ought-g3-be-detail.js) · [ought-g3-do-detail.js](ought-g3-do-detail.js) · [ought-g3-reason-detail.js](ought-g3-reason-detail.js) · [ought-stit-be-detail.js](ought-stit-be-detail.js) · [ought-stit-do-detail.js](ought-stit-do-detail.js) · [ought-stit-reason-detail.js](ought-stit-reason-detail.js) · [ought-w-be-detail.js](ought-w-be-detail.js) · [ought-w-do-detail.js](ought-w-do-detail.js) · [ought-w-reason-detail.js](ought-w-reason-detail.js). [object-definitions.js](object-definitions.js) dispatches the detail identities; [ought-detail-geometry.js](ought-detail-geometry.js) provides shared detail geometry.

The 27 reviewed terminal identities are a subset of the object inventory. Some graph and scene identities share artwork or use scene code; an inventory record alone does not establish a dedicated artwork file.

## Assembly and boundaries

The [manifest](../../manifest.json) determines the exact concatenation sequence, including cross-folder inputs. It places [geometry.js](geometry.js) before [object-definitions.js](object-definitions.js), [object-geometry.js](object-geometry.js), the terminal artwork files and [object-rendering.js](object-rendering.js); semantic artwork and Ought details precede [semantic-geometry.js](semantic-geometry.js). Later inputs include animation, navigation, education, focus, input, map and presentation. Consult the manifest for exact order rather than treating this overview as a dependency graph.

- [object-definitions.js](object-definitions.js) indexes identities and contracts and dispatches terminal and Ought detail painters. It is not the scene renderer.
- [object-geometry.js](object-geometry.js) provides reusable world-space geometry and painting helpers; the main camera remains in [geometry.js](geometry.js).
- Named artwork files implement individual or shared artwork. [object-rendering.js](object-rendering.js) supplies terminal composition, motion context and fallback.
- [semantic-geometry.js](semantic-geometry.js) classifies and arranges semantic scenes and routes drawing; [geometry.js](geometry.js) owns main camera projection and global scene composition. Some semantic projection is also implemented in semantic geometry, so trace the actual path before changing projection.

## Artwork and file moves

The named `*-object.js` files and `ought-*-detail.js` files currently live directly in this folder. They are assembled into the same shared runtime as the renderers; the [manifest](../../manifest.json) is the load-order authority. [object-definitions.js](object-definitions.js) routes identities to artwork; [object-geometry.js](object-geometry.js) and [object-rendering.js](object-rendering.js) provide shared geometry and composition. Not every inventory entry is an individually authored artwork file.

When grouping artwork or rendering files, preserve the order of the corresponding manifest entries and update actual consumers in the same change. In particular, [the terminal contract test](../../../tests/test_terminal_object_contract.js) discovers `*-object.js` files directly in this folder; [the object ownership tests](../../../tests/test_object_definition_ownership.py) and [neural ownership tests](../../../tests/test_neural_object_ownership.py) use explicit paths. [The contextual navigation check](../../../tools/check_contextual_navigation.py) also names rendering paths and manifest entries. Search for other path consumers, including documentation and Gallery references, before each move; this list is a starting point, not a complete inventory.

## Change routing

- **Wrong 3D terminal image:** inspect `object-definitions.js` identity dispatch, then `geometry.js` projection and `semantic-geometry.js`. Check [the terminal audit](../../../Documentation/Terminal%20Object%20Audit.md) before changing meaning.
- **Every Gallery object looks identical:** trace the selected identity through the [Gallery adapter](../../component-gallery-adapter.js), `object-definitions.js` dispatch and `geometry.js` fallback. Do not add a second Gallery renderer.
- **Incorrect camera, depth, occlusion or zoom:** begin at `geometry.js`. Its camera/projection is canonical for native terminals.
- **Wrong selection, arrow navigation or Back:** inspect `navigation.js`, then `state.js`, `input.js` and `pad.js`.
- **Incorrect motion:** inspect `animation.js` and the specific terminal motion model; preserve reduced-motion semantics.
- **Rotation or object animation:** [state.js](state.js) owns the shared phase engine and motion maths; [animation.js](animation.js) drives the native frame; [geometry.js](geometry.js) applies the parent rotation. For Is use [is-object.js](is-object.js), for Feelings use [pad.js](pad.js), and for terminal artwork follow [object-rendering.js](object-rendering.js) to its named painter. For Gallery playback and seeking, also trace [component-isolated-view.js](../../component-isolated-view.js) and the [Gallery interface](../../../../Triangle%20Gallery/Triangle%20Gallery%20Interface.js). Gallery seek reconstructs a pose at the current settings, while native playback advances incrementally; the map also uses the shared phase engine. Object-specific internal pacing remains in object-rendering.js.
- **OBS differs from the site:** inspect `presentation-display.js` and the existing presentation consumer. Do not duplicate the scene renderer.

## Boundaries and verification

1. Before relocating a runtime file, trace its manifest position, top-level declarations, shared bindings, tests, Gallery and OBS consumers. A file move is not inherently an architectural improvement.
2. Keep concept identity in model, projection in geometry, teaching interactions in education, and the map camera in map.
3. Preserve all 27 reviewed terminal identities, the generic fallback for unknown identities, semantic distinctions, camera parity, reduced motion and small/expanded renderings.
4. Run focused source tests and build qualification, then inspect native Triangles, Gallery and OBS for any affected presentation change.
5. Follow the [application release and verification route](../../../README.md). Never edit generated `docs/Triangles/` pages as source. Report merge, publication and live read-back as separate outcomes.

This guide is an ownership map, not an additional build or publication authority.
