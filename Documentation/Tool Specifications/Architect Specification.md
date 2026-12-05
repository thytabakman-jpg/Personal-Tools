# Architect Specification

Version: 2 | Status: greenfield design specification; implementation qualification OPEN. Existing native code is a reference candidate, not a prescribed solution.

## Contents

1. [Identity, purpose and scope](#1-identity-purpose-and-scope)
2. [Success conditions and invariants](#2-success-conditions-and-invariants)
3. [Inputs, outputs and state](#3-inputs-outputs-and-state)
4. [Mathematical foundations](#4-mathematical-foundations)
5. [Mathematical model](#5-mathematical-model)
6. [Mathematical justification](#6-mathematical-justification)
7. [Algorithms and complexity](#7-algorithms-and-complexity)
8. [Execution architecture](#8-execution-architecture)
9. [Composition and dependencies](#9-composition-and-dependencies)
10. [Implementation correspondence](#10-implementation-correspondence)
11. [Verification and evidence](#11-verification-and-evidence)
12. [Alternatives and open questions](#12-alternatives-and-open-questions)
13. [Sources and provenance](#13-sources-and-provenance)

## 1. Identity, purpose and scope

Evaluate and improve the organization of an object or system relative to its actual governing job and protected requirements. Recover the purpose, boundaries, responsibilities and relationships of its components; identify structural defects and their smallest evidenced supports; discover and compare admissible alternative architectures that preserve the same job while improving its performance or organization. Architecture Improvement is the strict-successor projection of Architect.

Architect is neither generic criticism nor a graph inventory nor a mandate to make changes. It does not define the governing goal, assume every link is causal, invent scalar scores, or authorize mutation without an explicit downstream authority boundary. Its registered Take-5 identity is Architecture; the Reaserch mathematical identity is ARCHITECTURE-ANALYSIS / Architect.

## 2. Success conditions and invariants

### Success and completion

Each material recommendation identifies its defect, affected scope, evidence, proposed structural change, preservation test and expected gain. Return open discriminators/resume conditions for unobserved effects and unresolved alternatives. Relative closure requires typed inputs, scoped coverage, preservation and evidence, applicable closure/reentry, and an execution claim no stronger than the witness. Empty frontiers under limited observation do not establish absence of improvements.

### Protected requirements

- All architecture judgments are contract-relative.
- Representation changes do not alone establish substantive gain.
- Localization is not proof of root cause; links are not proof of causal dependency.
- Local/component gain does not establish system gain under unresolved interactions.
- Separate candidate generation, admissibility, preservation, strict gain and goal drift.
- Retain nondominance when aggregation is unlicensed; preserve continuation-sensitive differences.
- Preserve OPEN/BLOCKED/CONFLICT, SEARCH_OPEN, evidence and authority.
- No silent replacement of a frozen goal or configured execution by an independent approximation.

## 3. Inputs, outputs and state

### Inputs and admission

Supply the represented architecture, governing goal/contract, actual evidence, protected requirements, scope, authority and admissible comparison basis. When applicable, bind the same-level frozen Goal result. Read actual contents/functions, rather than infer responsibility from filenames, location or declarations alone.

The current Personal-Tools core accepts an architecture representation, contract, semantic analysis callback and optional protected constraints. Static graph inputs alone do not establish the richer mathematical carrier.

### Outputs

Native required output fields:

```text
ArchClass, Violations, LocalizationFamilies, DependencyState,
InteractionState, TransformationFrontier, SuccessorFrontier,
Coverage, OpenConflictBlocked, Provenance
```

## 4. Mathematical foundations

Formal carrier and contract (Reaserch):

```text
A = <N,P,L,owner,type,Sigma,U,T,O>
K = <J,P_K,Q_K,Ctx_K,Cont_K,Adm_K,Beta_K,Auth_K,Cov_K>
```

A includes components, ports, typed links/hyperedges, ownership, types, state, inputs/actions, transitions and observations. K identifies job, protected observations, obligations, contexts, continuations, admissibility, comparison basis, authority and coverage. Incomplete representations are admitted only with explicit limits on the claims they license.

## 5. Mathematical model

```text
Beh_K(A,c) = Proj_(P_K)(Traces(A,c))
A ~=_K A' iff admitted protected observations/continuations
               do not distinguish them.
Violation_K(A,q) iff obligation q fails under its scoped evidence semantics.
MinSupp_K(A,q) = inclusion-minimal admitted support sets changing q's verdict
                 with declared outside coordinates held fixed.
Dep_K(x,y;r) iff an admitted intervention at x can alter
                protected behaviour of y or protected result r.
Interaction_K(S) iff joint outcome cannot be reconstructed from
                     admitted proper-subpackage outcomes under the declared algebra.
```

For candidate transformations mu of A, generate and evaluate separately:

```text
A' succ_K A iff an admissible mu maps A to A'
  and Preserve_K(A,A')
  and Gain_K(A,A')
  and not GoalDrift_K(A,A').
Succ_K(A) = nondominated admissible strict successors.
```

## 6. Mathematical justification

Preservation and gain are separate obligations. Mere restructuring, relabeling or file-count reduction does not establish gain. Without a licensed total comparison, retain nondominated/incomparable alternatives.

Proof of strict-successor adequacy for unrestricted architectures remains OPEN; graph adjacency alone is not a causal witness.

## 7. Algorithms and complexity

1. Recover and freeze goal, success conditions, protected constraints, authority and comparison basis.
2. Represent actual architecture and component jobs, ownership, interfaces and boundaries. Examine system, subsystem, component, interface, boundary decomposition and cross-layer responsibilities.
3. Evaluate obligations; localize defects, duplicated ownership, misplaced information, missing links, overlapping responsibilities and unjustified complexity.
4. Distinguish declared references and adjacency from result-sensitive dependencies; evaluate joint interactions rather than assuming component-wise improvements compose.
5. Generate preserving alternatives (consolidate, separate, move, reassign, remove or change structure) and distinguish transformation generation from admissibility.
6. Compare alternatives against the same job and protected observations, including downstream continuations; retain OPEN and conflict where evidence is incomplete.
7. Return the supported frontier, minimal actionable changes, dependencies, tradeoffs, coverage and provenance. Actual mutation is separately authorized.

Complexity bounds for graph and semantic analysis, and for exploring the transformation frontier, remain to be established.

## 8. Execution architecture

8. Reassess when a material change or newly discovered edge invalidates the previous result.

Take-5 configured D36_C (six scopes × six mode faces) and Reaserch directed source-to-target scope coverage are distinct. The latter is not established by a 36-cell checklist or static graph alone. The Reaserch CURRENT_FULL hierarchy contract pairs same-level GOAL and Architect and ascends to a governing anchor. The controller owns ascent/reentry; configured same-capability HF002 recurrence is a distinct obligation.

## 9. Composition and dependencies

The same-level frozen Goal contract supplies the comparison basis when applicable. The host supplies a semantic analyzer; Multi-Object conditionally reuses the cycle helper. No direct GOAL runtime import or qualified hierarchical controller is established.

## 10. Implementation correspondence

Local implementation: [Tools/architect.py](../../Tools/architect.py); local tests: [Tests/test_architect.py](../../Tests/test_architect.py). Entry point: `run_architecture_analysis(architecture, contract, analyze_architecture=..., protected_constraints=...)`. Semantic analyzer required. Native core uses the Python standard library. Deterministic declared graph paths, strongly connected components and bounded static source relationship extraction identify possible channels, not proven causal dependencies.

Original Take-5 blob: `b1efe1d729e592f1b97d9b5be13ec558e3e045d1`. The port is a candidate. Initial acyclic-graph smoke check does not certify the full tool. The distinct Take-5 finite evaluator supports bounded intervention evidence and preserving-gain comparisons; its presence upstream does not make those functions available locally.

`declared_dependency_paths`, `cyclic_components` and `static_source_relationships` realize bounded graph diagnostics; `run_architecture_analysis` orchestrates declared contract-relative analysis. Richer intervention and causal claims require separate evidence.

## 11. Verification and evidence

Qualification remains OPEN for semantic analyzer binding, typed state/transition evaluation, dependency intervention witnesses, nonseparable interactions, candidate generation, preservation, nondominated successors, configured coverage, cross-level integration and real-task verification. Code and tests are unchanged.

## 12. Alternatives and open questions

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

## 13. Sources and provenance

- [Take-5 architecture native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/architecture_analysis.py), [finite evaluator](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/architecture_finite.py), [tool mathematics crosswalk](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/architecture/MATHEMATICS.md)
- [Reaserch full mathematical definition 002](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md)
- [GOAL–Architect orchestration contract](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml)
- [Take-5 Architect invocation prompt](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/Architect%20Prompt.md)

This specification describes the intended Personal-Tools design without certifying equivalence between the Reaserch formal tool, Take-5 configured runtime and local native carrier. Historical research, proofs and run receipts retain their separate authority.
