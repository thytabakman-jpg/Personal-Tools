# Multi-Object Specification

Version: 1 | Status: consolidated design specification; implementation qualification OPEN.

## Contents
1. [Purpose and boundary](#1-purpose-and-boundary)
2. [Inputs and frozen objects](#2-inputs-and-frozen-objects)
3. [Mathematical contract](#3-mathematical-contract)
4. [Method and adaptive coverage](#4-method-and-adaptive-coverage)
5. [Outputs and completion](#5-outputs-and-completion)
6. [Protected requirements](#6-protected-requirements)
7. [Implementation and verification](#7-implementation-and-verification)
8. [Source authority](#8-source-authority)

## 1. Purpose and boundary

Discover and test relationships and interactions among at least three distinct objects that isolated analysis cannot guarantee. Recover pairwise, shared, asymmetric, bridging, higher-order, conflicting and emergent structure; distinguish relations explained by lower-order composition from genuinely joint findings. Preserve frozen object identity, independent evidence routes, reducibility challenge and typed uncertainty.

The tool does not merely compare documents in sequence, equate textual novelty with emergent relations, modify source objects, or assume all relations are discovered by a finite run. Domain-specific relation generation is an explicit semantic provider responsibility.

## 2. Inputs and frozen objects

Supply an explicit set of distinct objects, evidence basis, relation vocabulary, scope and required domain provider. Freeze each object before route execution:

```text
F(X_i) = <identity,type,scope,target,primitives,dependencies,role,outputs,OPEN>
X = <X_1,...,X_n>, n >= 3
```

An unresolved material coordinate remains OPEN, not silently repaired during relationship search. Reject insufficient, duplicate or invalid frozen objects. Supply previous recurrence signature only when reentering a genuinely comparable state.

## 3. Mathematical contract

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

Generation owns isolated pair, full-joint and triggered views; composition owns synthesis, reconciliation, reduction/accounting and residual typing. Global minimality of this factorization is OPEN. Configured adequacy (generator quality, isolation, coverage, consumption, trace, consequence closure and wrapper/recurrence) is not erased by factorization.

## 4. Method and adaptive coverage

1. Freeze and validate all objects and identify unresolved coordinates.
2. Execute an independent full-joint route, isolated from same-cycle pair results.
3. Execute every currently required unordered pair independently, with route-isolation evidence.
4. Synthesize lower-order findings: shared generators, bridge objects, common dependencies, asymmetry, conflicts and second-order relations.
5. Challenge each joint finding for reducibility to lower-order evidence under licensed composition; assign typed residual states.
6. Trigger additional views only where a material discriminator warrants them: intermediate arity, direction, bridge orientation, hierarchy, representation, order, time/state or transfer neighbourhood.
7. Reconcile the routes into typed findings and preserve conflict, incomparability and OPEN. Feed material discoveries to appropriate consequence/reentry owners.
8. Reenter only on material semantic delta under the applicable configured contract; finite budget or zero yield is not proof of convergence/completeness.

Configured Take-5 identity is N/W/G/P/L with D36_C (six scopes × six mode faces), FULL_CONFIGURED_HF2_V1, HF002, required wrapper, closure and reentry. Native arity/direction/view geometry remains distinct from configured coverage; universal all-pairs necessity is an unresolved theorem, but complete unordered pair coverage remains a current protocol requirement.

## 5. Outputs and completion

Return structured frozen state, independent joint result, pair results, synthesis, residual judgments, triggered requests/results, reconciliation, evidence, blocker, material delta and recurrence signature.

Reconciliation types: CONVERGENT, PAIRWISE_ONLY, JOINT_ONLY, REFINEMENT, CONFLICT, OPEN. Native residual types include PAIRWISE_RECOVERABLE, ZERO_RELATIVE_RESIDUAL, EXPLAINED_RESIDUAL, HIGHER_ORDER_RESIDUAL, OPEN_REDUCIBILITY, CONFLICT, OPEN.

Closure is relative to object packets, evidence, vocabulary, relation generator, search basis and coverage. A missing or invalid provider or missing route isolation cannot be reported as successful domain execution. Global completeness, generator adequacy and future-domain holdout remain separate obligations.

## 6. Protected requirements

- Frozen object identity; all required pair routes; pair isolation; independent full-joint route.
- Lower-order synthesis, typed reconciliation and explicit reducibility challenge.
- Higher-order residual typing, conflict/OPEN/incomparability preservation and gated expansion.
- Material-delta reentry; configured adequacy boundary; full tool identity.
- Pairwise findings are not global closure; joint difference is not proven higher-order residual.
- Route agreement does not certify generator adequacy; finite zero yield does not certify completeness.
- No claim of global minimality from the basis-relative two-role factorization.

## 7. Implementation and verification

Local implementation: [Tools/multiobject.py](../Tools/multiobject.py); local tests: [Tests/test_multiobject.py](../Tests/test_multiobject.py); uses the Python standard library and local Architect cycle detection where required.

Entry point: `run_multiobject(objects, provider, previous_signature=None)`. Provider protocol: joint, pair, synthesize_pairs, challenge_reducibility, triggered_views, analyze_view, reconcile. Provider outputs carry actual route identity, support, findings, status and isolation evidence. FrozenObject and MultiObjectResult are the local typed records.

Original Take-5 blob: `42cb7658dd1b3f48b2d0331bd41184b759c3bd18`. Candidate native orchestration port; initial entry-point availability check is not a full execution certificate. Required qualification includes invalid objects, missing provider, route isolation failures, full pair counts, joint-only vs explained residuals, conflict preservation, adaptive views, recurrence and actual domain provider evidence. Full configured wrapper and real-task qualification remain OPEN. No code or tests changed.

## 8. Source authority

- [Take-5 MultiObject native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/multiobject.py)
- [Take-5 FullMath 001](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/MULTIOBJECT_FULL_TOOL_MATH_001_2026-09-27.md)
- [Take-5 tool package](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/multiobject/README.md)
- [Reaserch semantic state](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_SEMANTIC_STATE_2026-09-26.md) and [basis-relative factorization](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MULTIOBJECT_CURRENT_BASIS_FACTORIZATION_002_2026-09-26.md)
- [Take-5 residual research](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MULTIOBJECT_MIDDLE_ALGEBRA_RESIDUAL_ATTACK_003.md)

This specification is the intended Personal-Tools design, not an assertion of completed migration. Original proofs, independent research, historical evidence and source authority remain intact.
