# Core

## Job-relative collaboration guidance

[Tool Collaboration Strategies v1](Tool%20Collaboration%20Strategies%20v1.md) provides a reusable result-sensitive selection adapter and 177 individualized opportunities. It filters against the existing session, not a parallel capability registry. Host-owned need identification, admitted bindings and substantive review remain essential. Native tool-specific semantics are unchanged.


## Current full specialist collaboration

[Version 2](Tool%20Collaboration%20and%20Optimization%20v2.md) generalizes the four-other-family full-analysis gate to every registered specialist. `collaborative_application` supplies result-sensitive assistance selection and integration; the trusted host owns semantic choice and review. `invoke_full` retains partial outcomes and admitted support IDs; `invoke` is the scoped, finite operation. The session owns the shared 100-call default. Prior optional 4/4 profiles are historical.


Version: 2.2 | Status: greenfield design; existing execution constants are provisional. Shared operations require demonstrated admission.

## Contents

1. [Identity and intentional architecture](#1-identity-and-intentional-architecture)
2. [Success, admission and governing conditions](#2-success-admission-and-governing-conditions)
3. [Shared data contracts](#3-shared-data-contracts)
4. [Shared mathematical foundations](#4-shared-mathematical-foundations)
5. [Shared mathematical model](#5-shared-mathematical-model)
6. [Shared mathematical justification](#6-shared-mathematical-justification)
7. [Shared algorithms and complexity](#7-shared-algorithms-and-complexity)
8. [Shared execution architecture](#8-shared-execution-architecture)
9. [Composition and interoperability](#9-composition-and-interoperability)
10. [Implementation and consumer mapping](#10-implementation-and-consumer-mapping)
11. [Verification and evidence](#11-verification-and-evidence)
12. [Limitations, alternatives and open questions](#12-limitations-alternatives-and-open-questions)
13. [Sources and provenance](#13-sources-and-provenance)

## 1. Identity and intentional architecture
<a id="1-identity-purpose-and-scope"></a>

### 1.1 Identity and definition

Core, the shared-contract and reusable-operation authority.

### 1.2 Purpose and problem

Reduce actual duplication or inconsistency without centralizing tool-specific semantics or speculative abstractions.

### 1.3 Governing goal and goal type

The set of genuinely shared obligations; admit and realize independently verifiable common contracts for actual consumers, with demonstrable benefit and protected consumer semantics. Standing mandate; bounded admission/realization targets are capability targets.

### 1.4 User and task goal alignment

The repository’s ordinary-runtime goal constrains implementation; consumer-specific goals remain owned by their tools.

### 1.5 Roles and responsibilities

Own admitted common contracts only; tools retain local semantics and may call each other directly; host obligations remain separately declared.

### 1.6 Scope and applicability

Actual equivalent semantics across at least two consumers under the existing admission rule; provisional candidates are not admitted operations.

### 1.7 Non-goals and ownership boundaries

Not a mandatory router, speculative abstraction layer, or substitute for independent tools.

### Contract detail and recovered foundations

Own functionality genuinely common to multiple tools. A tool may call another tool directly instead of routing through Core. Do not move tool-specific mathematics into Core or create abstractions for speculative future use.

## 2. Success, admission and governing conditions
<a id="2-admission-and-ownership-criteria"></a>

### 2.1 Success criteria

Each admitted shared operation has justified consumer equivalence, benefit and independent verification; no fabricated common contract.

### 2.2 Completion and reopening criteria

Reopen admission if consumers diverge, benefit disappears or evidence changes; implementation and integration verification remain separate.

### 2.3 Constraints

At least two actual consumers, equivalent semantics, independent ownership, verifiable contract and demonstrated benefit.

### 2.4 Invariants

Preserve independent usability, consumer-specific semantics, ownership and direct-call permission.

### 2.5 Optimization objectives

Reduce demonstrated duplication/inconsistency and resource cost where compatible; avoid unnecessary abstraction.

### 2.6 Authority and gates

Admission is a gate, not an achievement claim; provisional candidates remain distinct and shared authority is not inferred from imports.

### Contract detail and recovered requirements

Own functionality genuinely common to multiple tools. Admit an operation only when at least two actual consumers need the same semantics, the operation has no tool-specific ownership, sharing reduces duplication or inconsistency, and its contract can be verified independently. A tool may call another tool directly instead of routing through Core. Do not move tool-specific mathematics into Core or create abstractions for speculative future use.

### Recovered shared-contract candidate: 8 Recovery criterion

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “8 Recovery criterion”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

Recovered_(J,K)(T)

requires N_T, W_T, G_T, P_T, L_T and all claim-relevant RunSpec coordinates to be
reconstructible, with unresolved coordinates explicitly typed OPEN/BLOCKED.

This is semantic/configured recovery. It is not yet the stronger portability claim.

### Recovered shared-contract candidate: 10 Hidden-dependency rule

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “10 Hidden-dependency rule”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

For the portability job, a load-bearing symbol is RED/OPEN whenever:
- its definition is absent;
- its dependencies are absent;
- it is only named;
- its meaning depends on conversation memory;
- its meaning depends on an unbundled repository artifact;
- an external primitive lacks a typed contract or availability assumption;
- initialization/runtime/persistence needed for protected behavior is missing.

## 3. Shared data contracts

No universal data model is adopted yet. Define shared types, names and input/output contracts only after comparing the actual tool specifications. Distinguish identity, scope, evidence and status where their semantics demonstrably agree.

Keep missing evidence, conflicts, invalid input and execution failures distinguishable. Do not assert a shared status vocabulary until the tool-specific semantics have been reconciled. Never substitute a fabricated host witness for an actual execution.

### Recovered shared-contract candidate: 2 Native semantics

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “2 Native semantics”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

N_T
=
<Type_T,Dom_T,Cod_T,State_T,Graph_T,Adm_T,Obs_T>.

### Recovered shared-contract candidate: 6 Lineage/currentness/reality identity

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “6 Lineage/currentness/reality identity”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

L_T
=
<Identity_T,Version_T,Lineage_T,Authority_T,Currentness_T,Runtime_T,
ExecutionTruth_T,Persistence_T,CanonicalRefs_T,Open_T>.

Recency is not authority.
Repository storage is not runtime execution evidence.
Persistence is a mathematical coordinate when it changes protected behavior.

## 4. Shared mathematical foundations

No shared mathematical theorem or operator is admitted solely because it existed in a predecessor. Recover common foundations from independently developed tool contracts; record assumptions, proofs, counterexamples and actual consumers.

### Recovered shared-contract candidate: 1 Governing identity

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “1 Governing identity”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

For protected job J and basis K:

FullMath_(J,K)(T)
=
<N_T,W_T,G_T,P_T,L_T>.

A named tool is not mathematically recovered merely because one equation, one role,
or one runtime file is known.

### Recovered shared-contract candidate: 4 Geometry identity

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “4 Geometry identity”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

G_T
=
<Scope_T,Mode_T,Order_T,Arity_T,Representation_T,Scale_T,Coverage_T>.

Geometry is load-bearing whenever changing it changes protected discovery, routing,
evidence, reachable continuations, or output.

## 5. Shared mathematical model

No shared mathematical model has yet met the admission criteria. The current profile identifiers are provisional execution configuration, not a proven common mathematical operator.

### Recovered shared-contract candidate: 5 Protected behavior identity

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “5 Protected behavior identity”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

P_T
=
<Protected_T,Witness_T,Regression_T,Closure_T,Counterexample_T>.

For every protected p:

Recover(CanonicalToolIdentity(T),p)=PASS

is required for full recovery relative to the declared job.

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

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Core/S01 | [§2](#2-success-admission-and-governing-conditions) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Profile-based recurrence selection has a bounded witness; equivalent semantics for two actual consumers and admission benefit remain to be established. |
| Core/S02 | [§10](#10-implementation-and-consumer-mapping) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Selector identity is checked; record actual named consumers and confirm compatibility before treating this provisional operation as shared. |
| Core/S03 | [§9](#9-composition-and-interoperability) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Versioned profile identities are represented; actual consumer migration, divergence and compatibility witnesses remain open. |
| Core/S04 | [§11](#11-verification-and-evidence) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Independent focused selector test passed; operation execution and reuse across admitted consumers remain open. |
| Core/F01 | [§4](#4-shared-mathematical-foundations) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Profile identifiers and selector form the current bounded domain; shared mathematical assumptions and admission remain provisional. |
| Core/F02 | [§5](#5-shared-mathematical-model) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Selection of recurrence-engine identity is witnessed; actual recurrence semantics are not realized by this selector. |
| Core/F03 | [§6](#6-shared-mathematical-justification) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Finite selector assertion is not a recurrence proof; shared derivations and counterexamples remain open. |
| Core/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Core/core.py`: `recurrence_engine_for` | `Tests/test_core.py`: `test_recurrence_identity` | OPEN — Selector is a narrow provisional implementation; generalized shared data and mathematical contracts remain open. |

## 11. Verification and evidence

The existing Core recurrence-identity selection test passed on CPython 3.13.5; Goal's import and execution of the shared profile constant also passed in the scoped test run. No recurrence engine execution or additional Core operation is admitted. See [integrated bounded execution receipt](README.md#integrated-bounded-execution-receipt).

Existing [test_core.py](../Tests/test_core.py) checks recurrence identity selection. It is not evidence that recurrence executes. For every admitted primitive, establish contract tests, consumer integration tests, failure tests and relevant performance bounds. No full qualification is asserted.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

No shared mathematical model is yet admitted; current profile constants are provisional and actual recurrence is not implemented.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Determine whether a separate Core module is ultimately necessary, which common contracts are justified, and how full configured capabilities can execute in a bounded ordinary Python session. See the individual specifications and the [Tool Documentation Standard](Tool%20Documentation%20Standard.md).

### Recovered shared-contract candidate: 14 Nonclaims

*Source: [Take-5 Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md), section “14 Nonclaims”. Candidate for comparison only. The old configured-system contract is not imported, and no shared primitive is admitted by recovery alone.*

This contract does not claim:
- literal LaTeX is directly executable;
- every external primitive can be eliminated;
- universal host interception;
- universal termination;
- every current Take-5 tool already passes ShowMathComplete.

It defines the target and fail-closed test.

## 13. Sources and provenance

The predecessor execution-profile source and blob are identified in §10; consult the [Tool Documentation Standard](Tool%20Documentation%20Standard.md) and individual tool specifications. Historical sources are evidence, not governing runtime dependencies.


## Admitted shared operations and invocation transport

The bounded [collaboration and optimization refinement](Tool%20Collaboration%20and%20Optimization%20v1.md) realizes shared iterative SCC used by Architect, Goal and Plan; optional application-aware nested invocation transport and optional content-addressed JSON evidence. Core owns transport and common primitives, not semantic selection or completion. The earlier design descriptions remain historical where superseded by these admitted native functions.
