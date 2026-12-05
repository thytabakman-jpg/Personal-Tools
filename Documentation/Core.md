# Core

Version: 2 | Status: greenfield design; existing execution constants are provisional. Shared operations require demonstrated admission.

## Contents

1. [Identity, purpose and scope](#1-identity-purpose-and-scope)
2. [Admission and ownership criteria](#2-admission-and-ownership-criteria)
3. [Shared data contracts](#3-shared-data-contracts)
4. [Shared mathematical foundations](#4-shared-mathematical-foundations)
5. [Shared mathematical model](#5-shared-mathematical-model)
6. [Shared mathematical justification](#6-shared-mathematical-justification)
7. [Shared algorithms and complexity](#7-shared-algorithms-and-complexity)
8. [Shared execution architecture](#8-shared-execution-architecture)
9. [Composition and interoperability](#9-composition-and-interoperability)
10. [Implementation and consumer mapping](#10-implementation-and-consumer-mapping)
11. [Verification and evidence](#11-verification-and-evidence)
12. [Alternatives and open questions](#12-alternatives-and-open-questions)
13. [Sources and provenance](#13-sources-and-provenance)

## 1. Identity, purpose and scope

Own functionality genuinely common to multiple tools. A tool may call another tool directly instead of routing through Core. Do not move tool-specific mathematics into Core or create abstractions for speculative future use.

## 2. Admission and ownership criteria

Own functionality genuinely common to multiple tools. Admit an operation only when at least two actual consumers need the same semantics, the operation has no tool-specific ownership, sharing reduces duplication or inconsistency, and its contract can be verified independently. A tool may call another tool directly instead of routing through Core. Do not move tool-specific mathematics into Core or create abstractions for speculative future use.

## 3. Shared data contracts

No universal data model is adopted yet. Define shared types, names and input/output contracts only after comparing the actual tool specifications. Distinguish identity, scope, evidence and status where their semantics demonstrably agree.

Keep missing evidence, conflicts, invalid input and execution failures distinguishable. Do not assert a shared status vocabulary until the tool-specific semantics have been reconciled. Never substitute a fabricated host witness for an actual execution.

## 4. Shared mathematical foundations

No shared mathematical theorem or operator is admitted solely because it existed in a predecessor. Recover common foundations from independently developed tool contracts; record assumptions, proofs, counterexamples and actual consumers.

## 5. Shared mathematical model

No shared mathematical model has yet met the admission criteria. The current profile identifiers are provisional execution configuration, not a proven common mathematical operator.

## 6. Shared mathematical justification

Shared proofs, counterexamples and validity conditions are OPEN pending admission of a shared mathematical model.

## 7. Shared algorithms and complexity

The existing [core.py](../Core/core.py) contains shared profile constants and recurrence-engine selection. It does not implement recurrence. Additional primitives remain OPEN pending demonstrated demand. Standard-library functionality need not be reimplemented.

No shared algorithmic complexity bound is established.

## 8. Shared execution architecture

Ordinary execution is intended to run in regular ChatGPT Python without GitHub Actions, network access or a local computer for compatible tasks. Define composition interfaces and host semantic responsibilities explicitly. Shared wrapper, coverage and recurrence requirements remain candidates to investigate, not automatically adopted architecture.

## 9. Composition and interoperability

Direct tool-to-tool calls remain permitted. Compare actual semantic contracts before introducing common composition interfaces. Keep declared dependency and actual execution distinct.

## 10. Implementation and consumer mapping

Current implementation: [Core/core.py](../Core/core.py), standard library only. Its source is Take-5 [execution_profile.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/execution_profile.py), blob cefdfd159210bd00d276d26863cc704a99fec18a. Keep dependencies acyclic where possible and document each admitted primitive's consumers, ownership and rationale.

Current source exposes `recurrence_engine_for` and profile constants; the only observed production Core import is GOAL's `FULL_INVOCATION_PROFILE`. Architect/Multi-Object cycle-helper reuse is a candidate for assessment, not an admitted Core operation.

## 11. Verification and evidence

Existing [test_core.py](../Tests/test_core.py) checks recurrence identity selection. It is not evidence that recurrence executes. For every admitted primitive, establish contract tests, consumer integration tests, failure tests and relevant performance bounds. No full qualification is asserted.

## 12. Alternatives and open questions

Determine whether a separate Core module is ultimately necessary, which common contracts are justified, and how full configured capabilities can execute in a bounded ordinary Python session. See the individual specifications and the [Tool Documentation Standard](Tool%20Documentation%20Standard.md).

## 13. Sources and provenance

The predecessor execution-profile source and blob are identified in §10; consult the [Tool Documentation Standard](Tool%20Documentation%20Standard.md) and individual tool specifications. Historical sources are evidence, not governing runtime dependencies.
