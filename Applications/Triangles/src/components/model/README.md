# Triangles semantic model

## Ownership
This folder owns concept identity, graph structure, semantic relationships, object registry, palettes and visual definitions. The [component router](../README.md) owns subsystem boundaries. [Runtime](../runtime/README.md) owns Canvas rendering, camera and interactions; [education](../education/README.md) owns learner-facing content; [map](../map/README.md) owns map-specific presentation.

## Task routes
| Task | Source |
| --- | --- |
| Concept graph | [graph.js](graph.js) |
| Semantic meaning | [semantics.js](semantics.js) |
| Object identity registry | [object-registry.js](object-registry.js) |
| Detail ancestry/topology | [detail-topology.js](detail-topology.js) |
| Palette definitions | [palettes.js](palettes.js) |
| Visual definitions | [visual-definitions.js](visual-definitions.js) |
| Spatial evidence | [space-evidence.js](space-evidence.js) |

## Verification and recovery
Trace model consumers in runtime, education and map before editing identities. Do not fix a drawing defect by silently changing semantic identity. Preserve existing keys and contracts unless every consumer and migration path is accounted for. Use the [Triangles application guide](../../../README.md) for build, release and live verification.
