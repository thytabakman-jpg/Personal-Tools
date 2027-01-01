# Terminal Object Audit: P0 inventory and P1 contract

Status: **source inventory complete; initial three-object code implementation committed; publication not verified**. Browser visual grading is optional and does not block code repairs. Do not infer a visual grade from code alone.

## Source-of-truth paths
- `staged/components/runtime/geometry.js`: `reviewedTerminalGlyph` accepted dispatch and legacy `terminalGlyph` fallback.
- `staged/components/runtime/semantic-geometry.js`: semantic layout and special dimensional geometry.
- `staged/components/runtime/animation.js`: frame clocks, transition rendering and reduced-motion integration.
- `staged/components/runtime/presentation-display.js`: optional OBS glow.
- `staged/component-gallery-adapter.js`: Gallery uses the native shared component transport.
- `staged/components/model/object-registry.js`: hierarchical detail objects, not glyph registration.

## P0: effective reviewed terminal identities (27)
| Family | Identities | Source-level finding |
| --- | --- | --- |
| Normative/action | Be, Do, Reason, Desire, Goal, Value | Predominantly 2D arrows, rings and paths |
| Modal | Actuality, Possibility, Necessity | Screen-space circles/branches; limited depth differentiation |
| Valence | Pleasant, Unpleasant, Neutral | 2D continuum with highlighted marker |
| Affect/body | Neural, Bodily, Felt | 2D waveform, neuron branches and intensity rings |
| Social/context | Self, Situation, Others, Context | 2D agents, boundaries and directed influence |
| Action process | Choice, Planning, Execution, Repetition, Automaticity | 2D branches, trajectories and moving cues |
| Reactive | Orienting, Approach, Defence | 2D stimulus/agent trajectories |

The fallback renderer contains additional generic branches, but the 27 names above are intercepted by the reviewed dispatch. Its generic branches are not evidence that those 27 are still rendered there.

## Why they appear flat
`reviewedTerminalGlyph` defines `p=([x,y])=>({x:at.x+r*x,y:at.y+r*y})`; the shared drawing helpers accept 2D coordinates. Rotation and animation of these paths do not produce camera-dependent occlusion or 3D volume. The main `project(v,camera)` function, by contrast, accepts 3D world coordinates and perspective. This is a local terminal-glyph implementation gap, not a reason to replace the entire Canvas renderer.

## Optional browser visual review
For each of 27 identities, capture the same canonical native component in Triangles and Gallery at front, 45-degree oblique and side camera poses, compact and expanded sizes, static and moving, plus reduced motion. Grade (0–5): depth evidence, silhouette, occlusion, material consistency, motion meaning, conceptual distinction, interaction affordance, legibility. Compare actual frame captures before selecting redesigns. Also test OBS glow and pointer hit regions. **No visual grade assigned yet; this is not a release prerequisite.**

## Priority pilot
1. **Possibility:** 3D branching alternatives, simultaneously visible; no selection implied.
2. **Choice:** same branching grammar, but selected path and alternatives remain distinguishable.
3. **Necessity:** invariant present in multiple spatially separated contexts, not simply three copies of a triangle.

## P1 contract
Build pure reusable primitives for camera-aware 3D projection, polyline depth ordering, and surface visibility. Keep projection mathematics independent of DOM/Canvas, with isolated tests. Integrate into production only after the pilot passes visual and functional qualification; do not change Gallery adapters, native IDs, existing clocks, or published release artifacts as part of the isolated primitive job.

## Practical completion status
- Source inventory: complete.
- Initial Possibility/Choice/Necessity code: committed to the canonical renderer.
- Isolated 3D primitives: committed; avoid maintaining competing production projection implementations.
- Full production release: **not verified or published from this work**. Build and test, publish generated artifacts, and verify the live Pages result before declaring the user request complete.
- Browser visual grading: optional quality follow-up, not a blocker.
