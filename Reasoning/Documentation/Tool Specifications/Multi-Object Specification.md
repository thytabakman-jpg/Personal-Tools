# Multi-Object Specification

## Practical orientation

**Question:** What becomes visible only through joint analysis?

**Example:** Three binary variables can obey even parity although every pair allows all four combinations. Pairwise completeness misses the joint constraint.

**Native starting points:** `Tools.multiobject.run_multiobject`, `Tools.multiobject.analyze_projection_hierarchy`, `Tools.multiobject.analyze_adaptive_projection_rank`.

**Inputs:** Frozen objects and an admitted provider, or finite domains and allowed tuples.

**Interpretation boundary:** Finite projection closure is relative to the supplied relation and budget, not all real relationships.

**Transfer exercise:** Why is pairwise information insufficient to reconstruct the even-parity triples?

**Related tools:** Architect examines structure; PD examines result-changing distinctions. These are optional routes, not required invocations.


Version: 2.12 | Status: greenfield design specification; implementation qualification OPEN. Existing native code is a reference candidate, not a prescribed solution.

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

Multi-Object, relation and interaction discovery across distinct objects.

### 1.2 Purpose and problem

Recover shared and higher-order structure that isolated or pairwise analysis cannot guarantee.

### 1.3 Governing goal and goal type

A declared packet of at least three distinct objects; discover and test evidenced relations, reducibility and residual interactions on the admitted vocabulary and search basis; success is scoped reconciliation with faithful uncertainty. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

The user's question selects relevant relation scope; each object's own identity, role and purpose remain independently frozen.

### 1.5 Roles and responsibilities

Own route orchestration and relation/reconciliation contracts; domain-specific relation generation and isolation evidence belong to the provider (§9).

### 1.6 Scope and applicability

At least three admitted distinct objects, specified evidence, vocabulary and search basis; finite coverage is relative.

### 1.7 Non-goals and ownership boundaries

Does not mutate source objects, equate novelty with emergence or certify exhaustive relations from a finite run.

### Contract detail and recovered foundations

Discover and test relationships and interactions among at least three distinct objects that isolated analysis cannot guarantee. Recover pairwise, shared, asymmetric, bridging, higher-order, conflicting and emergent structure; distinguish relations explained by lower-order composition from genuinely joint findings. Preserve frozen object identity, independent evidence routes, reducibility challenge and typed uncertainty.

The tool does not merely compare documents in sequence, equate textual novelty with emergent relations, modify source objects, or assume all relations are discovered by a finite run. Domain-specific relation generation is an explicit semantic provider responsibility.

