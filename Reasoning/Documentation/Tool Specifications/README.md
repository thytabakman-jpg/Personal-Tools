# Native tool specifications

## Authority
This directory owns tool-specific normative definitions. Implementations live in [Tools](../../Tools/README.md); reusable services live in [Core](../../Core/README.md). The [documentation router](../README.md) explains how to select a tool and the [operations guide](../Operations.md) covers execution.

## Select a specification
| Question | Document |
| --- | --- |
| How is architecture assessed? | [Architect Specification](Architect%20Specification.md) |
| How is pedagogical quality assessed? | [Pedagogy Specification](Pedagogy%20Specification.md) |
| How are objects compared? | [Multi-Object Specification](Multi-Object%20Specification.md) |
| How is a goal evaluated? | [Goal Specification](Goal%20Specification.md) |
| How is integrity evaluated? | [Integrity Specification](Integrity%20Specification.md) |
| How are mathematical claims assessed? | [Show Me the Math Specification](Show%20Me%20The%20Math%20Specification.md) |

Other specifications in this folder remain authoritative for their named tools. Confirm the exact filename in the current directory before following a route.

## Working method
Read the selected specification and actual executable together. Distinguish intended capability, currently implemented capability, and supported inputs. If they differ, report the mismatch; do not infer that the specification alone proves execution works. Preserve the tool's identity and record reproducible evidence from a real run. Navigate back to the [Reasoning index](../../README.md) for cross-tool work.
