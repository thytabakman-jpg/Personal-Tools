# Goal Specification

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

Recover the actual governing target and its success conditions independently of any proposed solution, available tool, plan or current architecture. Distinguish what is being accomplished from how, why, under what constraints and by what evidence accomplishment is established. A goal may be a deliverable, epistemic or capability target, or another separately typed goal-bearing object. Do not confuse a standing mandate, gate or maintenance obligation with an achievement goal.

GOAL recovers and formalizes; it does not authorize mutation, choose a method, prove goal achievement, or silently promote a local milestone to global completion. Architect consumes the recovered contract to evaluate organization and improvement.

## 2. Success conditions and invariants

### Success and completion

Relative closure is not proof of actual goal accomplishment. Full hierarchical closure additionally requires a governing anchor, applicable same-level GOAL/Architect pairs, reconciliation and resolved reentry. Missing prerequisites remain OPEN.

### Protected requirements

- Grounded admission, explicit authority, nonempty goal coordinates and evidence.
- Goal distinct from method, constraints, success evidence, optimization and nonconstitutive mechanisms.
- Preserve plural admissible goals, conflicting IDs and incomplete evidence; no manufactured closure.
- Child success does not establish parent completion without warranted composition.
- Full configured claim requires robust MT execution evidence; an OPEN but genuine MT receipt can preserve unresolved residue.
- No unauthorized goal revision, mutation, invented evidence, or inference from hierarchy labels alone.
- No promotion of native-core success to full configured execution.

## 3. Inputs, outputs and state

### Inputs and admission

Supply the target material and its evidence, source authority, scope, represented parent relationships, proposed candidates and known constraints. Before recovery, type materially distinct intentional objects. Decompose composites into target, constitutive dimensions, constraints, evidence, supporting states, optimization objectives, mechanisms and control obligations where applicable. Only goal-bearing coordinates enter goal recovery. Return TYPE_OPEN when unresolved typing is result-sensitive.

The Take-5 native interface takes GoalCandidate records: candidate_id, GoalObject, constraints, evidence, grounded, authority_typed, determinate_enough. The host is responsible for actual evidence extraction and candidate generation; arbitrary prose is not a validated native input. Configured Take-5 GOAL also requires a genuine robust-MT preflight receipt with the correct identity, profile, gate, admissible status and evidence.

### Outputs

Return goal status, active goal (if determined), admitted/rejected candidate IDs, active candidate IDs, distinct constraint sets, evidence and blocker. The richer intended result also exposes typed goal trace, success criteria, invariants, scope, authority, reopening conditions and unresolved coordinates. Report what remains unverified and the evidence needed to resolve it.

## 4. Mathematical foundations

The native model uses the four-coordinate goal G, typed candidates, evidence, authority and distinct constraint sets. The richer typed result uses GT, Succ, Inv, Scope, Auth, Reopen, Open, Witness and TypeReceipt as defined in §5. Neither model treats constraints or methods as goal coordinates.

## 5. Mathematical model

Native Take-5 model:

```text
G = <X, T, I, Sigma>
Admit(c) iff ID(c) and Evidence(c) are nonempty
  and Grounded(c) and AuthorityTyped(c) and DeterminateEnough(c)
  and every coordinate of G(c) is nonempty.
A = admitted candidates after candidate-ID conflict checks
Goals(A) = distinct admitted G values
```

Constraints are separate from G. Reuse of a candidate ID with different material semantics yields CONFLICT. Zero admitted candidates yields OPEN; exactly one distinct admitted goal yields CLOSED_RELATIVE; multiple distinct admitted goals yield OPEN, without invented scalar ranking. Multiple candidates supporting the same goal retain their distinct evidence and constraint sets.

The separately governed Reaserch typed specification expresses the richer output as:

```text
GOAL_K(Y) = <GT, Succ, Inv, Scope, Auth, Reopen, Open, Witness, TypeReceipt>
```

