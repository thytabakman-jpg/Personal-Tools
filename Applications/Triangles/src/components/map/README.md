# Triangles map presentation

## Ownership
This folder owns the full-map camera and map-specific rendering and occupancy calculations. The [component router](../README.md) defines its boundary. The [model](../model/README.md) owns semantic identity, and [runtime](../runtime/README.md) owns the main Canvas stage.

## Source map
| File | Responsibility |
| --- | --- |
| [camera.js](camera.js) | Map camera and viewport behaviour |
| [map.js](map.js) | Map representation and drawing |
| [occupancy.js](occupancy.js) | Spatial occupancy and fitting |

## Verification and recovery
For a map-only framing issue, inspect camera and occupancy together. For wrong semantic relationships, inspect the model instead. For an object drawing defect also visible in the native stage, use runtime rather than duplicating geometry here. Trace the actual map consumer and use the [Triangles application guide](../../../README.md) for build and publication verification.
