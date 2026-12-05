# Personal Tools

## Goal
Make personal reasoning and analysis tools genuinely executable in ordinary ChatGPT Python, without requiring GitHub Actions, Codex, Work Mode, network access, or a personal computer for bounded, compatible tasks.

## Structure
- [Core](Documentation/Core.md): shared functionality, initially one Python module.
- [Tools](Tools/): independently callable modules; a tool may import another tool directly when necessary.
- [Documentation](Documentation/): purpose, mathematical and semantic contract, inputs, outputs, dependencies and migration status.
- [Tests](Tests/): executable verification.

## Initial scope
GOAL, Architect, MultiObject, PD/PDAudit and Show Me The Math are initial tool families. Show Me The Math has bounded exact mathematical discovery and a separate provisional structural checker. Their existing native reference candidates derive from public Take-5 code; PD and PDAudit share one module with separate entry points. These candidates are evidence for greenfield design, not a requirement to preserve old code. Full configured execution, semantic adapters and mandatory prerequisites are not yet certified. This is not a replacement authority for Take-5. No existing tool is retired or represented as fully migrated.

The additional independent candidate families are Raise the Ceiling, Root Cause and Integrity. Consolidate and Repair are specification-first tool families; their implementation files define the reserved boundaries, not executable tools. Their bounded mathematical implementations and focused tests are supplied; full source recovery, test execution and qualification remain OPEN.

## Design standard
The [Tool Documentation Standard](Documentation/Tool%20Documentation%20Standard.md) establishes the aligned thirteen-section tool and Core specification outlines, ten Python responsibilities, information ownership and verification sequence.

## Development and use
1. Recover each tool's intended capabilities, mathematics, actual dependencies and success conditions before migration.
2. Rewrite or simplify freely when protected functionality is demonstrably preserved or a change is explicitly authorized.
3. Keep shared behavior in one owner; do not create speculative abstractions. Keep development machinery out of the ordinary execution package.
4. Run focused tests from the repository root with `python -m unittest discover -s Tests -v`. Python 3.10+ is the initial target; the initial native modules use only standard-library imports and each other. Show Me The Math's predecessor reference defaults to Python 3.12+; compatibility with the 3.10+ target remains open.
5. Validate each tool against representative real tasks in ordinary ChatGPT, including missing-input and failure cases. Distinguish core execution from full configured execution; do not fabricate provider evidence or bypass gates.
6. Distribute only verified versions to the ChatGPT Library, with version and provenance. Verify fresh-chat retrieval and execution before claiming portability. Use GitHub for source maintenance, not routine execution.
7. Keep external file access in a separately authorized local service. No automatic workflows are introduced.

## Status
Initial candidate structure. Tests are supplied but not yet executed or certified for this repository. See [migration status](Documentation/README.md).
