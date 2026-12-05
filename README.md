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

The additional independent candidate families are Raise the Ceiling, Root Cause and Integrity. Consolidate and Repair now expose bounded exact consolidation and predicate-based candidate repair operations. Full semantic synthesis, source recovery and system qualification remain OPEN. PD/PDAudit remains present but is excluded from the recursive-development pass.

## Design standard
The [Tool Documentation Standard](Documentation/Tool%20Documentation%20Standard.md) establishes the aligned thirteen-section tool and Core specification outlines, ten Python responsibilities, information ownership and verification sequence.

## Development and use
1. Develop recursively from the existing architecture: establish a bounded, explicitly specified and tested execution baseline, use it to improve the mathematics and specifications, then extend and reverify. Full recovery is not a prerequisite for a narrower justified implementation; it remains required for full qualification.
2. Rewrite or simplify freely when protected functionality is demonstrably preserved or a change is explicitly authorized.
3. Keep shared behavior in one owner; do not create speculative abstractions. Keep development machinery out of the ordinary execution package.
4. Run focused tests from the repository root with `python -m unittest discover -s Tests -v`. Python 3.10+ is the initial target; the initial native modules use only standard-library imports and each other. Show Me The Math's predecessor reference defaults to Python 3.12+; compatibility with the 3.10+ target remains open.
5. Validate each tool against representative real tasks in ordinary ChatGPT, including missing-input and failure cases. Distinguish core execution from full configured execution; do not fabricate provider evidence or bypass gates.
6. Distribute only verified versions to the ChatGPT Library, with version and provenance. Verify fresh-chat retrieval and execution before claiming portability. Use GitHub for source maintenance, not routine execution.
7. Keep external file access in a separately authorized local service. No automatic workflows are introduced.

## Status
Recursive bootstrap: all nine in-scope tool families have callable bounded operations. On CPython 3.13.5, all 28 in-scope unit and cross-tool tests passed, including the actual declared import graph and a deliberately damaged inventory. PD/PDAudit is deferred; full semantic qualification and fresh-chat retrieval remain OPEN. See [migration status](Documentation/README.md).

## Bounded execution and integration

No installation, external package or central controller is required for the current native functions. Run from the repository/package root. For the current scope (excluding PD/PDAudit), run:

```python
import unittest
suite = unittest.TestSuite()
loader = unittest.TestLoader()
from pathlib import Path
for path in sorted(Path("Tests").glob("test_*.py")):
    if path.name != "test_pd.py":
        suite.addTests(loader.discover("Tests", pattern=path.name))
assert unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
```

The [cross-tool tests](Tests/test_integration.py) demonstrate two real execution paths on the local Python source inventory. Host-supplied semantic evidence, candidates and predicates remain explicit; direct native calls do not establish configured legacy execution. The repository is the authoritative source for specifications and research. A runtime distribution contains the scoped Python modules and tests, with provenance; it is a bounded bootstrap, not a full specification migration or qualified semantic release.
