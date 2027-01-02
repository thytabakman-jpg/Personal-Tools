# Architect Specification

## Practical orientation

**Bounded object and file reviews.** For a bounded object review, analyze the target in its evidenced parent-purpose and consumer context, not as an isolated object to maximize. A test exists to detect consequential failures in the feature it protects; a gate exists only for an evidenced protection or operational need. Review whether the target is necessary, proportionate, correctly placed and useful to its governing outcome before strengthening it. Compare keeping, simplifying, replacing or removing it where appropriate. Distinguish necessary protections, optional diagnostic evidence and ordinary-use/release prerequisites. Do not convert local test improvements, unverified risks or open research into mandatory runtime or publication gates without evidence of necessity and authority. Use existing direct routes, account for compatibility, burden and downstream effects, and recommend no change when justified. Context informs the bounded review; it does not expand mutation authority or require a whole-system audit. Supply the evidenced context in the existing architecture contract (`FileReviewContext` when a mapping is used); the native analyzer receives the purpose-relative review guidance. It remains advisory rather than a prerequisite or separate tool.

**Question:** How do responsibilities and dependencies fit together?

**Example:** Two modules may inspect a result without both owning publication. Draw ownership separately from dependency and evidence-provider edges.

**Native starting points:** `Tools.architect.audit_declared_ownership`, `Tools.architect.declared_dependency_paths`, `Tools.architect.audit_handoffs`.

**Inputs:** A frozen basis, declared roles, graph edges and scope evidence.

**Interpretation boundary:** RESOLVED_IN_DECLARATIONS does not establish actual authority or completeness. A path is not causal execution evidence.

**Transfer exercise:** If A consumes B and B reviews C, does A own C?

**Related tools:** Integrity examines directional support; Plan constructs a proposed work order. These are optional routes, not required invocations.


## Full collaboration policy v2

Architect uses the same `invoke_full` gate as every registered specialist: at least four distinct other admitted assisting families, not at most four. Scoped structural operations remain independently callable. [Current policy](../Tool%20Collaboration%20and%20Optimization%20v2.md).


Version: 2.17 | Status: first standalone synthesis candidate; recovery, mathematical qualification and implementation remain OPEN. Existing native code is a reference candidate, not a prescribed solution.

## Contents

