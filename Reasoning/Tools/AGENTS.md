# Native reasoning tool agent entry

## Scope and authority
This file applies to work under `Reasoning/Tools/` when an agent explicitly reads it or its environment loads it. Do not assume every ChatGPT session automatically loads AGENTS files. The [local README](README.md) routes executables; [specifications](../Documentation/Tool%20Specifications/README.md) govern intended behaviour; [operations](../Documentation/Operations.md) govern execution.

## Tool selection and non-substitution
1. Identify the named native tool and its executable.
2. Inspect its specification, input contract, CLI and relevant tests.
3. Run the actual tool on the requested supported target, preserving its own output and provenance.
4. When the requested input is unsupported, distinguish native tool limitations from missing access or missing dependencies. Investigate documented adapters or permitted workflows before stopping.
5. Never label an independent manual assessment as a result of Architect, Pedagogy, Multi-Object, or another native tool.

## Boundaries and verification
Keep tools independently testable. Changes to shared services belong in [Core](../Core/README.md); specification changes require reconciliation with the owning document. Confirm commands, outputs, failure modes and relevant regression tests before claiming completion. Report separately whether code was edited, tested, merged or published.
