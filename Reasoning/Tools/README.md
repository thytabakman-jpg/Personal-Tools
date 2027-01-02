# Native reasoning tools

## Purpose and authority
This folder owns the executable tool implementations, not their normative definitions. Start at the [reasoning documentation router](../Documentation/README.md) to select the intended native tool; use [tool specifications](../Documentation/Tool%20Specifications/README.md) for each tool's contract. [Core](../Core/README.md) owns shared implementation services.

## Find and run the actual tool
| Intent | Executable | Governing specification |
| --- | --- | --- |
| Architecture assessment | [architect.py](architect.py) | [Architect](../Documentation/Tool%20Specifications/Architect%20Specification.md) |
| Pedagogical assessment | [pedagogy.py](pedagogy.py) | [Pedagogy](../Documentation/Tool%20Specifications/Pedagogy%20Specification.md) |
| Multi-object comparison | [multi_object.py](multi_object.py) | [Multi-Object](../Documentation/Tool%20Specifications/Multi-Object%20Specification.md) |
| Goal evaluation | [goal.py](goal.py) | [Goal](../Documentation/Tool%20Specifications/Goal%20Specification.md) |
| Integrity checking | [integrity.py](integrity.py) | [Integrity](../Documentation/Tool%20Specifications/Integrity%20Specification.md) |

Confirm executable filenames and CLI flags against the current tree and source before invocation; this table is a task router, not a substitute for usage output.

## Execution and evidence
Read [AGENTS.md](AGENTS.md) for agent-specific non-substitution rules. Determine supported input types from the real specification and implementation. For artwork, distinguish a file-path analysis from rendered visual inspection and document which occurred. Record the command, inputs, tool version or commit, output and limitations. If the tool cannot process an input, report the actual limitation and seek an authorized native route; never silently replace it with a generic opinion.

## Verification and recovery
Run the tool's documented checks or existing tests relevant to the change. Preserve independent tool identity and do not change the accepted input contract merely to satisfy a single request. The [reasoning index](../README.md) and [operations](../Documentation/Operations.md) provide wider navigation.
