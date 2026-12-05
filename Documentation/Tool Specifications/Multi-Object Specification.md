# Multi-Object Specification

Version: 2.2 | Status: greenfield design specification; implementation qualification OPEN. Existing native code is a reference candidate, not a prescribed solution.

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

Discover and test relationships and interactions among at least three distinct objects that isolated analysis cannot guarantee. Recover pairwise, shared, asymmetric, bridging, higher-order, conflicting and emergent structure; distinguish relations explained by lower-order composition from genuinely joint findings. Preserve frozen object identity, independent evidence routes, reducibility challenge and typed uncertainty.

The tool does not merely compare documents in sequence, equate textual novelty with emergent relations, modify source objects, or assume all relations are discovered by a finite run. Domain-specific relation generation is an explicit semantic provider responsibility.

## 2. Success conditions and invariants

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

## 4. Mathematical foundations

Frozen objects, relation vocabulary, admissible evidence, arity and composition basis govern the relation universe. PD is a licensed relation-discovery primitive in the mathematical model, not a claim of a native PD import. See §§3 and 5.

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

## 7. Algorithms and complexity

1. Freeze and validate all objects and identify unresolved coordinates.
2. Execute an independent full-joint route, isolated from same-cycle pair results.
3. Execute every currently required unordered pair independently, with route-isolation evidence.
4. Synthesize lower-order findings: shared generators, bridge objects, common dependencies, asymmetry, conflicts and second-order relations.
5. Challenge each joint finding for reducibility to lower-order evidence under licensed composition; assign typed residual states.
6. Trigger additional views only where a material discriminator warrants them: intermediate arity, direction, bridge orientation, hierarchy, representation, order, time/state or transfer neighbourhood.

Required unordered pair count is n(n-1)/2; this is a route-count bound, not a time bound for the provider. Full execution complexity depends on provider costs and triggered views.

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

## 9. Composition and dependencies

The provider owns domain-specific relation generation, isolated routes and reconciliation evidence. Architect's cycle helper is reused conditionally; PD is a conceptual mathematical relationship, not a current runtime import. See the Knowledge Web and §10.

## 10. Implementation correspondence

Local implementation: [Tools/multiobject.py](../../Tools/multiobject.py); local tests: [Tests/test_multiobject.py](../../Tests/test_multiobject.py); uses the Python standard library and local Architect cycle detection where required.

Entry point: `run_multiobject(objects, provider, previous_signature=None)`. Provider protocol: joint, pair, synthesize_pairs, challenge_reducibility, triggered_views, analyze_view, reconcile. Provider outputs carry actual route identity, support, findings, status and isolation evidence. FrozenObject and MultiObjectResult are the local typed records.

`run_multiobject` realizes native orchestration; `MultiObjectProvider` and `DeclaredReferenceProvider` represent the provider interface and a bounded declared-reference realization, not arbitrary semantic discovery.

## 11. Verification and evidence

Original Take-5 blob: `42cb7658dd1b3f48b2d0331bd41184b759c3bd18`. Candidate native orchestration port; initial entry-point availability check is not a full execution certificate. Required qualification includes invalid objects, missing provider, route isolation failures, full pair counts, joint-only vs explained residuals, conflict preservation, adaptive views, recurrence and actual domain provider evidence. Full configured wrapper and real-task qualification remain OPEN. No code or tests changed.

## 12. Alternatives and open questions

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

### Recovered source passage: Remaining OPEN

*Source: [MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md), original section “Remaining OPEN”. Historical model; not reconciled or adopted by this recovery pass.*

- empirical/holdout test of the two-role representation against existing validation cases;
- universal necessity of all-pairs enumeration;
- generator-family adequacy;
- minimality of G_rel/C_rel decomposition;
- runtime implementation/current binding.

## 13. Sources and provenance

- [Take-5 MultiObject native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/multiobject.py)
- [Take-5 FullMath 001](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md)
- [Take-5 tool package](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/multiobject/README.md)
- [Reaserch semantic state](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md) and [basis-relative factorization](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md)
- [Take-5 residual research](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MULTIOBJECT_MIDDLE_ALGEBRA_RESIDUAL_ATTACK_003.md)

This specification is the intended Personal-Tools design, not an assertion of completed migration. Original proofs, independent research, historical evidence and source authority remain intact.