GT is the versioned goal trace; Succ the success predicate; Inv protected invariants/constitutive meaning; Scope the target boundary; Auth the authority boundary; Reopen supersession conditions; Open unresolved coordinates; Witness supporting evidence; TypeReceipt the typing witness.

## 6. Mathematical justification

For nonconstitutive procedures P1 and P2, goal recovery remains equivalent relative to the same admitted basis. A material change caused by method alone is goal leakage.

These are distinct source contracts. The second is a target requirement for future integration, not an assertion that the current native port implements it.

Formal proof of procedure independence and hierarchical sufficiency beyond the stated basis remains OPEN.

## 7. Algorithms and complexity

1. Establish the object, scope, sources and authority; type the intentional material.
2. Recover plausible governing goals from admitted evidence independently of solutions; distinguish target, success, constraints, mechanisms and evidence.
3. Test admissibility; reconcile only evidenced equivalence; retain alternatives and conflicts.
4. Freeze the goal contract before architecture evaluation or transformation.

Complexity bounds for native candidate admission and reconciliation, including evidence representation costs, remain to be established.

## 8. Execution architecture

5. Where hierarchy is relevant, recover same-level goals and pair each with Architect. Ascend represented parents to a declared governing anchor; the depth is not fixed.
6. For branching goals, maintain a rooted acyclic primary-parent tree; represent lateral dependencies independently. For each child verify fit, contribution and inheritance; for siblings verify parent coverage, sufficiency/composition and interactions. Record parent-retained obligations. Unresolved sufficiency remains OPEN.
7. Reconcile local and governing contracts. Changed upstream goals invalidate affected downstream analysis. The controller owns ascent and reentry; GOAL owns goal recovery.

Take-5 full configured identity includes native semantics, wrapper, geometry, protected behaviours and lineage (N,W,G,P,L); its configured geometry D36_C is six scopes by six mode faces, not 36 distinct native GOAL operators. Its recurrence is HF002 under FULL_CONFIGURED_HF2_V1, with closure, reentry and protected transition requirements. The Reaserch directed source-scope by target-scope surface is distinct; the cross-repository integration is unqualified.

## 9. Composition and dependencies

Architect consumes the recovered contract. The host extracts evidence and generates candidates; configured execution additionally depends on the robust-MT preflight. The current module imports the shared execution profile constant from Core; the controller owns hierarchy ascent and reentry. See §§3 and 8.

## 10. Implementation correspondence

Local implementation: [Tools/goal.py](../../Tools/goal.py); shared constants: [Core/core.py](../../Core/core.py); local tests: [Tests/test_goal.py](../../Tests/test_goal.py).

Entry points: `recover_goal(candidates)` and `recover_goal_configured(candidates, mt_receipt)`. Stateless native candidate recovery; no network dependency. Current port is a candidate with adapted imports. Original native blob: `0d3df4ace948ad179da5079e56e553271b44e32b`.

Native admission and reconciliation map to `recover_goal`; the configured receipt gate maps to `recover_goal_configured`. Rich typed recovery, host extraction and hierarchical closure are not qualified native realizations.

## 11. Verification and evidence

Existing smoke checks target no-candidate OPEN and missing-MT OPEN; not a certification. Required qualification includes valid single/multiple supporting candidates, plural goals, conflicting candidate IDs, malformed evidence, genuine MT receipt, typing, procedure independence, hierarchy/sibling checks and real-task host integration. Tests and implementation are unchanged in this documentation revision.

## 12. Alternatives and open questions

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

## 13. Sources and provenance

- [Take-5 native GOAL](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/goal.py)
- [FullMath 001](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md) and [002 MT strengthening](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/GOAL_FULL_TOOL_MATH_002_2026-09-30.md)
- [Take-5 tool package](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/goal/README.md)
- [Reaserch typed current GOAL](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md)
- [GOAL–Architect meta-recursion](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml) and [nested hierarchy](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)

This specification owns the intended Personal-Tools design. It does not supersede historical source authorities or certify cross-repository equivalence. Independent proof, execution receipts, historical research and full configured integration remain separate.
