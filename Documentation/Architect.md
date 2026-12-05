# Architect

Purpose: evaluate an architecture relative to its governing contract and protected constraints; locate violations, dependencies, interactions and improvement candidates without concealing unresolved conditions.

Entry point: `run_architecture_analysis(architecture, contract, analyze_architecture=..., protected_constraints=...)`. The host supplies the semantic analyzer. The native module also includes deterministic graph diagnostics, including cyclic_components(dependencies), whose output concerns declared graph links rather than proven causal dependencies.

Inputs: architecture representation, governing contract, protected constraints and semantic analysis callback. Output: typed mapping containing architecture class, violations, localization, dependencies, interactions, transformation and successor frontiers, coverage, open/conflict/blocked status and provenance. Native dependencies: Python standard library.

Source: [architecture_analysis.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/architecture_analysis.py), Git blob `b1efe1d729e592f1b97d9b5be13ec558e3e045d1`.

Status: candidate native-core port. Full configured wrapper, semantic analyzer binding and real-task qualification remain pending. Initial test exercises acyclic graph detection; it does not certify the complete tool.
