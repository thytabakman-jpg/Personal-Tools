# Core

Version: 1 | Status: greenfield design; existing execution constants are provisional. Shared operations require demonstrated admission.

## Contents
1. [Purpose, boundaries and admission rules](#1-purpose-boundaries-and-admission-rules)
2. [Shared definitions and data contracts](#2-shared-definitions-and-data-contracts)
3. [Shared mathematical foundations](#3-shared-mathematical-foundations)
4. [Shared computational primitives](#4-shared-computational-primitives)
5. [Shared execution and composition contracts](#5-shared-execution-and-composition-contracts)
6. [Shared validation and failure semantics](#6-shared-validation-and-failure-semantics)
7. [Implementation and dependency ownership](#7-implementation-and-dependency-ownership)
8. [Verification and performance](#8-verification-and-performance)
9. [Open design questions and references](#9-open-design-questions-and-references)

## 1. Purpose, boundaries and admission rules

Own functionality genuinely common to multiple tools. Admit an operation only when at least two actual consumers need the same semantics, the operation has no tool-specific ownership, sharing reduces duplication or inconsistency, and its contract can be verified independently. A tool may call another tool directly instead of routing through Core. Do not move tool-specific mathematics into Core or create abstractions for speculative future use.

## 2. Shared definitions and data contracts

No universal data model is adopted yet. Define shared types, names and input/output contracts only after comparing the actual tool specifications. Distinguish identity, scope, evidence and status where their semantics demonstrably agree.

## 3. Shared mathematical foundations

No shared mathematical theorem or operator is admitted solely because it existed in a predecessor. Recover common foundations from independently developed tool contracts; record assumptions, proofs, counterexamples and actual consumers.

## 4. Shared computational primitives

The existing [core.py](../Core/core.py) contains shared profile constants and recurrence-engine selection. It does not implement recurrence. Additional primitives remain OPEN pending demonstrated demand. Standard-library functionality need not be reimplemented.

## 5. Shared execution and composition contracts

Ordinary execution is intended to run in regular ChatGPT Python without GitHub Actions, network access or a local computer for compatible tasks. Define composition interfaces and host semantic responsibilities explicitly. Shared wrapper, coverage and recurrence requirements remain candidates to investigate, not automatically adopted architecture.

## 6. Shared validation and failure semantics

Keep missing evidence, conflicts, invalid input and execution failures distinguishable. Do not assert a shared status vocabulary until the tool-specific semantics have been reconciled. Never substitute a fabricated host witness for an actual execution.

## 7. Implementation and dependency ownership

Current implementation: [Core/core.py](../Core/core.py), standard library only. Its source is Take-5 [execution_profile.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/execution_profile.py), blob cefdfd159210bd00d276d26863cc704a99fec18a. Keep dependencies acyclic where possible and document each admitted primitive's consumers, ownership and rationale.

## 8. Verification and performance

Existing [test_core.py](../Tests/test_core.py) checks recurrence identity selection. It is not evidence that recurrence executes. For every admitted primitive, establish contract tests, consumer integration tests, failure tests and relevant performance bounds. No full qualification is asserted.

## 9. Open design questions and references

Determine whether a separate Core module is ultimately necessary, which common contracts are justified, and how full configured capabilities can execute in a bounded ordinary Python session. See the individual specifications and the [Tool Documentation Standard](Tool%20Documentation%20Standard.md).