### Recovered Take-2 model: 1. Governing identity

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “1. Governing identity”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Shared substantive material is maintained in the [later recovered model](#recovered-take-5-model-1-governing-identity). The earlier snapshot recovered the current identity before Take-5 native runtime realization; the later source identifies it as governing that later orchestration. Preserve that chronological distinction. The shared identity is maintained in the later section.

### Recovered Take-5 model: 1. Governing identity

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “1. Governing identity”. Historical candidate or predecessor contract; no synthesis or current promotion.*

For protected job J and basis K:

```
FullMath_(J,K)(MultiObject)
=
<N_MO,W_MO,G_MO,P_MO,L_MO>.
```

This package records the recovered MultiObject identity that governed the later
Take-5 native orchestration implementation. It specializes:

architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md

The current identity is the adaptive multidirectional Multi-Object Connector v0.2
with the 2026-09-26 semantic factorization/currentness update.

The connector's protected job is:

discover and test relation/interaction information that isolated-object analysis
cannot guarantee, while preserving frozen object identity, independent lower-order
and full-joint routes, reducibility challenge, typed reconciliation, OPEN/CONFLICT/
incomparability, and applicable direction/order/hierarchy/view extensions.

Reading order: §2 defines the relation-discovery and reconciliation kernel; §§3–4 define execution and search coverage; §5 states the protected distinctions; §§6–10 establish authority, runtime boundaries and the scope of closure. The two-role factorization is a semantic responsibility decomposition, not a waiver of route or coverage obligations.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

All required pair and independent joint routes evidenced, lower-order synthesis reconciled, candidate residuals challenged and uncertainty retained.

### 2.2 Completion and reopening criteria

Reenter on material object or evidence changes; missing routes/provider evidence block the corresponding execution claim.

### 2.3 Constraints

Route isolation, admissible evidence and declared composition basis; preserve distinct objects and typed unknowns.

### 2.4 Invariants

Frozen object identity, independent routes, reducibility challenges and distinction between joint difference and genuine residual.

### 2.5 Optimization objectives

Improve supported coverage and reconciliation without sacrificing isolation; no universal ranking or maximality claim adopted.

### 2.6 Authority and gates

Expansion and full configured claims require their own gates; no source mutation authority.

### Contract detail and recovered requirements

### Success and completion

Closure is relative to object packets, evidence, vocabulary, relation generator, search basis and coverage. A missing or invalid provider or missing route isolation cannot be reported as successful domain execution. Global completeness, generator adequacy and future-domain holdout remain separate obligations.

### Protected requirements

- Frozen object identity; all required pair routes; pair isolation; independent full-joint route.
- Lower-order synthesis, typed reconciliation and explicit reducibility challenge.
- Higher-order residual typing, conflict/OPEN/incomparability preservation and gated expansion.
- Material-delta reentry; configured adequacy boundary; full tool identity.
- Pairwise findings are not global closure; joint difference is not proven higher-order residual.
- Route agreement does not certify generator adequacy; finite zero yield does not certify completeness.
- No claim of global minimality from the basis-relative two-role factorization.

### Recovered Take-2 model: 5. Protected behavior identity P_MO

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “5. Protected behavior identity P_MO”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Current protected behaviors include at least:

```
P_MO_specific =
{
 MO_FROZEN_OBJECT_IDENTITY,
 MO_REQUIRED_PAIR_COVERAGE,
 MO_PAIR_ROUTE_ISOLATION,
 MO_INDEPENDENT_FULL_JOINT_ROUTE,
 MO_LOWER_ORDER_SYNTHESIS,
 MO_TYPED_RECONCILIATION,
 MO_REDUCIBILITY_CHALLENGE,
 MO_HIGHER_ORDER_RESIDUAL_TYPING,
 MO_OPEN_CONFLICT_INCOMPARABILITY_PRESERVATION,
 MO_GATED_VIEW_EXPANSION,
 MO_MATERIAL_DELTA_REENTRY,
 MO_CONFIGURED_ADEQUACY_BOUNDARY,
 MO_FULL_TOOL_IDENTITY
}.
```

Protected non-collapses include:

```
pairwise_findings != global_relation_closure
```

```
joint_difference != justified_higher_order_residual
```

```
route_agreement != generator_family_adequacy
```

```
finite_zero_yield != global_completeness
```

```
two_role_factorization != global_minimality_proof
```

```
native_semantics != configured_search/wrapper_adequacy
```

The 2026-09-26 ProofCore receipt supports semantic preservation of the two-role
factorization relative to existing validation 001-004. It does not close generic
runtime equivalence, future-domain holdout or global minimality.

### Recovered Take-5 model: 5. Protected behavior identity P_MO

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “5. Protected behavior identity P_MO”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Identical substantive historical section is maintained once at [Take-2 parallel source](#recovered-take-2-model-5-protected-behavior-identity-p_mo); this heading and independent provenance remain for traceability.

### Recovered historical model: MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26 — Protected configured obligations

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md), “Protected configured obligations”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

The semantic two-role kernel does not absorb:
- generator adequacy;
- route isolation;
- search/coverage basis;
- consumer-path adequacy;
- end-to-end trace;
- DCC discovery closure;
- FTW/HF1/HF2 configured continuation;
- current all-pairs requirement pending contrary preservation proof.

These remain required configured obligations when result-sensitive.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Governing constraints

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Governing constraints”. Predecessor model or evidence; not synthesized or adopted.*

1. Freeze object identity, type, scope, target, authority, primitives, dependencies, inferential role, and relevant outputs before relation discovery becomes result-sensitive.
2. Preserve OPEN coordinates when unresolved alternatives can change a result.
3. Do not infer a relation merely from lexical similarity, analogy, co-occurrence, or usefulness.
4. "No licensed relation" is a valid result.
5. Pairwise results do not establish global or higher-order results unless a local-to-global decomposition has independently been established.
6. Joint analysis does not replace pairwise analysis. The two routes are independently informative and must be reconciled.
7. Raw branch outputs remain separate until the declared synthesis barrier.
8. Order/permutation expansion is gated by demonstrated order sensitivity rather than run automatically.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 18 Closure

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “18 Closure”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Current terminal statuses include

BASIS_RELATIVE_RELATION_CLOSURE
OPEN
EXTERNAL_BLOCK
INCOMPARABLE_RELATION_GRAPHS
ESCALATE_HF001
TRANSFER_HANDOFF
BUDGET_EXHAUSTED_WITH_LIVE_FRONTIER.

Closure is relative to frozen object packets, semantic basis, relation vocabulary, views, capability/generator basis, evidence, and search bounds.

Finite zero yield does not establish global relation completeness.

### Protected job provenance

*Recovery provenance: [transfer-007](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-007). Source qualifications retained; no implementation certification follows.*

The recovered frozen-job list is substantively represented in the [protected requirements](#protected-requirements) above; this source adds independent provenance, not a competing job.

## 3. Inputs, outputs and state

### Inputs and admission

Supply an explicit set of distinct objects, evidence basis, relation vocabulary, scope and required domain provider. Freeze each object before route execution:

```text
F(X_i) = <identity,type,scope,target,primitives,dependencies,role,outputs,OPEN>
X = <X_1,...,X_n>, n >= 3
```

An unresolved material coordinate remains OPEN, not silently repaired during relationship search. Reject insufficient, duplicate or invalid frozen objects. Supply previous recurrence signature only when reentering a genuinely comparable state.

### Outputs

Return structured frozen state, independent joint result, pair results, synthesis, residual judgments, triggered requests/results, reconciliation, evidence, blocker, material delta and recurrence signature.

Reconciliation types: CONVERGENT, PAIRWISE_ONLY, JOINT_ONLY, REFINEMENT, CONFLICT, OPEN. Native residual types include PAIRWISE_RECOVERABLE, ZERO_RELATIVE_RESIDUAL, EXPLAINED_RESIDUAL, HIGHER_ORDER_RESIDUAL, OPEN_REDUCIBILITY, CONFLICT, OPEN.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Input

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Input”. Predecessor model or evidence; not synthesized or adopted.*

Let

\[
X=\langle X_1,\ldots,X_n\rangle,\qquad n\ge 3.
\]

For the three-object specialization:

\[
X=\langle A,B,C\rangle.
\]

Each object receives a frozen semantic packet:

| Field | Requirement |
|---|---|
| identity | exact referent |
| type | semantic/functional type |
| scope | in-scope domain |
| target | what the object bears on |
| primitives | load-bearing terms/relations |
| dependencies | known upstream requirements |
| role | inferential/analytic/practical role |
| outputs | result objects relevant to the run |
| OPEN coordinates | unresolved alternatives that can change results |

Use the repository semantic preflight when any field is load-bearing and unresolved.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 7 — Closure and output

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 7 — Closure and output”. Predecessor model or evidence; not synthesized or adopted.*

The connector output is:

\[
PD_n(X)=
\operatorname{Close}
\left(
\operatorname{Reconcile}
\left[
\operatorname{Synthesize}(R_2(X)),
J_n
\right]
\right),
\]

with the order branch appended only when Stage 6 triggers.

Required output sections:

1. frozen object packets;
2. pairwise relation ledger;
3. pair-synthesis findings;
4. joint findings;
5. irreducibility classifications;
6. reconciliation map;
7. order-sensitivity status;
8. OPEN coordinates;
9. candidate transfers or implications;
10. zero-yield stages.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Discovery reporting and provenance contract

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Discovery reporting and provenance contract”. Predecessor model or evidence; not synthesized or adopted.*

**Output is finding-first, not a count of tool passes.** For each distinct material candidate, and separately for each material negative result, report four noninterchangeable answers.

1. **Project delta — what was learned.** State the exact relation, counterexample, failure, or useful non-result compared with the pre-run evidence basis. Identify the frozen objects, types, assumptions and whether this is new, corroborated, equivalent to a recorded claim, contradictory, or a strict extension. A repeated result links to its prior finding identity instead of acquiring a new discovery number.
2. **Establishment — what the run warrants.** Identify observation, conjecture, tested bounded case, scoped proof, scoped counterexample, or independent verification, with its exact source/proof/test locator and limits. A proof produced during this run is not automatically a historically novel theorem.
3. **Predecessor — what was already known.** Record relevant inherited mathematics and the closest identified equivalent results, including cross-field formulations; distinguish an actual literature/equivalence search from a recalled analogy or an unperformed search. If not investigated, mark `NOT_AUDITED`, not novel.
4. **Original residual — what the complete combination adds.** Identify any substantive non-equivalent result obtained by combining inherited ingredients, along with exact comparison evidence and remaining rival/equivalence doubts. Classify as inherited, uninvestigated, supported candidate, or historically supported claim relative to documented search scope. Never infer that no earlier human knew it from search silence.

**For every finding, preserve:** stable claim/finding identity or explicit pending assignment; parent report and exact source link; type/assumption/quantifier scope; relation to the original research question; proof/test status; historical-originality status; new-to-project status; beneficiaries; failed/negative routes; remaining OPEN conditions; and the actual execution mode and receipts (native full engine, scoped executable test, structured semantic analysis, or unexecuted proposal). Source content, registry registration, mathematical proof, and historical priority are independent authorities.

**Intake:** First compare exact definitions and claims with the relevant owning research-object ledger, question-first knowledge owner and existing off-goal register. For material off-goal candidates, update the legitimate discovery register by evidence, without creating competing theorem authority. If no new candidate was established, say `NO NEW MATERIAL CANDIDATE` with the inspected scope. A document title, an output category or an observer pass never substitutes for claim-level identification and provenance. Retain the original report as historical evidence rather than rewriting earlier outcomes.

**Release check:** report actual discovered/failed results first, then methods and coverage; include independent pair/joint provenance, conflicting evidence and zero-yield branches. Do not count a registry entry, report filename, theorem label or proof as a historically original contribution, or describe runtime execution absent an actual native receipt.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — v0.2 output additions

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “v0.2 output additions”. Predecessor model or evidence; not synthesized or adopted.*

In addition to v0.1 outputs report:
- directional/asymmetry ledger;
- forward/backward reconciliation;
- hierarchical up/down reconciliation;
- intermediate-arity trigger ledger;
- view-provenance map;
- counterfactual/rival survival map;
- recursive cycle ancestry;
- semantic-delta ledger;
- search-coverage statement;
- RTC v2 gain/failure record when selected;
- by-products.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 6 Reconciliation

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “6 Reconciliation”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Q = PD(S_2,J_n).

Material findings receive CONVERGENT, PAIRWISE_ONLY, JOINT_ONLY, REFINEMENT, CONFLICT, or OPEN.

## 4. Mathematical foundations

Frozen objects, relation vocabulary, admissible evidence, arity and composition basis govern the relation universe. PD is a licensed relation-discovery primitive in the mathematical model, not a claim of a native PD import. See §§3 and 5.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Relation vocabulary

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Relation vocabulary”. Predecessor model or evidence; not synthesized or adopted.*

Candidate relations are typed rather than recorded as generic "connections".

Initial relation classes:

- SAME_GENERATOR
- SHARED_DEPENDENCY
- SUPPORTS
- CONSTRAINS
- CONTRADICTS
- TRANSFERS_TO
- COMPOSES_WITH
- FILLS_GAP_IN
- SUPERSEDES
- ANALOGOUS_ONLY
- NO_LICENSED_RELATION
- OPEN

A run may introduce a new relation type only when its semantics, directionality, arity, evidence basis, and failure conditions are made explicit.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 1 Input and frozen objects

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “1 Input and frozen objects”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

X=<X_1,...,X_n>, n>=3.

Each object receives a frozen semantic packet F(X_i) containing identity, type, scope, target, primitives, dependencies, role, outputs, and result-sensitive OPEN coordinates.

F(X)={F(X_1),...,F(X_n)}.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 4 Independent joint route

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “4 Independent joint route”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

J_n = PD(<X_1,...,X_n>).

The joint route is independent of same-cycle pair findings until reconciliation.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 5 Typed relation universe and higher-order residual

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “5 Typed relation universe and higher-order residual”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For object set X,

Rel_K(X)
=
{<S,r,e>:
 emptyset != S subseteq X,
 r in V_R,
 e licenses r(S)}.

Pairwise projection:

Rel_2(X)={q in Rel_K(X): |S_q|=2}.

Higher-order residual:

H_n = Rel_K(X) - Cl_pair(Rel_2(X)).

For the original three-object presentation:

Delta_3 = J_3 - Closure(R_AB union R_AC union R_BC).

Subtraction is semantic, not textual.

A higher-order candidate requires member-removal and licensed-composition challenge.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 7 Direction/asymmetry

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “7 Direction/asymmetry”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For directional relation candidates, test independently

X_i -> X_j

and

X_j -> X_i.

Forward licensing does not license the reverse edge.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 9 Hierarchy

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “9 Hierarchy”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Bottom-up:
members -> local relations -> composed subsystem -> whole-system candidate.

Top-down:
whole-system candidate -> required substructures/interfaces -> member constraints.

The analysis tests composition, decomposition, cross-level type change, interface/member confusion, and invalid attribution of global properties to members.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 12 Multi-view search state

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “12 Multi-view search state”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

The search frame spans distinct axes:
ARITY
DIRECTION
BRIDGE ORIENTATION
HIERARCHY
REPRESENTATION
ORDER
TIME/STATE
TRANSFER NEIGHBORHOOD.

View provenance records which axes exposed, recovered, challenged, or failed to recover each finding.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 14 Factorization / quotient view

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “14 Factorization / quotient view”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For relation state R and admissible factor basis B, a factorization candidate is

(B',epsilon,alpha,tensor)

such that

R approx_K tensor_alpha(B',epsilon).

A quotient/residual expression

epsilon = R /_alpha B'

is licensed only by an explicit AccountingRule.

Factor frontier:

Fact_K(R)
=
ND_preorderK {
(B',epsilon,alpha,tensor):
R approx_K tensor_alpha(B',epsilon)
}.

Reconstruction invariant:

protected source approx_K licensed_composition(admitted factors,residual).

Without AccountingRule and ReconstructionCheck, factorization is not admitted.

Residual statuses include ZERO_RELATIVE_RESIDUAL, EXPLAINED_RESIDUAL, HIGHER_ORDER_RESIDUAL, CONFLICT, OPEN.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 17 Continuation/intervention equivalence unification

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “17 Continuation/intervention equivalence unification”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For histories, states, or configurations Y, admitted continuation/intervention family H, and protected target-relative observables P,

y_1 equiv_(H,P) y_2

iff every admitted h in H yields equivalent protected observable behavior while preserving OPEN/CONFLICT/BLOCKED distinctions.

This schema connects Multi-Object work to state quotients, configured-tool behavioral classes, specialization equivalence, and potentially historical-version equivalence.

Its universal congruence/minimal sufficient-H theory remains OPEN.

## 5. Mathematical model

```text
R_ij = PD(X_i,X_j), for every unordered pair i < j
R_2(X) = {R_ij : 1 <= i < j <= n}
|R_2(X)| = n(n-1)/2
S_2 = PD({R_ij})
J_n = PD(<X_1,...,X_n>)  [independent full-joint route]
Rel_K(X) = {<S,r,e> : nonempty S subset X or S = X,
                      r in V_R, e licenses r(S)}
Rel_2(X) = {q in Rel_K(X) : |S_q| = 2}
H_n = Rel_K(X) minus Cl_pair(Rel_2(X))
Delta_3 = J_3 minus Closure(R_AB union R_AC union R_BC)
```

PD denotes the licensed relation-discovery primitive, not an assertion that an arbitrary host has implemented it. Subtraction is semantic relative to a declared composition basis; a different joint observation is not automatically a higher-order residual. Challenge reducibility and, where relevant, member removal.

The recovered basis-relative two-role factorization is:

```text
MO_core^2 = <G_rel^MO, C_rel^MO>
```

### Recovered source passage: Prior kernel candidate

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Prior kernel candidate”. Historical model; not reconciled or adopted by this recovery pass.*

MO_core=
<G_pair,
 G_joint,
 C_reconcile,
 J_residual>.

Open:
1. pair synthesis independent factor?
2. pair/joint separate factors or one arity-search family?
3. residual judgment separate from reconciliation?
4. flat vs interaction-aware coverage?
5. modifier tests vs higher-order residual?

<a id="round-1-pair-synthesis"></a>

### Recovered source passage: Round 1 — Pair synthesis

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Round 1 — Pair synthesis”. Historical model; not reconciled or adopted by this recovery pass.*

Pair synthesis operates on the completed pair ledger to find common generators, shared dependencies, asymmetries, bridge objects and conflicts.

This is not a third independent evidence route.
It is a transformation over the lower-order relation result.

When C_reconcile is typed as reconciliation/synthesis rather than mere equality comparison, pair synthesis is reconstructible as the lower-order synthesis phase of C_reconcile.

Ablation witness:
removing synthesis behavior loses cross-pair common structure.
Representation witness:
that behavior can remain inside C_reconcile without requiring a separate kernel coordinate.

Disposition:
PAIR_SYNTHESIS = CONFIGURED PHASE OF RECONCILIATION, not independent primitive factor.

Material delta: YES.

<a id="round-2-pair-and-joint-generators"></a>

### Recovered source passage: Round 2 — Pair and joint generators

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Round 2 — Pair and joint generators”. Historical model; not reconciled or adopted by this recovery pass.*

G_pair and G_joint differ by:
- arity/support;
- information barrier;
- coverage obligation.

They need not be different mathematical generator families.

Define:

G_rel(X;SupportClass,Isolation,GeneratorConfig).

Required current configurations include:

G_rel(X;PAIR,isolated,...)
and
G_rel(X;FULL_JOINT,isolated_from_pair_findings,...).

The protected distinction remains in the configuration and execution barrier.

Therefore:
separate pair/joint ROUTES remain mandatory,
but separate pair/joint GENERATOR PRIMITIVES are not required.

Candidate compression:

G_rel^MO =
configured relation-generation family with mandatory pair and independent joint routes.

Material delta: YES.

<a id="round-3-residual-judgment"></a>

### Recovered source passage: Candidate compressed kernel

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Candidate compressed kernel”. Historical model; not reconciled or adopted by this recovery pass.*

MO_core^2 =
<G_rel^MO,
 C_rel^MO>.

Where:

G_rel^MO
owns:
- frozen-object relation generation;
- mandatory isolated pair routes under current protocol;
- independent full-joint route;
- triggered intermediate-arity/view generation.

C_rel^MO
owns:
- lower-order synthesis;
- pair/joint reconciliation;
- explicit reducibility/accounting challenge;
- higher-order residual typing;
- conflict/OPEN/incomparability preservation.

Configured adequacy remains outside the semantic two-role kernel:

MO_ConfiguredAdequacy =
<GeneratorAdequacy,
 RouteIsolation,
 CoverageBasis,
 ConsumptionAdequacy,
 EndToEndTrace,
 DCCState,
 FTW/HF1/HF2 contracts>.

### Recovered historical display: Multi-Object

*Source: [System Center historical display](https://github.com/thytabakman-jpg/Reaserch/blob/b78f2847ce77c3e43f7a28acb09a92a6a4b1ba57/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#87-multi_object_momt). Historical status and competing kernel preserved.*

The FULL-SPECTRUM family label is not itself a distinct peer identity:

$$
\boxed{
\color{red}{
\textsf{MULTI\_OBJECT\_MOMT}
}
}
$$

The current Multi-Object semantic kernel is recovered:

$$
\boxed{
\color{green}{
MO^{2}_{core}
=
\left\langle
G^{MO}_{rel},
C^{MO}_{rel}
\right\rangle
}
}
$$

G_rel^MO owns configured relation generation over frozen objects. C_rel^MO owns lower-order synthesis, pair/joint reconciliation, reducibility/accounting challenge, higher-order residual typing, and preservation of CONFLICT, OPEN, and incomparability.

Open coordinates:

$$
\color{red}{
\{
\textsf{global minimality},
\textsf{universal pair-enumeration necessity},
\textsf{complete generator adequacy},
\textsf{generic runtime},
\textsf{future-domain holdout}
\}
}
$$

Source Projects/Tool and System Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md

### Recovered Take-2 model: 2. Native semantics N_MO

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “2. Native semantics N_MO”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Shared substantive material is maintained in the [later recovered model](#recovered-take-5-model-2-native-semantics-n_mo). The older historical snapshot wrote R_2(X)={R_ij:1≤i<j≤n} and |R_2(X)|=binom(n,2), and H_n=Rel_K(X)−Cl_pair(Rel_2(X)). The later source corrects the first cardinality to count indexed routes rather than distinct outcomes, and restricts the second candidate frontier to support size at least three, with semantic subtraction, proper-subpackage accounting and non-reducibility challenge. These are material historical formula differences, not alternate current requirements. The earlier wording required licensed-composition/reducibility and applicable member-removal challenges; those remain in the later, more explicit formulation. The older cycle-budget caveat also survives there.

### Recovered Take-5 model: 2. Native semantics N_MO

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “2. Native semantics N_MO”. Historical candidate or predecessor contract; no synthesis or current promotion.*

```
N_MO
=
<Type_MO,Dom_MO,Cod_MO,State_MO,Graph_MO,Adm_MO,Obs_MO>.
```

#### Type

```
Type_MO = AdaptiveTypedMultiObjectRelationDiscovery
```

#### Domain

```
X=<X_1,...,X_n>, n>=3.
```

Each member has a frozen semantic packet:

```
F(X_i)
=
<identity,type,scope,target,primitives,dependencies,role,outputs,OPEN>.
```

The object set is:

```
F(X)={F(X_1),...,F(X_n)}.
```

Index membership is distinct from semantic equality of packet contents. The indexed sequence X governs the pair-route count; object identities and supports must remain distinguishable. No relation search may silently repair unresolved identity/type/scope coordinates.
A material unresolved coordinate remains OPEN.

#### Pairwise relation layer

For every unordered pair under the current protocol:

```
R_ij = PD(X_i,X_j)
```

and

```
I_2(X)={(i,j):1<=i<j<=n},
R_2(X)=((i,j),R_ij) indexed by I_2(X),
|I_2(X)|=binom(n,2)=n(n-1)/2.
```

The cardinality counts required indexed routes, not distinct semantic outcomes or the number of findings: different routes may yield identical results or no licensed relation. Pair routes are isolated until the required pair analyses finish. Route identity, support and evidence remain attached even when their findings agree.

#### Pair synthesis

```
S_2 = PD({R_ij}).
```

The synthesis searches the relation ledger for shared generators, common
dependencies, bridge objects, asymmetries, conflicts and second-order structure.

#### Independent full-joint route

```
J_n = PD(<X_1,...,X_n>).
```

The joint route remains isolated from same-cycle pair findings until
reconciliation.

#### Typed relation universe

```
Rel_K(X)
=
{<S,r,e>:
 emptyset != S subseteq X,
 r in V_R,
 e licenses r(S)}.
```

Here S is the support of a typed finding, V_R is the admitted relation vocabulary, and e is its evidence. The displayed universe is ideal relative to K; executed routes expose only the findings warranted on their observed basis. A finding may have singleton support even when discovered by a pair or joint route.

Pairwise projection:

```
Rel_2(X)
=
{q in Rel_K(X): |S_q|=2}.
```

Pair-relative candidate residual:

```
Rel_ge3(X)={q in Rel_K(X): |S_q|>=3}.
H_n^candidate=Rel_ge3(X) - Cl_pair(Rel_2(X)).
```

Cl_pair denotes the consequences licensed by the declared pair-composition basis, compared semantically, not by string equality. This is a candidate frontier: absence from an observed pair ledger does not establish absence from its ideal closure. Singleton findings and pair findings outside the observed ledger are not higher-order solely because they are newly observed in the joint route.

For the three-object specialization:

```
Delta_3
=
J_3 - Closure(R_AB union R_AC union R_BC).
```

Subtraction is semantic rather than textual. Delta_3 is a candidate difference; a genuine three-object residual additionally needs a three-member support and warranted non-reducibility under the declared proper-subpackage composition basis. More generally, compare a candidate supported on S against licensed consequences of admitted proper subpackages of S, including relevant singleton and intermediate-arity evidence. A higher-order candidate requires licensed-composition/reducibility challenge and, where applicable, member-removal challenge. An incomplete challenge remains OPEN; joint-only provenance is not an irreducibility proof.

#### Current semantic factorization

The strongest 2026-09-26 basis-relative factorization is:

```
MO_core^2
=
<G_rel^MO,C_rel^MO>.
```

`G_rel^MO` owns configured relation generation over frozen objects, including:
- required isolated pair routes under the current protocol;
- an independent full-joint route;
- triggered intermediate-arity/view expansions.

`C_rel^MO` owns:
- lower-order synthesis;
- pair/joint reconciliation;
- explicit reducibility/accounting challenge;
- higher-order residual typing;
- CONFLICT/OPEN/incomparability preservation.

The former four-role representation

```
<G_pair,G_joint,C_reconcile,J_residual>
```

is reconstructible in those two roles relative to the recovered witness basis.
Global minimality of the two-role factorization remains OPEN.

#### Configured adequacy outside the two-role semantic kernel

```
MO_ConfiguredAdequacy
=
<GeneratorAdequacy,
 RouteIsolation,
 CoverageBasis,
 ConsumptionAdequacy,
 EndToEndTrace,
 DCCState,
 FTW/HF1/HF2 contracts>.
```

These coordinates remain configured obligations when result-sensitive. They are
not erased by the two-role factorization.

#### Reconciliation codomain

Material findings admit typed dispositions including:

```
{CONVERGENT,
 PAIRWISE_ONLY,
 JOINT_ONLY,
 REFINEMENT,
 CONFLICT,
 OPEN}.
```

Residual/reduction states also include:

```
{ZERO_RELATIVE_RESIDUAL,
 EXPLAINED_RESIDUAL,
 HIGHER_ORDER_RESIDUAL,
 CONFLICT,
 OPEN}.
```

#### Gated extensions

The current adaptive relation-search frame can vary:
- ARITY;
- DIRECTION;
- BRIDGE_ORIENTATION;
- HIERARCHY;
- REPRESENTATION;
- ORDER;
- TIME_STATE;
- TRANSFER_NEIGHBORHOOD.

All pairs and the full joint route remain current configured requirements.
Intermediate arity and factorial order expansion are triggered only by material
discriminators.

#### Adaptive state

Let `M_n` contain frozen object packets, typed relation graph, pair/joint/subset
findings, higher-order candidates, search coverage, view provenance, protected
findings, OPEN coordinates and evidence basis.

A verified material successor re-enters only on material semantic delta.

Cycle budget is not convergence. The absence of newly observed findings is relative to the frozen input, actual coverage and the licensed generators. Reentry uses the material semantic signature and is not triggered by an identifier-only or formatting change.

### Recovered historical model: MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26 — Current kernel

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md), “Current kernel”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

The current strongest basis-relative factorization is:

MO_core^2 =
<G_rel^MO,
 C_rel^MO>.

G_rel^MO owns configured relation generation over frozen objects, including the current required pair routes, an independent full-joint route, and triggered intermediate-arity/view expansions.

C_rel^MO owns lower-order synthesis, pair/joint reconciliation, explicit reducibility/accounting challenge, higher-order residual typing, and CONFLICT/OPEN/incomparability preservation.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 1 — Independent pairwise layer

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 1 — Independent pairwise layer”. Predecessor model or evidence; not synthesized or adopted.*

For every unordered pair:

\[
R_{ij}=PD(X_i,X_j).
\]

For three objects:

\[
R_2(X)=\{R_{AB},R_{AC},R_{BC}\}.
\]

Each pair run records:

1. candidate relation;
2. relation type;
3. directionality;
4. exact relata;
5. grounds;
6. dependency path;
7. result sensitivity;
8. confidence/closure state;
9. countertest that would defeat or weaken the relation.

Pair runs are isolated from one another until all are complete.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 2 — Pair-synthesis layer

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 2 — Pair-synthesis layer”. Predecessor model or evidence; not synthesized or adopted.*

After the isolation barrier, synthesize the pair outputs:

\[
S_2=PD(R_{AB},R_{AC},R_{BC}).
\]

Search specifically for second-order patterns, including:

- one object recurring as a common generator;
- one dependency recurring across distinct pairs;
- incompatible roles assigned to the same primitive;
- bridge objects;
- relation-type asymmetries;
- pairwise conflicts;
- patterns visible only across the set of pair outputs.

A second-order finding must cite the pair findings that generate it.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 3 — Joint n-ary layer

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 3 — Joint n-ary layer”. Predecessor model or evidence; not synthesized or adopted.*

Independently analyze the tuple as one structured object:

\[
J_n=PD(\langle X_1,\ldots,X_n\rangle).
\]

For the three-object case:

\[
J_3=PD(\langle A,B,C\rangle).
\]

The joint run specifically searches for relations whose content or effect depends on simultaneous participation of three or more members.

Do not feed Stage 1 or Stage 2 discoveries into this run before completion. This preserves an independent route.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 2 Pairwise relation layer

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “2 Pairwise relation layer”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For every unordered pair

R_ij = PD(X_i,X_j).

R_2(X)={R_ij:1<=i<j<=n}.

|R_2(X)| = binom(n,2)=n(n-1)/2.

Pair branches remain isolated until all required pair analyses are complete.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 3 Pair synthesis

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “3 Pair synthesis”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

S_2 = PD({R_ij}).

S_2 searches the relation set itself for common generators, shared dependencies, bridge objects, asymmetries, conflicts, duplicate manifestations, and other second-order structure.

### Interaction of search views

*Recovery provenance: [transfer-011](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-011). Source qualifications retained; no implementation certification follows.*

Let V be the active family of arity, direction, bridge, hierarchy, representation, order, time, transfer and other admitted views. Treat each v as an object with typed carrier, relation claims, prerequisites, protected behaviour and OPEN coordinates. Apply the relation engine itself to the views: R^V_ij = MO(v_i,v_j); J^V = MO(⟨v_1,…,v_m⟩). Candidate residual H_V = Rel_K(V) − Cl_pair(Rel_2(V)); the earlier projection Δ_V = Find(V) − Cl_view(⋃_{v∈V} Find({v})) remains a distinct useful view. The full construction provides a discovery route for investigating closure rather than assuming it. The subtraction requires a common typed relation space and admitted equivalence/accounting semantics. H_V is a pair-relative candidate difference, not a certificate of irreducibility; apply the support-size and proper-subpackage tests in the relation model before making a higher-order claim. Residual closure and equivalence are OPEN.

### Nondominated candidate improvement

*Recovery provenance: [transfer-013](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-013). Source qualifications retained; no implementation certification follows.*

For variants P, candidate frontier Front^MO_(J,E) = ND_(≼_(J,E))({P : Preserve_J(P) ∧ EvidenceAdmitted(P)}). Distinct tradeoffs in detection, discrimination and search burden may be incomparable without an admitted exchange rate. Retain plural nondominated candidates; global maximality is OPEN. This specializes rather than duplicates the general ceiling-search responsibility.

### Order-sensitive modifiers

*Recovery provenance: [transfer-014](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-014). Source qualifications retained; no implementation certification follows.*

For compatible modifiers a,b and state M, NonComm_J(a,b;M) holds when both compositions are defined and Norm_J((a∘b)(M)) is not equivalent under J to Norm_J((b∘a)(M)), with a material protected difference. A witness licenses targeted order expansion. Bounded absence of a witness is NO_NONCOMMUTATION_WITNESS_UNDER_BASIS, not a commutativity theorem.

### Finite projection algebra and exact relational order

For ordered finite nonempty domains D_i, n >= 3 (the native finite provider admits distinct string labels within each domain), let U = product_i D_i and R ⊆ U be a complete declared extensional relation. The licensed composition is natural join of coordinate projections. Define C_k(R) = {x in U : π_S(x) in π_S(R) for all S ⊆ [n] with |S| = k}. Then R ⊆ C_(k+1)(R) ⊆ C_k(R), C_n(R) = R, and E_k = C_k(R) \ R. Define r(R) = min{k in [1,n] : C_k(R) = R}. This is the least maximum projection scope size, not causal order or minimum number of factors.

For each forbidden x in U \ R, define M(x,y) = {i : x_i != y_i} for y in R. Let h(x) be the least size of a nonempty hitting set for the family {M(x,y) : y in R}. Then

r(R) = max({1} ∪ {h(x) : x in U \ R}).

This rank is relative to the declared domains and natural-join algebra; empty and universal relations have rank one under the nonempty-scope convention.

### Evidence-backed semantic support algebra

Let X be the frozen object set. A finite admitted ledger contains explicit signed literals (atom, polarity), facts with nonempty source-span evidence, and rules p_1,...,p_m -> q with m >= 1 and nonempty source-span evidence. Each ledger entry e has object support S(e) equal to the set of its cited source identities. A fact derives its literal with support S(e). A rule derives q with support S(e) ∪ S_1 ∪ ... ∪ S_m whenever each premise has a proof with support S_i. Positive and negative literals are distinct; opposite polarities produce a reported conflict, not unrestricted inference or negation by absence.

For any literal p, M(p) = min_⊆{S ⊆ X : S derives p under the admitted ledger}, with min_⊆ denoting all inclusion-minimal supports. Retain one replayable witness per minimal support, preserving incomparable support alternatives. Pair routes admit only entries with evidence support inside the respective pair; pair synthesis closes over pair proofs and rules admitted by at least one required pair. The independent joint route closes over the full ledger. A joint literal/support finding is pairwise recoverable when the lower-order ledger derives the same literal with a subset of that support. A higher-order residual requires completed joint and lower-order closures and at least three supporting objects; otherwise retain OPEN_REDUCIBILITY. Conflicting polarities remain CONFLICT. A proof's source spans establish provenance, not the truth of the host's interpretation or validity of the admitted rule.

These are two bounded realizations of the recovered generation/composition roles, not new universal kernel coordinates.

## 6. Mathematical justification

Generation owns isolated pair, full-joint and triggered views; composition owns synthesis, reconciliation, reduction/accounting and residual typing. Global minimality of this factorization is OPEN. Configured adequacy (generator quality, isolation, coverage, consumption, trace, consequence closure and wrapper/recurrence) is not erased by factorization.

Reducibility requires a licensed composition witness; global minimality and universal all-pairs necessity remain OPEN.

### Recovered source passage: Round 3 — Residual judgment

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Round 3 — Residual judgment”. Historical model; not reconciled or adopted by this recovery pass.*

Higher-order residual asks whether a joint relation is reconstructible from admitted lower-order relations under an explicit composition/accounting rule.

Typed reconciliation already must return:
CONVERGENT,
PAIRWISE_ONLY,
JOINT_ONLY,
REFINEMENT,
CONFLICT,
OPEN
and evaluate reducibility/composition where a higher-order claim is made.

Therefore J_residual can be represented as a required judgment mode of C_reconcile:

C_rel =
TypedReconcile +
ReducibilityChallenge.

Ablating reducibility challenge from C_rel destroys the ability to distinguish genuinely higher-order structure from unreconstructed lower-order structure.

But preserving that judgment inside C_rel preserves the protected behavior.

Disposition:
J_residual is load-bearing behavior but not a separate kernel factor.

Material delta: YES.

<a id="round-4-coverage"></a>

### Recovered source passage: Round 5 — Gated modifier tests

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Round 5 — Gated modifier tests”. Historical model; not reconciled or adopted by this recovery pass.*

Direction,
bridge orientation,
hierarchy,
order,
representation,
time/state,
transfer neighborhood
are higher-order modifiers/search views selected when result-sensitive.

They enrich G_rel inputs or C_rel challenge modes.

No evidence requires them as universal kernel coordinates.

Material delta: ZERO.

### Recovered source passage: Ablation

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Ablation”. Historical model; not reconciled or adopted by this recovery pass.*

Remove G_rel pair route:
cannot establish lower-order relation basis or pair closure.

Remove G_rel joint route:
cannot discover joint-only structure independently.

Remove route isolation:
pair findings can contaminate the purported independent joint witness.

Remove C_rel synthesis/reconciliation:
cannot compare lower-order and joint structure.

Remove C_rel reducibility challenge:
JOINT_ONLY becomes observational difference rather than justified higher-order residual.

All protected behavior therefore survives the two-role compression provided these internal obligations remain explicit.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 4 — Irreducibility test

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 4 — Irreducibility test”. Predecessor model or evidence; not synthesized or adopted.*

For each candidate higher-order finding \(h\in J_n\), test whether it is recoverable from lower-arity findings plus licensed composition rules.

For three objects define:

\[
\Delta_3
=
J_3-
\operatorname{Closure}(R_{AB}\cup R_{AC}\cup R_{BC}).
\]

The subtraction is semantic, not textual.

Classify each joint finding:

- PAIRWISE_RECOVERABLE
- HIGHER_ORDER_CANDIDATE
- OPEN_REDUCIBILITY
- DUPLICATE
- CONFLICT

A HIGHER_ORDER_CANDIDATE must pass a member-removal test: removing at least one required member destroys or materially changes the finding, and no licensed pairwise composition reconstructs it.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage G — counterfactual and rival challenge

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage G — counterfactual and rival challenge”. Predecessor model or evidence; not synthesized or adopted.*

For material relation candidates, use applicable tests:
- remove member;
- replace member with typed rival;
- merge/split object or relation;
- reverse direction;
- change admissible representation;
- weaken bridge premise;
- change level assignment.

Preserve incomparable surviving reconstructions rather than forcing one relation graph.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — By-products

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “By-products”. Predecessor model or evidence; not synthesized or adopted.*

- Zero-yield views remain recorded because they constrain where additional search is
  unlikely to help under the frozen basis.
- A relation can be discovery-view-sensitive while terminally recoverable from another
  view; provenance records both facts.
- The connector now treats relation discovery as adaptive typed graph search rather than
  a fixed sequence of pairwise comparisons.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 13 Counterfactual/rival challenge

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “13 Counterfactual/rival challenge”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Material relation candidates can be challenged by
member removal,
typed replacement,
merge/split,
direction reversal,
representation change,
bridge weakening,
level reassignment.

Incomparable surviving relation graphs are preserved.

### Basis-relative minimality challenge

*Recovery provenance: [transfer-012](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-012). Source qualifications retained; no implementation certification follows.*

For the historical coordinate set C={F,P,S,J,R,Q} (freeze, pairwise, pair synthesis, joint, reducibility, reconcile), write C_{−c}=C∖{c}. Let Φ_J(C;B) be the protected observable signature on test basis B: licensed pair and n-ary discovery, residual/reducibility discrimination, conflict/no-relation/OPEN preservation, independent-route reconciliation, authority and provenance. A candidate Minimal_B(C) iff ∀c∈C, Φ_J(C_{−c};B) is not equivalent under J to Φ_J(C;B). This tests removal of a coordinate, not unique global minimality. Pair synthesis may be reconstructed from the isolated pair ledger by reconciliation; freeze may be an admissible-input contract rather than an intrinsic engine operation. Both are explicit rival factorizations to test against the existing two-role candidate.

### Projection and support-algebra justification

A forbidden x is excluded from C_k(R) iff some size-k coordinate scope distinguishes it from every allowed y, iff h(x) <= k: extend a smaller excluding scope without losing exclusion. Exact reconstruction thus holds iff every forbidden tuple is excluded. This proves the rank characterization above. Even parity on n binary coordinates has full proper projections and rank n; one forbidden tuple with h(x)=n establishes the lower bound matching the universal upper bound. For binary equality x_i=x_j, all pair projections other than (i,j) are full products. Omitting that pair from a fixed pair-only projection basis yields U instead of R. Thus each fixed pair can be essential in the worst case within this finite algebra. This is not a universal all-pairs necessity theorem for semantic discovery.

For the signed rule ledger, support union is monotone under inclusion. A dominated premise support can be replaced by its smaller support without increasing any derived support. Consequently maintaining support antichains preserves all inclusion-minimal derivable supports at a completed fixed point. The finite literal and object sets bound the support universe; termination of an unbudgeted saturation follows from finite strict improvement of the upward closure of each antichain. Proof replay independently checks the conclusion against the named admitted facts and rules. The result is a theorem about the admitted finite ledger, not a theorem of general semantic truth.

Source relationship: the [historical canonical mathematics, §§5, 10, 14, 15, 22](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md) and [basis-relative factorization](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md) motivate explicit composition, reducibility, gated intermediate-arity search and protected route independence. The finite rank and support derivations are additions relative to inspected sources. Historical priority outside the inspected basis remains OPEN; no historical source retirement follows.

## 7. Algorithms and complexity

1. Freeze and validate all objects and identify unresolved coordinates.
2. Execute an independent full-joint route, isolated from same-cycle pair results.
3. Execute every currently required unordered pair independently, with route-isolation evidence.
4. Synthesize lower-order findings: shared generators, bridge objects, common dependencies, asymmetry, conflicts and second-order relations.
5. Challenge each joint finding for reducibility to lower-order evidence under licensed composition; assign typed residual states.
6. Trigger additional views only where a material discriminator warrants them: intermediate arity, direction, bridge orientation, hierarchy, representation, order, time/state or transfer neighbourhood.

Required unordered pair count is n(n-1)/2; this is a route-count bound, not a time bound for the provider. Full execution complexity depends on provider costs and triggered views.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 0 — Freeze and type

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 0 — Freeze and type”. Predecessor model or evidence; not synthesized or adopted.*

Construct semantic packets for all objects independently.

Do not begin connection search until result-sensitive ambiguities are either resolved or marked OPEN.

Output:

\[
F(X)=\{F(X_1),\ldots,F(X_n)\}.
\]

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 5 — Reconciliation

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 5 — Reconciliation”. Predecessor model or evidence; not synthesized or adopted.*

Compare the pairwise-synthesis route with the joint route:

\[
Q=PD(S_2,J_n).
\]

For every material finding classify:

- CONVERGENT
- PAIRWISE_ONLY
- JOINT_ONLY
- REFINEMENT
- CONFLICT
- OPEN

Then ask:

1. What does pairwise decomposition expose that the joint run misses?
2. What does the joint run expose that pairwise decomposition cannot recover?
3. Do the routes disagree because of object typing, scope, admissibility, representation, or a genuine substantive conflict?
4. Does either route silently rely on an unlicensed bridge?

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage 6 — Order-sensitivity gate

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage 6 — Order-sensitivity gate”. Predecessor model or evidence; not synthesized or adopted.*

Do not automatically run all \(n!\) permutations.

First test whether admission or analysis order can change:

- admissible search space;
- available primitives;
- dependency activation;
- interpretation;
- result class;
- permitted action.

If no material order sensitivity is demonstrated, record ORDER_INVARIANT_RELATIVE_TO_TEST and stop.

If triggered, run only discriminating sequences first. Expand toward the full permutation set only while incremental yield remains material.

For a sequence \(\pi\), record:

\[
O_\pi=PD(X_{\pi(1)}\rightarrow\cdots\rightarrow X_{\pi(n)}).
\]

Compare normalized results across sequences rather than raw wording.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Generalization

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Generalization”. Predecessor model or evidence; not synthesized or adopted.*

For \(n>3\), the minimum implementation retains:

1. all pairwise runs;
2. pair synthesis;
3. one full joint run;
4. arity/reducibility testing;
5. reconciliation;
6. gated order testing.

Higher-order subset runs of size \(3,\ldots,n-1\) are added only when the irreducibility or reconciliation stages identify a discriminating need. This prevents combinatorial explosion while retaining a path to diagnose intermediate-arity structure.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage A — semantic-delta preflight

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage A — semantic-delta preflight”. Predecessor model or evidence; not synthesized or adopted.*

Before each relation-search cycle, freeze the current object/relation state and identify
load-bearing primitives introduced since the prior baseline. Newly introduced primitives
that can change relation typing, admissibility, reducibility, or closure must be typed or
preserved OPEN before they become premises in the next cycle.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage C — multidirectional relation sweep

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage C — multidirectional relation sweep”. Predecessor model or evidence; not synthesized or adopted.*

For each candidate directional relation, test both orientations independently.

Record:
- source and target;
- relation type;
- reverse relation status;
- asymmetry grounds;
- bridge/dependency path;
- countertest;
- OPEN coordinates.

Do not infer a reverse relation merely because the forward relation is licensed.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage D — forward/backward bridge sweep

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage D — forward/backward bridge sweep”. Predecessor model or evidence; not synthesized or adopted.*

Forward route:
object/result -> consequences -> dependent objects/relations -> candidate joint effects.

Backward route:
candidate joint effect -> necessary support/bridge premises -> contributing
objects/relations -> source basis.

Reconcile the two routes. Classify:
- BIDIRECTIONALLY_RECOVERED;
- FORWARD_ONLY;
- BACKWARD_ONLY;
- REFINEMENT;
- CONFLICT;
- OPEN.

Forward-only or backward-only findings trigger a hidden-bridge, scope, representation, or
evidence check before promotion.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage E — hierarchical up/down sweep

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage E — hierarchical up/down sweep”. Predecessor model or evidence; not synthesized or adopted.*

Declare the levels relevant to the frozen task. Candidate levels include component,
object, pair/interface, cluster/subsystem, whole tuple/system, and cross-layer relation.

Bottom-up:
members -> local relations -> composed structure -> whole-system candidate.

Top-down:
whole-system candidate -> required substructures/interfaces -> member-level constraints.

Test whether:
- local relations compose;
- global structure decomposes;
- a relation changes type across levels;
- an interface relation is mistaken for a member property;
- a whole-system property is falsely attributed to every member.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage F — targeted intermediate-arity search

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage F — targeted intermediate-arity search”. Predecessor model or evidence; not synthesized or adopted.*

All pairs and the full joint route remain mandatory.

Run subsets of arity 3..n-1 only when a discriminating trigger exists, including:
- a joint finding fails pairwise reduction;
- member removal localizes a smaller necessary subset;
- pair synthesis predicts a cluster;
- hierarchical analysis exposes a subsystem;
- forward/backward reconciliation identifies a missing bridge set;
- order sensitivity is localized to a subset.

This preserves higher-order discovery without routine combinatorial explosion.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 8 Forward/backward bridge search

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “8 Forward/backward bridge search”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Forward:
object/result -> consequences -> dependent relations -> candidate joint effects.

Backward:
candidate joint effect -> required support/bridge premises -> contributing objects/relations.

Reconciliation statuses include BIDIRECTIONALLY_RECOVERED, FORWARD_ONLY, BACKWARD_ONLY, REFINEMENT, CONFLICT, OPEN.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 10 Intermediate arity

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “10 Intermediate arity”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

All pairs and the full joint route are mandatory.

Subsets S with

3 <= |S| < n

are searched only after a discriminating trigger such as failed pairwise reduction, member-removal localization, cluster prediction, hierarchical subsystem discovery, missing bridge set, or localized order sensitivity.

The connector therefore does not automatically execute all 2^n-1 nonempty subsets.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 11 Order

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “11 Order”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For permutation pi,

O_pi = PD(X_pi(1) -> ... -> X_pi(n)).

Potential full expansion has n! orders.

V0.2 gates factorial expansion behind demonstrated material order sensitivity.

Validation established the distinction

discovery-order sensitivity != normalized-result order sensitivity.

### Search-action selection without unsupported expectations

*Recovery provenance: [transfer-013-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-013-b). Source qualifications retained; no implementation certification follows.*

For an admissible action a at state M_t, use typed D_J(a|M_t) = (live unresolved coordinates addressed, rival hypotheses separated, uncovered view/arity cells reached, support/minimality tests enabled, closure obligations discharged, known burden class). Compare nondominated actions under a declared order that treats burden in the appropriate direction; do not manufacture probabilities or scalar expected gain. Expected utility is an alternative only with an admitted probability/utility model. This is a derived candidate decision rule; computational search bounds remain to be qualified.

### Bounded adaptive algorithms

The projection hierarchy enumerates levels and records exact residual counts and witnesses. The adaptive rank algorithm instead uses deterministic hitting-set decisions, branching on an unhit mismatch set: every successful extension must select at least one of its members. Maintain proved lower and upper bounds; an exhaustive negative decision increases the lower bound, whereas interrupted search leaves it unchanged. Reaching the universal upper bound n certifies exact rank without scanning remaining forbidden tuples; otherwise exactness requires checking all forbidden tuples. Budget exhaustion retains OPEN with certified bounds. General worst-case complexity remains exponential.

The semantic provider saturates finite signed Horn rules using minimal-support antichains, records entry IDs and source-span coordinates plus source snapshot digests, and replays proofs against the admitted entries. Budget exhaustion preserves sound partial proofs but does not establish absence or minimality relative to the complete ledger. No universal efficiency guarantee follows; an antichain itself can be exponentially large. The work counters for the projection and rule algorithms count different abstract operations and are not elapsed-time or global-memory bounds.

## 8. Execution architecture

7. Reconcile the routes into typed findings and preserve conflict, incomparability and OPEN. Feed material discoveries to appropriate consequence/reentry owners.
8. Reenter only on material semantic delta under the applicable configured contract; finite budget or zero yield is not proof of convergence/completeness.

Configured Take-5 identity is N/W/G/P/L with D36_C (six scopes × six mode faces), FULL_CONFIGURED_HF2_V1, HF002, required wrapper, closure and reentry. Native arity/direction/view geometry remains distinct from configured coverage; universal all-pairs necessity is an unresolved theorem, but complete unordered pair coverage remains a current protocol requirement.

### Recovered source passage: Round 4 — Coverage

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Round 4 — Coverage”. Historical model; not reconciled or adopted by this recovery pass.*

Flat pair enumeration, sparse/adaptive pair basis, intermediate arity, order expansion and view expansion concern the search/coverage policy over G_rel.

They do not create a new semantic kernel role.

Current protocol still protects all unordered pairs plus full joint route because sparse omission preservation has not been proved.

Disposition:
COVERAGE = CONFIGURED SEARCH OBLIGATION.
Universal all-pairs necessity remains OPEN.

Material delta: ZERO after typing.

<a id="round-5-gated-modifier-tests"></a>

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage B — multi-view search frame

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage B — multi-view search frame”. Predecessor model or evidence; not synthesized or adopted.*

The connector searches across distinct axes. These axes are not aliases.

1. ARITY: pairwise, intermediate subset when triggered, full joint.
2. DIRECTION: Xi -> Xj and Xj -> Xi for directional relation types.
3. BRIDGE ORIENTATION: forward consequence search and backward support/dependency search.
4. HIERARCHY: bottom-up composition and top-down decomposition across declared levels.
5. REPRESENTATION: current representation plus discriminating rival/counterfactual views.
6. ORDER: discriminating sequence contrasts; factorial expansion only when triggered.
7. TIME/STATE: recursive analysis over verified successor relation states.
8. TRANSFER NEIGHBORHOOD: bounded inbound/outbound target discovery when TransferCore is selected.

A finding receives a view-provenance record identifying which axes exposed it and which
independent views recovered or challenged it.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage H — adaptive successor-state cycle

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage H — adaptive successor-state cycle”. Predecessor model or evidence; not synthesized or adopted.*

Let M_n contain:
- frozen object packets;
- typed relation graph;
- pair/joint/subset findings;
- higher-order candidates;
- search coverage;
- view provenance;
- protected findings;
- OPEN coordinates;
- evidence basis.

After reconciliation and independent challenge:

SUCCESS:
verified material relation-state successor
-> SuccessSignature
-> freeze M_n+1
-> semantic-delta gate
-> recompute live relation frontier and useful search views
-> reselect capabilities
-> continue only on material delta.

FAILURE/OPEN:
failed material candidate
-> FailureSignature
-> update relation-search state
-> invalidate same-basis failed route where appropriate
-> recompute frontier/jobs
-> reselect another view/capability, acquire evidence, escalate, or preserve OPEN.

Cycle budget does not establish convergence.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 15 Adaptive recursive state

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “15 Adaptive recursive state”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Let M_n contain frozen object packets, typed relation graph, pair/joint/subset findings, higher-order candidates, search coverage, view provenance, protected findings, OPEN coordinates, and evidence basis.

Verified material success:

M_n -> SuccessSignature -> freeze M_(n+1) -> semantic-delta gate -> recompute frontier/views -> reselect.

Material failure/OPEN:

M_n -> FailureSignature -> update search state -> invalidate same-basis failed route where licensed -> recompute/reselect/acquire/escalate/preserve OPEN.

Cycle budget != convergence.

Reentry requires a material delta.

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

The provider owns domain-specific relation generation, isolated routes and reconciliation evidence. Architect's cycle helper is reused conditionally; PD is a conceptual mathematical relationship, not a current runtime import. See the Knowledge Web and §10.

### Recovered foundation: MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24 — 16 RTC interaction

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/MULTI_OBJECT_V2_CANONICAL_MATHEMATICS_001_2026-09-24.md), section “16 RTC interaction”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

RTC v2 acts on a verified connector state and searches same-task strict-strength successors with preservation.

It does not replace relation discovery and cannot turn finite search exhaustion into global completeness.

### Collective ownership and optional composition

Own relation and higher-order interaction discovery/reconciliation across distinct admitted objects. Architect owns organization-specific assessment of a system; PD owns result-equivalence and distinguishing support. Accept admissible relation evidence directly. The conditional cycle-helper import is code reuse, not a requirement to invoke Architect's semantic analysis; its necessity and Core eligibility remain subject to the shared-contract admission rule. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

Local implementation: [Tools/multiobject.py](../../Tools/multiobject.py); local tests: [Tests/test_multiobject.py](../../Tests/test_multiobject.py); uses the Python standard library and local Architect cycle detection where required.

Entry point: `run_multiobject(objects, provider, previous_signature=None)`. Provider protocol: joint, pair, synthesize_pairs, challenge_reducibility, triggered_views, analyze_view, reconcile. Provider outputs carry actual route identity, support, findings, status and isolation evidence. FrozenObject and MultiObjectResult are the local typed records.

`run_multiobject` realizes native orchestration; `MultiObjectProvider` and `DeclaredReferenceProvider` represent the provider interface and a bounded declared-reference realization, not arbitrary semantic discovery.

### Bounded native provider additions

- `analyze_projection_hierarchy(domains, allowed, *, max_universe=100_000, max_work=2_000_000)` computes projection levels, residual counts and witnesses. `analyze_adaptive_projection_rank` with the same arguments returns exact rank or OPEN with proved bounds, a witness, forbidden-tuple accounting and a blocker.
- `FiniteRelationProvider(objects, domains, allowed, *, complete, source_evidence, max_universe=100_000, max_work=2_000_000)` implements the existing seven-method provider interface for complete declared tables. It computes isolated pairs and full-joint routes, synthesizes pair projections without consuming the full rows, compares exact cardinalities, and gates adaptive rank expansion on a material discriminator.
- `EvidenceRuleProvider(objects, sources, facts, rules, *, complete, max_work=200_000)` implements the same interface. `SemanticSource`, `SemanticSpan`, `SemanticLiteral`, `SemanticFact`, and `SemanticRule` carry the admitted ledger. Exact spans must match frozen source text; proof replay is available via `verify_finding`. All required pair routes and the independently computed joint route remain mandatory; route isolation here is dataflow separation over the same admitted evidence, not independent empirical generation. Pair synthesis uses pair proofs plus lower-order rules, not joint findings. Incomplete ledgers or exhausted budgets preserve OPEN; signed conflicts are retained. Host interpretation, rule validity and completeness attestation remain explicit external inputs.

The existing `DeclaredReferenceProvider`, entry point and other interfaces are preserved. No new package dependency or Core/ICC runtime change is introduced. These bounded realizations do not independently generate unrestricted natural-language discoveries or qualify the full historical configured wrapper.

### Recovered historical model: MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26 — Report output and runtime distinction

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md), “Report output and runtime distinction”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

The [operating connector reporting contract](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md#discovery-reporting-and-provenance-contract) now distinguishes project learning, established proof/test state, identified predecessor mathematics, original residual contribution and actual execution provenance. This is the report **semantic requirement**, not a verified native report-generator implementation. Within the 2026-09-26 snapshot, `Runtime: OPEN` forbade describing a semantic analysis or report from that stage as a completed native `CURRENT_FULL` Multi-Object execution without its own execution receipt. Later native execution still requires case-specific receipts and an admitted domain provider.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Multi-Object/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_same_id_different_claim_and_low_arity_residual_are_open` | OPEN — Same-ID claim conflict and low arity are retained as unresolved; semantic provider admission remains open. |
| Multi-Object/I02 | [§5](#5-mathematical-model) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_all_three_node_reference_graphs` | OPEN — Finite declared graph evaluation has exhaustive three-node cases; general multi-object inference remains open. |
| Multi-Object/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_same_id_different_claim_and_low_arity_residual_are_open` | OPEN — Unresolved route and claim differences are retained; independent joint/pair provider adequacy remains open. |
| Multi-Object/I04 | [§11](#11-verification-and-evidence) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_all_three_node_reference_graphs` | OPEN — Finite graph coverage is witnessed; unenumerated objects and higher-order semantic relations remain open. |
| Multi-Object/F01 | [§4](#4-mathematical-foundations) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_same_id_different_claim_and_low_arity_residual_are_open` | OPEN — Bounded object and residual distinctions are exercised; reconcile the general mathematical carrier. |
| Multi-Object/F02 | [§5](#5-mathematical-model) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_all_three_node_reference_graphs` | OPEN — Finite declared-reference relation tested; higher-order interaction semantics require separate evidence. |
| Multi-Object/F03 | [§6](#6-mathematical-justification) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_all_three_node_reference_graphs` | OPEN — Exhaustive finite test is not a general proof; reconcile derivation and counterexamples. |
| Multi-Object/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/multiobject.py`: `run_multiobject, DeclaredReferenceProvider` | `Tests/test_multiobject.py`: `test_same_id_different_claim_and_low_arity_residual_are_open` | OPEN — Low arity and conflict limits witnessed; larger frames and provider generalization remain open. |

## 11. Verification and evidence

**Bounded execution receipt (CPython 3.13.5).** The existing import test and cross-tool execution passed. The declared-reference provider processed ten actual Python modules, 45 unordered pair routes and two joint reference findings, both reconstructed from pair facts. Smaller subsets were also exercised. This is declared-reference scope, not a general relation provider. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt.

Original Take-5 blob: `42cb7658dd1b3f48b2d0331bd41184b759c3bd18`. Candidate native orchestration port; initial entry-point availability check is not a full execution certificate. Required qualification includes invalid objects, missing provider, route isolation failures, full pair counts, joint-only vs explained residuals, conflict preservation, adaptive views, recurrence and actual domain provider evidence. Full configured wrapper and real-task qualification remain OPEN. No code or tests changed.

### Cumulative bounded verification receipt

Original portable baseline v1.12: 187 passed methods. Cumulative improvement: 205/205 passed in ordinary local Python, no failures or errors, including all earlier regressions. Tests in `Tests/test_multiobject.py` exercise 256 binary ternary relations, 160 seeded larger/mixed-domain comparisons, parity and pair-basis omission witnesses, budget exhaustion, independent route orchestration and recurrence; 100 generated signed rule ledgers are compared against an independent exhaustive subset oracle, with conflict/no-explosion, incomplete-search, incomparable-support, proof-replay and malformed-evidence tests. The bounded execution also used admitted source evidence from GOAL, Architect and ICC; native proof replay passed. Actual native GOAL, Architect static analysis, Multi-Object, Show Me the Math, Raise the Ceiling and regression results were consumed by ICC, returning COMPLETE_RELATIVE for the declared verification job only. Updated tested blobs: `Tools/multiobject.py` 369c79eb75184a67bf4ba41e8e78fb62af69c184; `Tests/test_multiobject.py` 696efcfd59058791543f186f92096c59b9b7975f. The prior source and profile-obligation rows remain as qualified historical evidence; full profile obligations are not promoted from these tests.

### Recovered predecessor material: MULTI_OBJECT_CONNECTOR_PROTOCOL — Stage J — verification and closure

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/MULTI_OBJECT_CONNECTOR_PROTOCOL.md), “Stage J — verification and closure”. Predecessor model or evidence; not synthesized or adopted.*

Run an independent hostile/A16-style verification on material synthesized findings.

Terminal statuses:
- BASIS_RELATIVE_RELATION_CLOSURE;
- OPEN;
- EXTERNAL_BLOCK;
- INCOMPARABLE_RELATION_GRAPHS;
- ESCALATE_HF001;
- TRANSFER_HANDOFF;
- BUDGET_EXHAUSTED_WITH_LIVE_FRONTIER.

BASIS_RELATIVE_RELATION_CLOSURE is relative to the declared object packets, semantic
basis, relation vocabulary, views, capability/generator basis, evidence, and search
bounds. It is not global relation completeness.

### Historical strict-gain disposition

*Recovery provenance: [transfer-008](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-008). Source qualifications retained; no implementation certification follows.*

The four-role to two-role candidate received STRICT GAIN CANDIDATE PASS relative to its historical semantic witness basis, on reduced representational redundancy, cleaner semantic versus configured search separation, and preservation of the tested protected behaviours. This is complementary to the existing ProofCore evidence in §2, not a global minimality, holdout or runtime certificate.

### Finding identity and arity qualification

A finding ID can recur across independent route ledgers only as a consistent declared claim: equal support membership, relation type and grounds. Independent evidence may differ. If the same ID denotes different claims, one reconciliation row cannot cover both; the native operation preserves the ledgers and returns OPEN with the conflicting ID. This is a conservative identity check, not a general semantic equivalence decision. A HIGHER_ORDER_RESIDUAL judgment requires at least three supporting objects; insufficient arity returns OPEN before reconciliation. Arity alone cannot establish irreducibility. Both negative controls previously permitted CLOSED_RELATIVE and are now blocked. All 512 directed three-node graphs (including self-links) were independently enumerated; the declared-reference provider preserved every direct edge, executed all three pair routes and reconstructed every joint finding. This qualifies the finite reference algebra, not arbitrary semantic generation or provider authority.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### New bounded capability limits

The projection provider assumes a complete declared relation and explicit finite domains. The semantic provider verifies derivability in a supplied signed rule ledger, not autonomous semantic extraction, the correctness of admitted interpretations, causal inference or independent generator adequacy. Both require qualified external evidence and explicit closure boundaries. Full general semantic provider qualification, global mathematical minimality, future-domain holdout, configured execution and fresh-conversation distribution remain OPEN. No claim of historical equivalence or global completeness follows.

### Established scope and current limitations

Provider adequacy, full coverage and configured qualification remain OPEN; finite zero yield is not completeness.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

### Recovered source passage: Remaining OPEN

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Remaining OPEN”. Historical model; not reconciled or adopted by this recovery pass.*

- empirical/holdout test of the two-role representation against existing validation cases;
- universal necessity of all-pairs enumeration;
- generator-family adequacy;
- minimality of G_rel/C_rel decomposition;
- runtime implementation/current binding.

### Recovered Take-2 model: 9. Portability and external boundary

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “9. Portability and external boundary”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Still OPEN:
- global minimality of `MO_core^2`;
- universal necessity/sufficiency of complete pair enumeration;
- complete relation-generator-family adequacy;
- future-domain independent holdout;
- arbitrary unstructured-object semantic packet generation;
- self-contained domain relation generation without a supplied provider;
- universal external-host interception.

These OPEN coordinates remain visible and cannot be promoted by a runtime pass.

### Recovered Take-5 model: 9. Portability and external boundary

*Source: [MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md), original section “9. Portability and external boundary”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Identical substantive historical section is maintained once at [Take-2 parallel source](#recovered-take-2-model-9-portability-and-external-boundary); this heading and independent provenance remain for traceability.

### Recovered historical model: MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26 — OPEN

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md), “OPEN”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

- global minimality of the two-role factorization;
- universal necessity/sufficiency of complete pair enumeration;
- complete generator-family adequacy;
- generic runtime realization;
- future-domain independent holdout.

<a id="recovered-order-and-trajectory-comparisons"></a>

### Recovered order and trajectory comparisons

For order-sensitivity, hold target, repertoire and initial evidence fixed and compare attributed reconciled deltas under distinct admitted application orders π and ρ. Non-equivalent resulting deltas witness order sensitivity on that basis; equal sampled outputs do not prove universal commutation. Separate this conditional perturbation test from mandatory exhaustive permutation search. For trajectories T1,…,Tk from a common pinned ancestor, compare result-sensitive observations and classify supported relations as convergence, refinement, incomparability, conflict or representation variants. Require evidence for each relation; do not identify convergence with literal identity or treat absence of a comparable ordering as contradiction. Reconcile may consume the supported comparison without owning the relation discovery. The current order-interaction model supplies the general home; these are specific comparison recipes, not a separate tool.

Historical research provenance: [capability 9](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-9), [capability 13](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-13). The source excerpts preserve the original distinctions and exact source locations. These are bounded research refinements, not claims of implementation or complete qualification.

## 13. Sources and provenance

- [Take-5 MultiObject native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/multiobject.py)
- [Take-5 FullMath 001](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md)
- [Take-5 tool package](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/multiobject/README.md)
- [Reaserch semantic state](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md) and [basis-relative factorization](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md)
- [Take-5 residual research](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MULTIOBJECT_MIDDLE_ALGEBRA_RESIDUAL_ATTACK_003.md)

This specification is the intended Personal-Tools design, not an assertion of completed migration. Original proofs, independent research, historical evidence and source authority remain intact.

## Optional application: related visual families

When a job involves multiple sibling symbols, models, answer explanations or alternate views, recover their common concept role, distinct identities, relations, shared frame and intended invariants before optimizing objects independently. Compare the family as a whole: shared visual vocabulary may encode membership, whereas differences in geometry, motion or interaction may encode the intended distinctions. Do not impose symmetry on asymmetric concepts, or infer different concepts from different colors alone. Use Pedagogy's [visual-distinction review](Pedagogy%20Specification.md#learning-journeys-and-visual-distinctions-v110) for declared channel comparisons; Multi-Object owns the relational structure, not perceptual evidence. Consider both leaf-to-parent synthesis and parent-to-leaf differentiation. This is optional application guidance, not a new mandatory operation.
