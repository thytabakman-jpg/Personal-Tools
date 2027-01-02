# Triangles education components

## Purpose and ownership
This folder owns learner-facing curriculum, teaching views, exploration, activities, research and companion interactions. The [component router](../README.md) defines subsystem boundaries. The [model](../model/README.md) owns concept identity; [runtime](../runtime/README.md) owns the native Canvas renderer.

## Task routes
| Task | Start with |
| --- | --- |
| Learning views | [learn.js](learn.js), [learn-visuals.js](learn-visuals.js) |
| Exploration | [explore.js](explore.js) |
| Curriculum | [curriculum-data-1.js](curriculum-data-1.js), [curriculum-data-2.js](curriculum-data-2.js) |
| Companion interaction | [companion.js](companion.js), [companion-enrichment.js](companion-enrichment.js) |
| Teaching diagrams | [diagrams.js](diagrams.js) |
| Object detail presentation | [object-detail.js](object-detail.js) |
| Activities and motion lab | [motion-lab.js](motion-lab.js) |

## Change and verification
Inspect the relevant learning interaction and its semantic inputs before editing. Distinguish pedagogy of the educational view from the quality of the 3D object's native artwork. For named native tool assessments use the [tool router](../../../../../Reasoning/Tools/README.md), not an unlabelled substitute. Check actual navigation and consumer output; use the [Triangles application guide](../../../README.md) for release verification.
