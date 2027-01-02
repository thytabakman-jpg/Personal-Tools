# Shared reasoning core

## Purpose and ownership
This folder contains reusable implementation services consumed by the native reasoning tools. It does not independently define each tool's assessment methodology. Begin with the [Reasoning index](../README.md), then the [tool router](../Tools/README.md) or [specifications](../Documentation/Tool%20Specifications/README.md).

## Find the right service
| Responsibility | Implementation |
| --- | --- |
| Shared activation | [activation.py](activation.py) |
| Core orchestration | [core.py](core.py) |
| Evidence handling | [evidence.py](evidence.py) |
| Goal hosting | [goal_host.py](goal_host.py) |
| Semantics | [semantic.py](semantic.py) |
| Collaboration | [collaboration.py](collaboration.py) |
| Research discovery | [research_discovery.py](research_discovery.py) |
| Performance | [performance.py](performance.py) |
| Finding review | [finding_review.py](finding_review.py) |
| Strategies | [strategies.py](strategies.py) |

## Editing and verification
Inspect callers in [Tools](../Tools/README.md) before changing a shared interface. Preserve independent tool contracts and provenance; a shared helper change can affect multiple tools. Run affected tests and verify a real consumer. For tool selection, start at [Documentation](../Documentation/README.md), not here.