1. [Identity and intentional architecture](#1-identity-and-intentional-architecture)
2. [Success and governing conditions](#2-success-and-governing-conditions)
3. [Inputs, outputs and state](#3-inputs-outputs-and-state)
4. [Mathematical foundations](#4-mathematical-foundations)
5. [Mathematical model](#5-mathematical-model)
6. [Mathematical justification](#6-mathematical-justification)
7. [Algorithms and complexity](#7-algorithms-and-complexity)
8. [Execution architecture](#8-execution-architecture)
9. [Composition, dependencies and responsibility boundaries](#9-composition-dependencies-and-responsibility-boundaries)
10. [Implementation correspondence](#10-implementation-correspondence)
11. [Verification and evidence](#11-verification-and-evidence)
12. [Limitations, alternatives and open questions](#12-limitations-alternatives-and-open-questions)
13. [Sources and provenance](#13-sources-and-provenance)

## 1. Identity and intentional architecture
<a id="1-identity-purpose-and-scope"></a>

### 1.1 Identity and definition

Architect (Architecture Analysis; improvement is a strict-successor projection).

### 1.2 Purpose and problem

Identify organizational defects and preserving improvements relative to a frozen job.

### 1.3 Governing goal and goal type

The target architecture; establish supported structural judgments and compare admissible successors for the declared contract and observations; success is evidence-qualified diagnosis and a justified candidate frontier or faithful unresolved disposition. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

The user's requested analysis is distinct from the target object's governing job. Freeze both where material; an authorized redesign is not same-job improvement.

### 1.5 Roles and responsibilities

Own architecture representation and judgment semantics, preservation and comparison; providers may supply observations and candidate transformations; mutation authority stays external (§9).

### 1.6 Scope and applicability

Applicable to documents and systems under an adequate representation, scope and comparison basis; static and dynamic claims require different witnesses.

### 1.7 Non-goals and ownership boundaries

Does not set the governing goal, replace causal Root Cause analysis or authorize changes.

### Contract detail and recovered foundations

Evaluate and improve the organization of an object or system relative to its actual governing job and protected requirements. Recover the purpose, boundaries, responsibilities and relationships of its components; identify structural defects and their smallest evidenced supports; discover and compare admissible alternative architectures that preserve the same job while improving its performance or organization. Architecture Improvement is the strict-successor projection of Architect.

Architect is neither generic criticism nor a graph inventory nor a mandate to make changes. It does not define the governing goal, assume every link is causal, invent scalar scores, or authorize mutation without an explicit downstream authority boundary. Its registered Take-5 identity is Architecture; the Reaserch mathematical identity is ARCHITECTURE-ANALYSIS / Architect.

### Standalone synthesis candidate

Architect has one semantic job across scopes: evaluate and improve how the parts of an object realize its governing purpose while preserving protected behaviour. Separate the architecture representation, defect analysis, transformation generation, admissibility/preservation, comparison, and evidence-qualified recommendation. These responsibilities may be independently callable without claiming that they are independent mathematical primitives. A supplied frozen job suffices for independent analysis; Goal can recover the job when it is not supplied. The old wrapper, geometry, recursion and lineage coordinates describe historical configured identities, not mandatory runtime dependencies. Do not discard their protected behaviours merely because their old orchestration is not adopted.

### Recovered source passage: 1. Frozen job

*Source: [ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md), original section “1. Frozen job”. Historical model; not reconciled or adopted by this recovery pass.*

Given a represented system architecture A and explicit protected contract K, recover the
result-relevant architecture state, identify contract-relative architecture violations and their
structural support/dependency/interaction state, and characterize the admissible same-job preserving
successor frontier without collapsing architecture into generic diagnosis, graph inspection,
component scoring, or scalar optimization.

Architecture Improvement is the strict-successor projection of this same configured tool. The native mathematical object in §3 owns evaluation and comparison. The wrapper (§4), search geometry (§5), preservation and closure tests (§6), and lineage (§7–8) govern the scope and strength of that evaluation. Section 9 owns only Architect's level-bound contribution to the separately governed GOAL–Architect composition.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

Supported defect/localization judgments and recommendations with preservation and gain evidence on the declared basis.

### 2.2 Completion and reopening criteria

Reassess material contract changes or new dependencies; finite search does not establish unrestricted closure (§8, §11).

### 2.3 Constraints

Admitted transformations, evidence scope and authority; avoid goal drift and unlicensed scalar comparisons.

### 2.4 Invariants

Frozen job, protected behaviour, continuation-sensitive distinctions, and OPEN/conflict evidence.

### 2.5 Optimization objectives

Strict evidenced gain within the preserving admissible set; retain incomparable successors.

### 2.6 Authority and gates

Recommendations are not mutation approval; no claim beyond the available analyzer and witnesses.

### Contract detail and recovered requirements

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

### Typed terminal state

*Recovery provenance: [transfer-016-c](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-016-c). Source qualifications retained; no implementation certification follows.*

For a controlled transition architecture, terminal record d = (kind, stage, owner, resume_condition, evidence). A single undifferentiated terminal set D can conflate OPEN at selection with OPEN after execution; retain stage and ownership where material.

### Bounded declared hierarchy review

For a selected rooted hierarchy, provide a nonempty basis identity, a mapping from each unit ID to its immediate parent (None for the single root), and a mapping from unit IDs to evidence-bearing HierarchyReview records. A review contains the same basis, one nonblank declared job identity, a disposition (RETAIN, IMPROVE, MOVE, MERGE, SPLIT, REMOVE, INVESTIGATE), evidence reference, and a tri-state parent-alignment judgment (True, False or None; the root requires None). The inventory-complete flag is a host declaration, default False. Unit identities are supplied rather than inferred from filenames. New-unit creation remains a separate proposed transformation, not the disposition of an existing unit.

The bounded output includes the root, each unit's review, parent, local and subtree review coverage, local residuals and findings, aggregate expected and reviewed counts, open units and finding units. Missing review, basis drift, INVESTIGATE or unknown nonroot alignment makes local review OPEN. Declared misalignment and proposed structural changes are findings rather than completed repairs. Report OPEN unless every declared unit has a completed review and inventory completeness is declared. Otherwise report REVIEWED_WITH_FINDINGS or REVIEWED_IN_DECLARATIONS; neither establishes semantic closure. Semantic adequacy stays OPEN. The supplied evidence is not authenticated and the host owns actual inventory discovery and semantic review.

## 4. Mathematical foundations

Formal carrier and contract (Reaserch):

```text
A = <N,P,L,owner,type,Sigma,U,T,O>
K = <J,P_K,Q_K,Ctx_K,Cont_K,Adm_K,Beta_K,Auth_K,Cov_K>
```

A includes components, ports, typed links/hyperedges, ownership, types, state, inputs/actions, transitions and observations. K identifies job, protected observations, obligations, contexts, continuations, admissibility, comparison basis, authority and coverage. Incomplete representations are admitted only with explicit limits on the claims they license.

The carrier need not have a populated transition model for every static target. A static document, file hierarchy or schema may have a typed non-applicability witness for dynamic obligations; a changing system requires enough state/transition/observation semantics to license its claims. Do not confuse an omitted coordinate with a proven non-applicable one. The [bounded implementation crosswalk](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/projects/tool-system/current-tools/architecture/MATHEMATICS.md) confirms declared graph diagnostics and finite intervention evidence are distinct coverage levels, not substitutes for the full carrier.

### Recovered source passage: 2. FullMath identity

*Source: [ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md), original section “2. FullMath identity”. Historical model; not reconciled or adopted by this recovery pass.*

```text
FullMath(Architect)
=
<N_AA,W_AA,G_AA,P_AA,L_AA>.
```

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

### Candidate reconciliation of successor mathematics

Let M_K(A) be the generated and evaluated transformations, and define the strict-successor candidate set C_K(A) by the four separately witnessed conditions in the preceding equation. Nondominance is evaluated **within C_K(A)** on a licensed candidate-to-candidate comparison basis. If D_K(b,c) denotes established strict dominance of b over c, the observed nondominated set is {c in C_K(A) : no b in C_K(A) has established D_K(b,c)}. An unresolved comparison remains OPEN, so this set is not a certified global Pareto frontier. A proof of a true maximal frontier requires suitable comparison semantics and coverage; e.g., a finite strict partial order on a complete candidate set guarantees a maximal element when nonempty. A cyclic or unsupported comparison cannot be silently used as a ranking. The historical System Center display below lists admitted preserving candidates without explicit gain/exclusion-of-drift in its displayed comprehension; interpret it as a candidate pool unless the comparison and filter explicitly recover those missing conditions. Preserve the historical display as evidence, not as a competing governing rule.

### Recovered conditional unit-job obligation

The general architecture portion of the [historical unit-job mathematics](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/PROSE_ARCHITECTURE_READER_LOAD_MATHEMATICS_004_2026-09-30.md) defines a document-unit constraint, distinct from prose realization. Let U be the units in the declared scope, Jobs(u) the evidenced set of primary jobs for unit u, and X the explicitly licensed exception set. When unit-job purity is a protected contractual requirement, require |Jobs(u)| <= 1 for every u in U outside X. A missing or inadequately evidenced job assignment is OPEN, not a successful empty set. Even a single-job unit can be unnecessary or fail its assigned job; purity alone establishes neither contribution nor coverage. Multiple jobs are not intrinsically defects when the governing contract permits their combination. The original combined-tool application, examples and unrelated prose semantics remain with their source.

### Recovered source passage: 3. Native semantics N_AA

*Source: [ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md), original section “3. Native semantics N_AA”. Historical model; not reconciled or adopted by this recovery pass.*

#### Architecture and contract

Type:
configured set-valued architecture-analysis relation.

Admitted architecture carrier:

```text
A =
<N,P,L,owner,type,Sigma,U,T,O>
```

where N are components, P ports, L typed links/hyperedges, owner assigns ports to components,
type carries declared types, Sigma is architecture state, U admissible exogenous inputs/actions,
T the transition relation, and O the observation family.

Contract:

```text
K =
<J,P_K,Q_K,Ctx_K,Cont_K,Adm_K,Beta_K,Auth_K,Cov_K>.
```

J is the frozen job; P_K the protected observations; Q_K the obligations; Ctx_K the admitted contexts; Cont_K the admitted continuations; Adm_K the transformation-admission predicate; Beta_K the comparison basis; Auth_K the authority boundary; Cov_K the declared coverage basis. A context or continuation must carry sufficient evidence for the particular comparison. A declared observation family is not proof that all result-sensitive observations are represented.

#### Protected behavior and equivalence

Protected behavior:

Beh_K(A,c)
=
Proj_(P_K)(Traces(A,c)).

Continuation-sensitive equivalence:

A ~=_K A'
iff admitted protected observations/continuations do not distinguish A and A'.

Here c ranges over Ctx_K; Traces(A,c) denotes the admitted behavior generated by A in that context, and Proj_(P_K) retains the contract-protected coordinates. Comparisons include the applicable Cont_K continuations. The equivalence claim is relative to the admitted observations and comparison semantics, not necessarily identity of internal structure. An unobserved or incomparable protected coordinate remains OPEN rather than being counted as equal.

#### Violations, localization, dependencies and interactions

For q in Q_K:

Violation_K(A,q)
iff failure of q is established for A under its declared scope/evidence semantics.

Distinguish SATISFIED, VIOLATED and OPEN verdicts (and BLOCKED or CONFLICT where applicable). Lack of a satisfaction witness alone is not a violation witness. A genuinely required but missing evidence artifact can itself be a violated obligation if the contract explicitly requires its presence.

Localization support:

Support_K(A,q,S)

when admitted variation of represented substructure S can change the q-verdict while declared
outside coordinates remain fixed.

Candidate minimal support family:

MinSupp_K(A,q)
=
Min_subseteq {S : Support_K(A,q,S)}.

Minimal means inclusion-minimal among admitted witnessed supports, not necessarily smallest cardinality or a unique causal explanation. A bounded search can establish observed minimal supports without establishing that all supports have been found.

Result-sensitive dependency:

Dep_K(x,y;r)

when an admitted variation/intervention at x can alter protected behavior of y or protected result r.

Interaction remains relational unless the outcome algebra licenses decomposition:

Interaction_K(S)
iff JointOutcome_K(S) is not reconstructible from admitted proper-subpackage outcomes under the
declared composition semantics.

#### Admissible transformations and strict successors

Let M_K(A) generate candidate architecture transformations mu:A->A_mu.
Admission and preservation are distinct:

Adm_K(A,mu)=PASS

and

Preserve_K(A,A')
iff all contract-required preservation coordinates hold.

Strict same-job architecture improvement:

A' succ_K A
iff
(exists mu in M_K(A): A'=mu(A) and Adm_K(A,mu)=PASS)
and Preserve_K(A,A')
and Gain_K(A,A')
and not GoalDrift_K(A,A').

Gain_K is an evidenced strict improvement under Beta_K on the frozen job. A comparison requires the stated criteria, direction, applicable observations and evidence; trade-offs are retained unless the comparison basis licenses their resolution. Exclusion of goal drift is itself a required positive preservation finding, not the absence of a reported drift.

When Beta_K does not license total aggregation, return the nondominated successor frontier:

Succ_K(A)
=
ND_(succ_K)
{A' : A' succ_K A}.

ND denotes candidates not strictly dominated by another admitted candidate under the declared comparison relation. This frontier is relative to the candidates generated and actually evaluated. When comparison or generator coverage is unresolved, retain those limits and do not infer that a missing dominating witness proves global optimality.

Admissible preserving candidates that do not establish strict gain or exclusion of goal drift
remain in the transformation/coverage analysis as appropriate; they do not count as strict successors.

#### Configured output and admission

Configured output:

```text
AA_K(A)
=
<ArchClass,
 Violations,
 LocalizationFamilies,
 DependencyState,
 InteractionState,
 TransformationFrontier,
 SuccessorFrontier,
 Coverage,
 OpenConflictBlocked,
 Provenance>.
```

Admissibility requires typed A, typed K, explicit authority boundary, preservation basis, and
typed OPEN/BLOCKED/CONFLICT for underdetermined result-sensitive coordinates.

### Recovered historical display: Architect

*Source: [historical System Center](https://github.com/thytabakman-jpg/Reaserch/blob/e71b2d9646711dd80a34d382bdb7ba1f555b07f8/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#88-architecture). Original colour/status and competing generation displays retained as historical claims, not current certification.*

Canonical object ARCHITECTURE-ANALYSIS has current FullMath:

$$
\color{green}{
FullMath(Architect)
=
\langle
N_{AA},W_{AA},G_{AA},P_{AA},L_{AA}
\rangle
}
$$

#### Architecture carrier and contract

Architecture carrier:

$$
\color{green}{
A
=
\langle
N,P,L,owner,type,\Sigma,U,T,O
\rangle
}
$$

Contract:

$$
\color{green}{
K
=
\langle
J,P_K,Q_K,Ctx_K,Cont_K,Adm_K,\Beta_K,Auth_K,Cov_K
\rangle
}
$$

#### Protected behavior and continuation equivalence

Protected behavior:

$$
\color{green}{
Beh_K(A,c)
=
Proj_{P_K}(Traces(A,c))
}
$$

Continuation-sensitive equivalence:

$$
\color{green}{
A\sim_K A'
\iff
\text{no admitted protected observation or continuation distinguishes }A,A'
}
$$

#### Strict improvement and nondominated successors

Strict same-job improvement:

$$
\color{green}{
A'\succ_K A
\iff
Adm_K(A,A')
\land
Preserve_K(A,A')
\land
Gain_K(A,A')
\land
\neg GoalDrift_K(A,A')
}
$$

Nondominated successor frontier:

$$
\boxed{
\color{green}{
Succ_K(A)
=
ND_{\succ_K}
\left\{
A':
\exists\mu\in M_K(A),\
A'=\mu(A),\
Adm_K(A,\mu),\
Preserve_K(A,A')
\right\}
}
}
$$

Source Projects/Tool and System Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24 — 1. Shared Architecture Analysis kernel

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24.md), “1. Shared Architecture Analysis kernel”. Predecessor model or evidence; not synthesized or adopted.*

For architecture object

```text
A = <N,P,L,owner,type,Sigma,U,T,O>
```

and contract

```text
K = <J,P_K,Q_K,Ctx_K,Cont_K,Adm_K,Beta_K,Auth_K,Cov_K>,
```

Architecture Analysis returns

The AA_K(A) kernel signature is displayed in the preceding native-semantics source in §5; the same signature governs this predecessor scope family.

Architecture Improvement is the successor-search projection:

AI_K(A) = Succ_K(A)

with evidence and provenance for admissibility, preservation, and gain.

The six scope tools below are projections of this same kernel. They are not independent primitives.

### Controlled transition architecture

*Recovery provenance: [transfer-016](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-016). Source qualifications retained; no implementation certification follows.*

For state z ∈ Z, admissible actions A_(K,J)(z), outcome relation T_(K,J)(z,a) ⊆ Z ⊔ D (disjoint union), and policy σ mapping states or histories to admissible actions, distinguish control from outcome. The flow is z → enabled actions → selected a → episode execution → an admitted outcome in T(z,a) → successor or typed terminal → applicable reentry. Selecting an action does not determine its environment or native execution outcome. This is a candidate architecture model for systems whose transitions matter, not a requirement that Architect itself own controller execution. See §3 for terminal records and §6 for policy sufficiency.

### Declared hierarchy coverage

Let U be a finite nonempty set of unit IDs with one root r, and p: U minus {r} -> U the immediate-parent function. Require every unit reachable from r by child edges. Let C(u) be the immediate children of u and L(u) be 1 exactly when its same-basis review is present, well-formed, non-investigative, and its required parent alignment has a definite verdict. Then in reverse parent-before-child order define

- N(u) = 1 + sum over v in C(u) of N(v).
- R(u) = L(u) + sum over v in C(u) of R(v).
- S(u) = L(u) AND the conjunction of S(v) over v in C(u).

Review completion on the declared basis equals inventory_declared_complete AND S(r). A negative alignment verdict can complete the review of a unit while recording a finding. Findings, evidence licensing, admissible transformation and semantic closure remain distinct.

## 6. Mathematical justification

Preservation and gain are separate obligations. Mere restructuring, relabeling or file-count reduction does not establish gain. Without a licensed total comparison, retain nondominated/incomparable alternatives.

Proof of strict-successor adequacy for unrestricted architectures remains OPEN; graph adjacency alone is not a causal witness.

### Recovered source passage: 6. Protected behavior/proof identity P_AA

*Source: [ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md), original section “6. Protected behavior/proof identity P_AA”. Historical model; not reconciled or adopted by this recovery pass.*

#### Protected witnesses

A1 architecture judgments are contract-relative, not intrinsic.
A2 representation-only changes do not count as substantive architecture improvement.
A3 architecture localization does not silently imply causal/root-cause semantics.
A4 represented links are possible channels; result-sensitive dependencies require their own witness.
A5 componentwise gains do not imply system gain when interaction/nonseparability remains.
A6 no universal scalar "best architecture" is presumed; nondominance is retained when aggregation
   is unlicensed.
A7 transformation generation and transformation admissibility remain distinct.
A8 same-job preservation blocks goal drift.
A9 continuation-sensitive equivalence protects downstream distinguishability.
A10 SEARCH_OPEN is returned when transformation/coverage completeness is uncertified.
A11 OPEN/BLOCKED/CONFLICT and authority boundaries survive execution.
A12 current full execution includes FTW/DCC/TRC/HF1/HF2 and the current directed scope geometry.

#### Destructive ablations
- remove typed architecture representation -> no architecture target domain;
- remove K-relative obligations -> no architecture-specific violation semantics;
- remove localization -> violated obligations cannot be structurally supported;
- remove dependency recovery -> raw links are overread as load-bearing dependencies;
- remove interaction test -> local gains can be mistaken for system gains;
- remove admissibility/preservation -> successor can change the job or violate authority;
- remove partial-order/nondominance -> unsupported scalar winner is manufactured;
- remove continuation-sensitive equivalence -> representation changes can hide downstream difference;
- remove wrapper/reentry -> changed authoritative state can be treated as terminal prematurely.

#### Local relative closure

Local relative closure requires:
- architecture state and contract are typed;
- no live admitted architecture-specific discriminator remains under the declared basis;
- DCC/TRC are terminal or typed boundary;
- HF-001 does not require upstream return;
- HF2Applicability is resolved and required same-capability continuation is exhausted;
- every retained OPEN has discriminator/resume condition;
- execution truth matches the claim.

Global architecture optimality is not inferred. An empty witnessed successor frontier is compatible with SEARCH_OPEN; it establishes no further admitted improvement only within a demonstrably searched and adequately evidenced basis.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24 — 4. Scope interaction test

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24.md), “4. Scope interaction test”. Predecessor model or evidence; not synthesized or adopted.*

A multi-scope package is irreducible when

JointOutcome_K(S)
is not reconstructible from admitted proper-subscope outcomes under the declared reconciliation semantics.

This licenses interaction-gated expansion:
1. each scope singly;
2. ordered scope pairs where dependencies cross scopes;
3. triples/higher only after noncommutation, nonseparability, changed OPEN state, or protected-result change.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26 — Counterexample checks

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/validation/ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26.md), “Counterexample checks”. Predecessor model or evidence; not synthesized or adopted.*

A local component improvement with adverse interaction does not imply system improvement: preserved.
A raw graph link does not imply protected dependency: preserved.
A localizer does not imply root cause: preserved.
An unlicensed scalar score does not select a unique architecture: preserved.
A representation-only rewrite does not create a strict successor: preserved.
Uncertified generator coverage cannot support global optimality: preserved.

### State sufficiency and policy memory

*Recovery provenance: [transfer-016-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-016-b). Source qualifications retained; no implementation certification follows.*

Let q: Hist → Z represent admitted histories and let A_K,J(h) be their licensed continuation-action sets. If q(h₁)=q(h₂) but A_K,J(h₁)≠A_K,J(h₂), then the representation does not determine the full licensed action set. This alone does not rule out a valid memoryless policy: for a deterministic policy at state z it suffices for action admissibility to choose from the intersection of A_K,J(h) over histories h with q(h)=z, provided that intersection is nonempty. Further outcome and protected-continuation obligations require their own preservation checks. A history-sensitive alternative is σ: Hist → A. To establish StateSufficient_K(Z) for the full protected continuation semantics, prove that q preserves every result-relevant distinction (including provenance, evidence and failure memory where material). Neither a state notation nor a common available action proves Markov sufficiency. The distinction refines the historical memoryless-policy warning; full qualification remains OPEN.

### Hierarchy coverage justification

Every nonroot unit has exactly one parent. Reachability from the sole root therefore excludes disconnected cyclic components and supplies a tree. A reverse parent-before-child traversal visits children before their parent. Induction on subtree height establishes that N(u) counts every declared descendant exactly once (including u), R(u) counts precisely the locally reviewed descendants, and S(u) holds exactly when all declared descendants are locally reviewed. In particular, one missing descendant prevents every ancestor's subtree review from completing. No claim about actual inventory completeness or judgment correctness follows from these recurrences.

## 7. Algorithms and complexity

1. Recover and freeze goal, success conditions, protected constraints, authority and comparison basis.
2. Represent actual architecture and component jobs, ownership, interfaces and boundaries. Examine system, subsystem, component, interface, boundary decomposition and cross-layer responsibilities.
3. Evaluate obligations; localize defects, duplicated ownership, misplaced information, missing links, overlapping responsibilities and unjustified complexity.
4. Distinguish declared references and adjacency from result-sensitive dependencies; evaluate joint interactions rather than assuming component-wise improvements compose.
5. Generate preserving alternatives (consolidate, separate, move, reassign, remove or change structure) and distinguish transformation generation from admissibility.
6. Compare alternatives against the same job and protected observations, including downstream continuations; retain OPEN and conflict where evidence is incomplete.
7. Return the supported frontier, minimal actionable changes, dependencies, tradeoffs, coverage and provenance. Actual mutation is separately authorized.

The declared hierarchy audit validates the parent map, traverses the rooted tree iteratively, and aggregates coverage in reverse traversal order. It uses O(n) auxiliary space and O(n + sum of d(u) log d(u)) structural work for n declared units and child counts d(u), excluding evidence preparation and string comparison costs. Semantic analysis and transformation-frontier exploration complexity remain open.

## 8. Execution architecture

8. Reassess when a material change or newly discovered edge invalidates the previous result.

Take-5 configured D36_C (six scopes × six mode faces) and Reaserch directed source-to-target scope coverage are distinct. The latter is not established by a 36-cell checklist or static graph alone. The Reaserch CURRENT_FULL hierarchy contract pairs same-level GOAL and Architect and ascends to a governing anchor. The controller owns ascent/reentry; configured same-capability HF002 recurrence is a distinct obligation.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24 — 2. Six scope projections

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24.md), “2. Six scope projections”. Predecessor model or evidence; not synthesized or adopted.*

Let SCOPE = {SYSTEM, SUBSYSTEM, COMPONENT, INTERFACE, BOUNDARY_DECOMPOSITION, CROSS_LAYER}.

For scope s,

AA_K^s(A) = Project_s(AA_K(A))

only when the scope projection preserves the contract-relevant architecture semantics and does not erase result-sensitive cross-scope dependencies.

##### AAS-1 SYSTEM

Target:
the complete governed architecture as one system.

Primary questions:
- Are global components, state transitions, ownership, dependencies, and obligations coherent?
- Do local designs jointly preserve protected system behavior?
- Are there system-level interactions invisible locally?

Distinctive output:
global violation, dependency, interaction, and successor frontier.

##### AAS-2 SUBSYSTEM

Target:
a declared enclosed subset X of components plus its induced external interaction surface.

Primary questions:
- Is the internal organization of X coherent?
- Which external dependencies constrain X?
- Does X preserve its contract when considered as a subsystem?

Distinctive output:
subsystem-local architecture state with explicit environmental dependence.

##### AAS-3 COMPONENT

Target:
one typed component n together with owned ports, local state/behavior, and required obligations.

Primary questions:
- Is the component internally coherent?
- Which of its properties are result-sensitive?
- Which local transformations preserve required external behavior?

Distinctive output:
component successor frontier without falsely inferring system-level gain.

##### AAS-4 INTERFACE

Target:
a typed handoff between components/subsystems, including ports, contracts, data/control semantics, authority, temporal assumptions, and failure states.

Primary questions:
- Are producer and consumer semantics compatible?
- Are handoff assumptions explicit and preserved?
- Can OPEN/BLOCKED/CONFLICT states cross the interface without being erased?

Distinctive output:
interface-compatibility and handoff defect frontier.

##### AAS-5 BOUNDARY_DECOMPOSITION

Target:
ownership/enclosure boundaries and alternative decompositions of the same protected job.

Primary questions:
- Is the current decomposition justified?
- Are responsibilities duplicated, orphaned, or split at the wrong boundary?
- Does moving a boundary change protected behavior, authority, provenance, or runtime truth?

Distinctive output:
boundary/decomposition alternatives and nonseparability evidence.

##### AAS-6 CROSS_LAYER

Target:
relations across semantic, capability, package, controller, runtime, evidence/persistence, and authority layers.

Primary questions:
- Does an invariant represented in one layer survive transport into dependent layers?
- Are semantic identity and runtime realization being collapsed?
- Are current pointers, authority, execution claims, and persisted state synchronized?

Distinctive output:
cross-layer transport violations, missing bridges, and propagation successor frontier.

**Persistent system architecture review:** When the reviewed object is an ongoing execution system, evaluate semantic supervision and durable execution as distinct jobs. ChatGPT is a bounded semantic designer, manager, supervisor and exception resolver; an admitted persistent host owns durable queues, worker dispatch, monitoring and recovery. Diagnose any architecture that confuses scheduled prompts, storage, bounded ICC reentry and actual continuous execution. Assess the handoff, independently evidenced availability, authority, duplicate prevention, recovery and receipt paths against the governing goal. This is an applicable review lens, not a mandatory tool chain or a universal requirement for bounded tasks. See the [Capability Knowledge Base](../Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision).

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

A valid same-level frozen goal contract supplies the comparison basis; Goal is one possible provider. The host supplies a semantic analyzer; Multi-Object conditionally reuses the cycle helper. No direct GOAL runtime import or qualified hierarchical controller is established.

### Ownership boundary and provider contracts

The [historical ownership audit](https://github.com/thytabakman-jpg/Reaserch/blob/e01a5b8d277eedf7dffb71df7f9f8f9b8b20ecf1/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_DIAGNOSIS_OWNERSHIP_ORPHAN_AUDIT_001_2026-09-24.md), §2, distinguishes ownership of the architecture ontology, defect/localization semantics, admission, interaction, protected equivalence and successor relation from the source system's search/orchestration responsibilities. Recover that distinction without adopting a mandatory controller: Architect owns the meaning and validity conditions of its returned judgments; suppliers may furnish observations, candidate transformations and domain semantics. Each provider identifies its evidence, scope and coverage limitations. Candidate-generator completeness, comparison-basis adequacy, protected-observation completeness, and interface-semantic attribution are independent open obligations, not settled by possession of a provider callback. Unknown ownership must remain explicit; do not turn a semantic dependency into a transfer of authority.

Separately record accountability for the evaluation contract, completeness of transformation candidates, coverage of protected observations, meaning of specific interfaces and holdout evidence. A contributor or reviewer of any of those inputs is not automatically its owner. Where exactly one accountable owner is required, an empty set of matching ownership claims is unresolved and multiple distinct owner claims conflict. Several sources corroborating the same actor do not create a conflict. Do not run this single-owner check on a legitimately shared responsibility without first separating the accountability being checked from shared contribution.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24 — 3. Composition rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24.md), “3. Composition rule”. Predecessor model or evidence; not synthesized or adopted.*

The six projections are composable only through typed scope handoffs.

For scopes s_i and s_j,

AA^{s_j} o_H AA^{s_i}

is defined only when a handoff H preserves the architecture identity, protected observations, provenance, OPEN/BLOCKED state, and relevant external dependencies.

No assumption of commutation is made.

### Collective ownership and optional composition

Own organization-specific diagnosis and preserving structural alternatives, including local architecture-specific comparison. General strict-successor evaluation may be supplied by Raise the Ceiling or another admissible provider but is not a universal dependency. Accept a valid frozen goal directly from any admissible source; Goal is optional. Structural diagnosis is not causal identification, correction, redundancy synthesis or support certification. Evidence from those judgments may inform analysis without transferring their authority. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

### Goal-relative economy of routes

`RouteReview` and `audit_route_complexity(basis=..., required=..., chosen=..., routes=...)` compare declared routes against the same frozen goal/evidence basis. A route is admitted for comparison only when feasible, protected and covering every required obligation. Cost coordinates are nonnegative counts of avoidable or required user interventions, operations and added structures under a common counting scope; unknown is not zero. For admitted routes a and b, a strictly dominates b when all three costs of a are at most those of b and at least one is smaller. Return DOMINATED with the improving alternatives; INADMISSIBLE for a known infeasible or protection-violating choice; OPEN for missing admission or comparison evidence; otherwise UNDOMINATED_RELATIVE on the declared alternatives. No scalar weighting, universal optimality, or automatic destructive action is implied. Compare to a direct existing route where available before creating new systems or transferring work to the user. An apparently cheaper but unsafe route is not an alternative. Preserve incomparable tradeoffs for host judgment. Comparison is linear in route count for fixed cost dimension, plus obligation coverage checks. Host supplies semantic feasibility, cost estimates, coverage and evidence.

## 10. Implementation correspondence

Local implementation: [Tools/architect.py](../../Tools/architect.py); local tests: [Tests/test_architect.py](../../Tests/test_architect.py). Entry point: `run_architecture_analysis(architecture, contract, analyze_architecture=..., protected_constraints=...)`. Semantic analyzer required. Native core uses the Python standard library. Deterministic declared graph paths, strongly connected components and bounded static source relationship extraction identify possible channels, not proven causal dependencies.

Original Take-5 blob: `b1efe1d729e592f1b97d9b5be13ec558e3e045d1`. The port is a candidate. Initial acyclic-graph smoke check does not certify the full tool. The distinct Take-5 finite evaluator supports bounded intervention evidence and preserving-gain comparisons; its presence upstream does not make those functions available locally.

`declared_dependency_paths`, `cyclic_components` and `static_source_relationships` realize bounded graph diagnostics; `run_architecture_analysis` orchestrates declared contract-relative analysis. Each reachable node's adjacency is read once per path-analysis call and reused across roots, so a one-shot adjacency iterable and a reusable collection representing the same edges yield the same path witnesses. For bounded Markdown inventories, a fenced block closes only on a bare matching marker of at least its opening length, apart from up to three leading spaces and trailing horizontal whitespace. Explicit same-line TeX math delimited by escaped parentheses or brackets is excluded from link extraction; unmatched delimiters remain visible. This bounded rule does not establish complete Markdown or mathematical rendering semantics. Apparent links inside the block are not references; a backtick opener with backticks in its info string is not a fence. This does not make the scanner a complete Markdown parser. Richer intervention and causal claims require separate evidence.

`audit_declared_ownership(basis=..., obligations=..., claims=...)` is an optional independent diagnostic. `OwnershipClaim` identifies the obligation, basis, actor, role and evidence reference. The call scopes rows to the declared obligations and basis, preserves excluded claims with reasons, and counts distinct OWNER actors separately from PROVIDER and REVIEWER. The input expects obligations with exactly one accountable owner. `RESOLVED_IN_DECLARATIONS` is only agreement within the supplied declarations: the authority of a claim, the true ownership and whether the obligation list is complete stay outside the check. No configured analyzer, repository mutation or assignment is implied.

For absolute from-imports, an exact package directory in the selected source basis licenses lookup of named member modules in addition to a known package initializer. An unknown member of an implicit namespace package remains unresolved. These are possible static references, not proof of actual binding. A Markdown link to a directory inferred from a selected file path yields a typed MARKDOWN_DIRECTORY_LINK reference to that directory; directory targets are not additional maintained file nodes. A missing target remains unresolved. Relative from-imports now use the exact package prefix at the declared relative level, with analogous member lookup for explicit and implicit packages. Known package initializers and member modules are possible references; an unknown member of an implicit namespace remains unresolved, and a package initializer importing its own child does not gain an artificial self-edge merely from its implicit base. Direct module imports and beyond-root limitations remain bounded. Neither extension is a complete Python import resolver or Markdown parser.

The general analyzer wrapper now treats a None value in any required output as unavailable rather than an established empty result. The null-field diagnostic retains an explicit CONFLICT or BLOCKED boundary where supplied; otherwise it returns OPEN. When UNIT_JOB_PURITY is protected, authorized exceptions must belong to the frozen ExpectedUnitIds inventory when supplied (invalid contract BLOCKED before the callback). Without an expected inventory, exceptions outside the reported units leave the result OPEN. Explicit known-empty outputs and legitimate exceptions retain their prior bounded meaning.

The independent native audit_hierarchy(basis=..., parents=..., reviews=..., inventory_complete=False) and HierarchyReview record realize declared hierarchical coverage. This operation does not replace run_architecture_analysis or call any other tool. Goal recovery, semantic analysis, actual source inventory, proposal generation and external execution remain host or optional provider responsibilities. Knowledge Web Explorer retains navigation/link integrity, Verify retains independent claim verification, and Raise the Ceiling retains general improvement comparison.

### Initial profile traceability (partial)

The [role-specific obligation profiles](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles) assign Information, Transformation candidate and Formal mathematics to Architect. The following rows ground a first bounded crosswalk in actual code and tests; all unlisted profile obligations and the full historical mathematical inventory remain OPEN. These witnesses do not establish full transformation generation, strict-successor semantics or semantic adequacy.

| Obligation | Authoritative section | Implementation | Witness | Disposition |
|---|---|---|---|---|
| Architect/I01 | §3, bounded declared hierarchy review | `Tools/architect.py:audit_hierarchy` | `Tests/test_architect.py:test_invalid_hierarchy_and_reviews` | VERIFIED_RELATIVE for declared input validation; evidence authenticity OPEN |
| Architect/I04 | §§3,11, hierarchy coverage | `audit_hierarchy` | `test_missing_grandchild_propagates_to_ancestors`; `test_exhaustive_coverage_against_independent_descendant_oracle` | VERIFIED_RELATIVE for bounded declared hierarchy coverage |
| Architect/F02 | §5, contract-relative mathematical model | `audit_hierarchy` realizes the bounded tree-coverage relation only | `test_full_review_not_semantic_closure` | OPEN for the full formal architecture carrier |
| Architect/T02 | §5, protected equivalence and strict successor | Full preservation across continuations remains unrealized in the bounded hierarchy checker | `test_full_review_not_semantic_closure` is a nonclaim witness, not a preservation proof | OPEN |

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

The preceding initial traceability matrix already accounts for `Architect/I01`, `Architect/I04`, `Architect/F02`, `Architect/T02`; retain those dispositions and bounded evidence.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Architect/I02 | [§5](#5-mathematical-model) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_each_null_output_blocks_false_closure` | OPEN — Null analyzer outputs cannot close wrapper; contract-relative structural inference remains host supplied. |
| Architect/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_unknown_alignment_and_basis_drift_and_investigation` | OPEN — Unknown alignment and basis drift propagate; actual semantic dependency and provider adequacy remain open. |
| Architect/T01 | [§7](#7-algorithms-and-complexity) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_exception_outside_frozen_inventory_blocks_before_analyzer` | OPEN — Wrapper rejects an invalid exception; general candidate generation and transformation admission remain open. |
| Architect/T03 | [§2](#2-success-and-governing-conditions) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_known_empty_output_and_explicit_boundaries` | OPEN — Explicit bounded output is retained; same-job strict gain across actual successors remains open. |
| Architect/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_full_review_not_semantic_closure` | OPEN — Hierarchy review does not perform mutation; validate authority handoff and operation-specific reversibility. |
| Architect/F01 | [§4](#4-mathematical-foundations) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_invalid_hierarchy_and_reviews` | OPEN — Rooted hierarchy admission is checked; general typed architecture carrier remains open. |
| Architect/F03 | [§6](#6-mathematical-justification) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_exhaustive_coverage_against_independent_descendant_oracle` | OPEN — Independent descendant oracle checks finite coverage; general successor and localization proofs remain open. |
| Architect/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/architect.py`: `run_architecture_analysis, audit_hierarchy` | `Tests/test_architect.py`: `test_deep_hierarchy_is_iterative` | OPEN — Deep finite traversal is witnessed; dynamic architecture and global frontier qualification remain open. |

## 11. Verification and evidence

Guarded collaboration regression evidence: `Tests/test_integration.py:CollaborationRegressionTests` exercises objective substitution, intermediate-only closure, route dominance and unknown costs, stale outcome evidence, rejected planning actions and independent closure. Full scoped suite: 209/209 passed in ordinary local Python on the candidate derived from the 205-test v1.13 runtime; broader semantic qualification remains OPEN.


**Scanner regression receipt.** On CPython 3.13.5 in ordinary ChatGPT Python, the prior Architect and its existing eight test methods were recovered from the current GitHub source by exact Git blob verification. The two observed scanner defects were reproduced and repaired. All twelve Architect test methods passed, including four added cases for namespace member imports, regular package initializers and members, directory links versus missing targets, and direct module symbol imports. Twenty-five other tests from the earlier portable package also passed (37 mixed-snapshot tests total); this is not verification of the latest complete repository. The actual ownership audit on the pre-repair source basis reported ten scoped declared owners and an open release lifecycle responsibility; the procedure in the root README assigns that responsibility. Full native architecture and semantic qualification remain OPEN.

**Bounded execution receipt (CPython 3.13.5).** Three existing graph tests passed. The cross-tool test extracts the actual in-scope local import graph, checks its acyclicity and Goal-to-Core path, and passes the frozen graph to Multi-Object. No general semantic analyzer or intervention qualification is implied. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt. The independent ownership test includes observer-only, out-of-scope, outdated-basis and conflicting declarations, plus a finite subset oracle.

### Standalone bootstrap acceptance obligations (not executed)

Use one synthetic architecture and its frozen goal to distinguish: a declared link from a witnessed intervention dependency; missing evidence from a violated obligation; local gains with adverse joint effect; a preserving rearrangement without strict gain; two incomparable improving alternatives; incomplete generation from a proved empty frontier; document unit-job purity from parent-purpose coverage; and authorization to recommend from authorization to mutate. Check same-level Goal handoffs for version and scope, and verify that a change in the frozen goal invalidates comparisons made on the old basis. No controller or Core change is implied.

Qualification remains OPEN for semantic analyzer binding, typed state/transition evaluation, dependency intervention witnesses, nonseparable interactions, candidate generation, preservation, nondominated successors, configured coverage, cross-level integration and real-task verification. The declared ownership audit does not close those broader qualifications.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26 — Reconstruction target

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/validation/ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26.md), “Reconstruction target”. Predecessor model or evidence; not synthesized or adopted.*

FullMath(Architect)=<N_AA,W_AA,G_AA,P_AA,L_AA>.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26 — Coordinate check

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/validation/ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26.md), “Coordinate check”. Predecessor model or evidence; not synthesized or adopted.*

N_AA:
PASS. Typed domain, contract, protected behavior, equivalence, violation, support, dependency,
interaction, transformation, preservation, gain, successor and output relations are explicit.

W_AA:
PASS. Current FTW execution graph is imported with observer entry, DCC, Tool Run Closure,
HF-001, HF-002, local/global closure distinction and authority boundary.

G_AA:
PASS. Six-scope directed 6x6 geometry, modes, arity, representation and coverage OPEN are explicit.

P_AA:
PASS. Protected witnesses A1-A12, destructive ablations, closure and nonclaims are explicit.

L_AA:
PASS. Identity, lineage, semantic currentness, runtime boundary, execution truth, authority,
persistence surfaces and OPEN coordinates are explicit.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26 — Regression against maximized 2026-09-24 semantics

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/validation/ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26.md), “Regression against maximized 2026-09-24 semantics”. Predecessor model or evidence; not synthesized or adopted.*

Preserved:
- contract-relative architecture judgment;
- typed dynamic architecture object;
- derived boundaries/interfaces;
- continuation-sensitive equivalence;
- violation semantics;
- noncausal localization;
- result-sensitive dependency;
- interaction/nonseparability;
- admissible transformations;
- preservation and same-job successor relation;
- nondominated frontier;
- SEARCH_OPEN under uncertified coverage.

Added without changing the substantive job:
- current FTW/DCC/TRC/HF1/HF2 execution identity;
- explicit 6x6 geometry identity;
- protected witness/ablation identity;
- currentness/runtime/execution-truth identity.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26 — Verdict

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/validation/ARCHITECTURE_ANALYSIS_FULL_MATH_PROOFCORE_001_2026-09-26.md), “Verdict”. Predecessor model or evidence; not synthesized or adopted.*

No known protected architecture-analysis behavior is lost by the FullMath reconstruction.

ProofCore disposition:
PASS_RELATIVE.

Remaining OPEN coordinates are explicitly typed and do not prevent current configured semantic
execution:
- global minimality;
- generator/obligation/context/continuation completeness;
- generic runtime;
- broad empirical validation;
- universal host interception.

### Bounded graph-verification refinement

For the represented directed graph, path witnesses must consist of actual declared edges, have minimum edge count, and exist exactly for reachable distinct nodes. Cyclic components must equal strongly connected classes with a nonzero-length return path. Independent all-pairs distance and mutual-reachability calculations agreed with native graph functions on all 512 directed three-node graphs, including loops. The integrated 62-test suite passed. These are finite structural results only, not evidence of causal dependency, global architecture optimality or semantic preservation.

### Native unit-job admission and direct audit

For a frozen unit inventory U, declared job set J(u) and explicitly authorized exception subset E of U, the bounded declaration gate now resolves only if every unit is represented, supplied evidence is present and every u in U\\E has exactly one declared primary job. A missing or empty assignment is OPEN, not evidence of an authorized zero-job unit. Multiple distinct jobs are a conditional purity violation; duplicate identical IDs are one declared job. An exception waives this constraint only. The direct native `audit_declared_unit_jobs(expected_units, unit_jobs, evidence, exceptions=())` uses the same declaration guard as the general architecture analyzer, returns explicit inventory or assignment residuals, and leaves semantic adequacy OPEN. This provides a useful standalone computation without requiring a host semantic analyzer for this bounded job. It does not validate the evidence's authority or establish whether a job is genuinely necessary. A controlled regression reproduced the earlier false relative closure on an empty assignment, while a known single assignment and a multiple-job negative control preserved their results. All 36 two-unit/exception combinations matched an independent inventory oracle. Native Root Cause discriminated the missing guard within the two supplied hypotheses; Repair admitted the corrected source on its three observed predicates. The full scoped 74-test suite passed.

### Bounded hierarchy and closure refinement

Pinned source basis: [Personal-Tools commit 71ab7f0](https://github.com/thytabakman-jpg/Personal-Tools/commit/71ab7f0b0488783db3a55e8558a67e6aab05d1e0). Ordinary local Python execution reproduced two false RELATIVE_CLOSE outcomes (all required fields null and an exception outside the frozen inventory). The candidate returns OPEN and BLOCKED respectively. The 15 original Architect methods passed; all 25 candidate methods passed, including a 32-case independent descendant-coverage oracle, invalid tree and stale review cases, explicit boundary preservation and a 5,000-unit deep tree. The complete v1.9 portable runtime's 50 Python blobs matched its manifest and the pinned source tree; the full suite passed 156/156 before and 166/166 after replacing only Architect and its tests. Candidate code/test blob identities: 653d5036f540f665e4188530162742f1390ca630 and dc6ca72681a94285465fc643982b5a723e31e4ed.

The actual ICC controller coordinated four read-only host adapters over native baseline probes, the hierarchy audit, focused regression tests and Raise the Ceiling. Its bounded plan-assessment obligations returned COMPLETE_RELATIVE. The self-review considered nine declared units, seven reviewed and two OPEN (semantic autonomy and historical synthesis); actual completeness was not declared. The native strict-successor comparison used three binary observed coordinates (null guard, invalid exception guard, missing-descendant coverage), changing from (0,0,0) to (1,1,1) with the focused suite protected; the bounded upgrade was admitted as GAIN. Autonomous semantic analysis and full historical synthesis remained CONTINUATION_ADMISSION_OPEN. The host supplied judgments, ranking and evidence admission; neither tool independently established semantic adequacy or global maximality. No GitHub Actions, Codex or Work Mode execution was used.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

Static graph diagnostics alone do not establish causal dependencies or full successor adequacy; declared hierarchy coverage does not establish semantic correctness, actual inventory completeness, preserving transformation adequacy or cross-level interaction truth. Full configured qualification remains OPEN.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

### Recovered predecessor material: ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24 — 5. Architectural consequence

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_SIX_SCOPE_FAMILY_001_2026-09-24.md), “5. Architectural consequence”. Predecessor model or evidence; not synthesized or adopted.*

Architecture Analysis is therefore:

```text
one semantic nucleus
+ six scope projections
+ typed scope composition
+ interaction-sensitive reconciliation
+ recursive search/control.
```

The six-scope family is a dimensioned ToolSpec family, not six unrelated named tools.

<a id="reconciled-ownership-and-concurrency-research"></a>

### Reconciled ownership and concurrency research

The historical ownership audit found OPEN_OWNER for evaluation-basis generation/validation, transformation-generator authority, protected-observation completeness and holdout-fixture ownership; ORPHAN_OWNER for the transformation-completeness certificate; SHARED_INTERFACE for interface meaning with per-interface attribution unresolved. The report found no ownership conflict on its then represented basis. These are historical findings, not a fresh ownership census. Architect owns architecture semantics; external evidence providers do not acquire that authority. Historical HF-001 recurrence and Improvement Core orchestration/persistence assignments do not impose a mandatory runtime dependency on standalone Architect. The bounded owner diagnostic does not establish completeness of candidate generation or observations.


<a id="goal-relationship-diagnostics"></a>

**Goal-relationship diagnostics (recovered candidate).** For an admitted parent obligation and its declared child responsibilities, distinguish: an orphan goal, where no child is assigned to carry a required parent job; a rogue goal, where a child responsibility conflicts with the parent; goal shadowing, where secondary work displaces a primary obligation; duplicated jobs, where apparently repeated content must be compared by local function (an abstract, introduction, contribution and conclusion may address different reader states); and a missing handoff, where an intermediate result has no usable connection to the next required task (for example, a conclusion moving to future research without a usable diagnostic). These are distinct candidate findings, not automatic defects inferred from names, ordering or similarity. Require evidence of assignment, conflict, priority/displacement, local contribution or the missing connection, respectively. The historical audit reported no rogue goal among its load-bearing blocks; that finding is not a general guarantee. Goal recovers the target; Architect evaluates these relationships against it. Native detection of the full diagnostic family remains OPEN.

Recovery provenance: [TM17, original excerpt and source](https://github.com/thytabakman-jpg/Reaserch/blob/930175f4322ca202018298598ffa804dbeb040c4/Tool%20Research%20Transfer%20v1.md#batch-005-goal-diagnostics). Specification-level synthesis; not new native behaviour.


**Concurrency candidate.** For two relevant distinct events in a legal configuration, distinguish witnessed causal precedence (in either direction), conflict (cannot co-occur), protected independence (both otherwise enabled orders legal and continuation-equivalent), and OPEN. A configuration is pairwise causally complete only if each co-occurring pair has evidenced order or independence; a legal configuration contains no conflict. Serialization safety additionally needs independent incomparable pairs. Unresolved pairs outside admitted configurations do not justify fabricated order or independence. Finite configurations permit finite critical-pair checks; the reachable global configuration space may still be infinite.

The historical Scoped Concurrency Composition (SCC) candidate separates scope graph, event order, conflict, independence, enabling, scheduler, delta composition, join, closure/reentry and terminal aggregation. Its candidate laws require causal closure and conflict freedom; legal protected commutation of independent events and deltas; licensed scope-local authority; complete consumer or terminal disposition for closed/suspended scopes; no local-to-global completion promotion without terminal aggregation; rejoining outputs from spawned/reentered scopes; fairness relative to the scheduling basis; legal global aggregation of closed/suspended required scopes; and legal order-respecting serialization with protected equivalence under independent reorderings. The pairwise condition is a proposed premise for serialization coherence, not by itself a proof of all these laws. Finite callback return, global scheduler termination, evolving meta-bases, minimality and macro well-foundedness remain OPEN.

Architect can assess structural and protected interaction obligations on this basis; actual scheduler, controller and runtime ownership requires separate reconciliation. No historical SCC runtime is installed or asserted. Further semantic and empirical verification is required, especially on noncommuting deltas, scope joins and local/global closure.

Recovery provenance: [transfer-032](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-032), [transfer-033](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-033), [transfer-043](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-043), [transfer-044](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-044). Existing bounded ownership checks: [implementation and tests](https://github.com/thytabakman-jpg/Personal-Tools/commit/136822e7b15032287a5f1ce7bef901db433397a9).

<a id="reconciled-physical-hierarchy-audit-and-predecessor-evidence"></a>

### Reconciled physical hierarchy audit and predecessor evidence

**Physical organization.** Establish each file's evidenced primary job before reviewing parent-folder purpose, sibling distinctions, useful depth and browsing usability. The physical tree is a primary-placement representation, not the many-to-many knowledge web. Preserve semantic nodes, cross-relations, runtime dependencies, evidence, compatibility paths and manuscript protections. Review admitted batches bottom-up; neither a sole child, a small README nor a missing README establishes redundancy or deletion authority. Distinguish exact matches, path-rewritten variants and unique content.

**Document restructuring.** For a research audit requiring substantial body reorganization, freeze its accepted source and status; inventory all existing findings, including negative/failed findings and unresolved ones; map purpose, distinct jobs, results, dependencies, methods, evidence and limitations to substantive sections, then derive the TOC from the proposed body. Preserve necessary inferential or historical ordering and anchors. Recheck actual before/after content and navigation destinations rather than counting links alone. Use a lighter path for small repairs; no mandatory configured tool chain or novelty claim follows. Distinguish reader-oriented navigation grouping from source containment or proof dependency; test actual rendering separately from static link counts, and reconcile concurrent source changes before writing. Project-specific audit, inherited failures and execution limitations remain at the original evidence owner.

**Historical executable comparison.** The old architecture wrapper supplies the same required carrier and protected-state gate. Current run_architecture_analysis adds frozen contract-authorized exceptions, expected-unit inventory, null-output rejection and stronger independent unit-job checks; retain it rather than replacing it with the old wrapper that accepts analyzer-supplied exceptions. The historical eight-witness MT checker checks labels/record shape (O36, InquiryState, ObserverMode, HF1, TRC36, K_MT, PDM, continuation equivalence); it is not independent behavioural equivalence evidence. Actual semantic and configured equivalence remain OPEN.

Recovery provenance: [transfer-039](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-039), [transfer-040](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-040), [transfer-041](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-041), [transfer-045](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-045), [transfer-050](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-050). Exact original legacy sources remain unchanged and were verified against staged snapshots. The comparison is specification-level and source-level, not a native historical-equivalence test.

## 13. Sources and provenance

- [Take-5 architecture native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/architecture_analysis.py), [finite evaluator](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/architecture_finite.py), [tool mathematics crosswalk](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/architecture/MATHEMATICS.md)
- [Reaserch full mathematical definition 002](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ARCHITECTURE_ANALYSIS_FULL_MATH_002_2026-09-26.md)
- [GOAL–Architect orchestration contract](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml)
- [Take-5 Architect invocation prompt](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/Architect%20Prompt.md)

This specification describes the intended Personal-Tools design without certifying equivalence between the Reaserch formal tool, Take-5 configured runtime and local native carrier. Historical research, proofs and run receipts retain their separate authority.

## Bounded continuity refinement — Required-provider and declared-handoff audit

`audit_handoffs(*, basis, obligations, claims, handoffs, required_providers=None)` checks declared ownership and provider-to-owner receipt references. The optional independent required-provider inventory exposes providers missing even from the claims. A declared provider needs a reference to the single declared owner. Conflicting ownership yields CONFLICT; missing declarations/references or invalid triples yield OPEN; resolved declarations retain execution_status OPEN. Authenticity, inventory completeness and actual transfer remain separate.

Native regression evidence: [continuity resource tests](../../Tests/test_continuity_resource.py) and [individual ICC refinement tests](../../Tests/test_continuity_icc.py). The combined scoped suite returned 437/437 in ordinary Python. This extension preserves the existing standalone interfaces. Full semantic, host integration and fresh-conversation qualification remain OPEN; source integration does not imply runtime refresh.


## Shared graph and collaboration refinement

`declared_dependency_predecessors` retains shortest deterministic witnesses with one predecessor per reachable distinct node, and `dependency_path` reconstructs selected witnesses. The old full-path API is unchanged. `cyclic_components` delegates to Core's admitted iterative operation while preserving the list contract. Optional full-analysis collaboration uses the Core 4/4 profile, not a mandatory dependency of ordinary architecture functions. See [shared refinement](../Tool%20Collaboration%20and%20Optimization%20v1.md).

## Optional application: educational representation ownership

Distinguish conceptual identity and relationships, symbolic recognition, model geometry and motion, explanatory content, interaction/navigation, and presentation/export. These are responsibility boundaries, not mandatory separate files or services. Find the authoritative owner and actual consumers before changing an implementation; a static teaching diagram may be replaceable independently without becoming the runtime model. Keep representation identity across renderers and avoid competing navigation paths or duplicate sources of meaning. Use existing declared ownership, hierarchy, handoff and dependency audits as appropriate; Pedagogy owns the learning-purpose and continuity review.


## JavaScript source intake (bounded)

The shared `Core/source_intake.py` module classifies source paths and extracts
explicit relative JavaScript/TypeScript module references. Native Architect
`static_source_relationships` consumes this evidence for selected sources.
This is lexical evidence, not parser-complete module resolution or runtime
verification. See [Source Intake and Render Evidence]( ../Integration/Source%20Intake%20and%20Render%20Evidence.md). Interactive 3D capture and cross-tool adapters remain open.
