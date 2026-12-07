# Goal Reconceptualization Candidate

Version: 1.0 | Status: research candidate; not authoritative; native implementation and full tool qualification OPEN.

Baseline: Personal-Tools `main` at `e7d60f43dcb43d69bfdaf25b36a4887a1791d747`.

This document develops an additive successor candidate for the existing Goal tool. It does not create a new tool, replace Goal Specification 2.12, modify `Tools/goal.py`, change Core, or authorize a canonical goal mutation. The candidate is isolated on a research branch so it can be challenged without disturbing the current implementation.

## 1. Decision

Proceed with an enhancement of Goal's existing semantic model.

The best candidate is a **position-indexed goal frontier with separately preserved goal spines and typed cross-goal relationships**.

The central distinction is:

- Multiple admissible candidates for the same goal question can be genuine alternatives. They remain plural or OPEN until resolved.
- Multiple goals belonging to different actors, objects, roles, or distinct goal questions can be simultaneously legitimate. Their coexistence is not, by itself, ambiguity.
- One focal governing goal can coexist with contextual stakeholder goals, object purposes, supporting goals, and constraints. These do not automatically become equal authorities or equal priorities.

The proposed change is not a new planner, scheduler, stakeholder optimizer, or relationship-discovery tool. Goal continues to recover and formalize goals from typed, evidence-bearing inputs. It does not choose methods, authorize mutation, decide whose interests prevail, or certify achievement.

The successor candidate builds on material already present in Goal Specification 2.12 and the historical ontology. The main gap is the incomplete integration of that material into the native Goal input and result contract.

## 2. Source baseline

Read-only source inspection was performed against the following exact repository state.

| Source | Current identity | Relevant finding |
|---|---|---|
| Goal Specification | v2.12; blob `488d447a5ee84e953506c23c98e237e849adb4a0` | Already contains typed intentional-object semantics, user/object-purpose distinction, branching hierarchy, typed relations, and a candidate cross-stage goal frontier |
| `Tools/goal.py` | blob `fef482c848a231b4489015943f7fcb3c052b7d9c` | Native candidate accepts structured candidates and returns one `active_goal`; distinct admitted GoalObjects produce `OPEN / PLURAL_GOVERNING_GOALS` |
| `Tests/test_goal.py` | blob `ab0cf31fc92cd3acdba05de11fde7a4ec14432ac` | Tests single-goal recovery, same-position plurality, ID conflict, declared candidate inventory, parent coverage, progress validity, and MT residuals; no goal-slot/portfolio tests |
| Goal ontology in Reaserch | blob `d52413828d9450cf5627d10df97e2e82bfdac1b2` | Current operational typing authority; explicitly says project intention architecture is not presumed to be one tree |
| Typed Goal semantics in Reaserch | blob `07981ef6bf9ae491e1cbf39c512553d568da3453` | Preserves the typed entry boundary, separate goal spines, and branching hierarchy contract |
| Nested-goal contract in Reaserch | blob `efd36638c26a2b7d11d892792ce712882e5aa7a5` | Defines one rooted acyclic primary-parent tree per hierarchy, with independent typed lateral links |
| Goal/Architect recursion contract | blob `5afedf01d1ca0fee981c37a4ca649c776b36b068` | Controller owns ascent and same-level pairing; Goal owns goal recovery; Architect owns architecture |
| Take-5 Goal FullMath | blob `3599e625ab7c0b54194bc216e9b2d9fc9f8ed4d5` | Distinguishes native single-goal recovery from configured geometry and preserves plurality fail-open |

Primary references:

- [Goal Specification 2.12](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Goal%20Specification.md)
- [Goal Python implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/goal.py)
- [Goal tests](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tests/test_goal.py)
- [Intentional Object Ontology](https://github.com/thytabakman-jpg/Reaserch/blob/main/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md)
- [GOAL Typed Current Semantics 003](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md)
- [GOAL Nested Box Architecture](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)
- [GOAL/Architect Meta-Recursion Contract](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml)
- [Goal Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md)

## 3. The actual problem

The current native recovery function groups admitted candidates by exact `GoalObject` value.

Its rule is:

- no admitted goal: OPEN;
- one distinct admitted goal: CLOSED_RELATIVE;
- more than one distinct admitted goal: OPEN with `PLURAL_GOVERNING_GOALS`.

That is conservative and correct when the candidates are rival interpretations of one governing-goal question.

It is incomplete when the input contains multiple separately identified goal questions.

Example:

1. Applicant: obtain a particular teaching position.
2. School: hire a suitable teacher for its vacancy.
3. Resume: communicate relevant qualifications and evidence to the selection process.
4. Teaching role: fulfil its educational and professional responsibilities.

These are not four rival answers to one question.

They also are not four identical kinds of thing:

- The applicant and school are intentional agents or organizations with their own objectives.
- The resume is a designed artifact with a function, not a conscious actor.
- The role has a defined function and requirements.
- Some requirements may be constraints or gates rather than goals.

A model that collapses all of these into one active goal loses material information. A model that treats all of them as equally authoritative goals also loses material information.

The missing distinction is between **candidate plurality within a goal slot** and **legitimate plurality across distinct goal slots**.

## 4. Existing foundations to preserve

This is not a greenfield redesign. The following work is already present and remains load-bearing.

### 4.1 Intentional-object typing

The ontology distinguishes goal-like objects, control-like objects, standing responsibilities, and composites. Its primary types include:

- DELIVERABLE_OBJECTIVE
- EPISTEMIC_TARGET
- CAPABILITY_TARGET
- OPERATIONAL_TASK
- VALIDATION_TASK
- CONSTRAINT
- INVARIANT
- GATE
- STANDING_MANDATE
- MAINTENANCE_OBLIGATION
- ROUTING_WATCH
- COMPOSITE

These types are not actor types. The successor model does not replace them.

### 4.2 User intent and object purpose

Goal Specification §5 already distinguishes the user's desired outcome from the target object's intrinsic purpose. It defines a candidate common-outcome-domain mapping and a joint feasible satisfaction region, while preserving each side independently.

The intersection is not automatically a new goal. User authority determines whether an object's purpose is protected, may be changed, or is merely descriptive.

### 4.3 Typed relations

The existing ontology already rejects parent/child as a universal relation. It includes REQUIRES, CONTRIBUTES_TO, PRODUCES, CONSTRAINS, GOVERNED_BY, PROTECTED_BY, VALIDATES, TESTS, ENABLES, GATES, MAINTAINS, PRESERVES, ROUTES_TO, INSTANTIATES, APPLIES_TO, DERIVES_FROM, COMPOSES_WITH, and MUTUALLY_CONSTRAINS.

The successor model reuses this vocabulary wherever it fits. New relation types require a separate semantic and evidence audit.

### 4.4 Separate goal spines and cross-links

The nested-goal contract defines a rooted, acyclic primary-parent tree for a goal hierarchy. Lateral support, shared constraints, and dependencies are independent typed links.

The broader ontology explicitly says that a project's intention architecture is not presumed to be one tree. Goal Specification §9 also preserves a candidate cross-stage carrier with a goal frontier, active goals, a spine family, authority, provenance, OPEN/conflict state, and a completion predicate.

Therefore the correct structure is not one giant tree with several actors forced beneath one root.

It is a **frame containing separately rooted goal spines, connected only by evidenced typed cross-goal relations**.

### 4.5 Protected boundaries

Preserve:

- evidence-grounded admission;
- source and authority typing;
- constraints separate from the four-coordinate goal object;
- candidate-ID conflict detection;
- no invented ranking of rival goals;
- OPEN when material evidence or typing is missing;
- distinction between recovery and authorization;
- distinction between recovery and actual achievement;
- procedure independence;
- no arbitrary-prose candidate-generation or global-completeness claim.

## 5. The specification-to-code gap

Goal Specification 2.12 already contains several candidate foundations for this change. The native Python carrier does not yet expose them as a coherent multi-position result.

Current native structures:

- `GoalObject(X, T, I, Sigma)`
- `GoalCandidate(candidate_id, goal, constraints, evidence, grounded, authority_typed, determinate_enough)`
- `GoalRecoveryResult(status, active_goal, ...)`

The candidate has no explicit goal-slot identity. The result has one `active_goal` field. The recovery function therefore cannot distinguish:

- two candidates competing for one goal slot; and
- two independently recoverable goals occupying different slots.

The current implementation is a bounded structured-input recovery core. It does not autonomously extract all goal candidates from arbitrary prose, and a matched declared candidate-ID inventory does not prove candidate-generator completeness.

This is not evidence that the existing code is defective at its declared single-goal job. It is evidence that the richer multi-goal contract in the specification is not yet represented by the current native interface.

## 6. Governing identity boundary

The recommended enhancement remains inside Goal's existing job if all of the following remain true:

1. Goal recovers typed, evidence-grounded goal claims and their recovery status.
2. The host supplies the source evidence, candidate-generation process, and declared frame.
3. The user or authorized host identifies the focal governing goal slot.
4. Goal preserves other actors' and objects' goals or purposes without transferring their authority to the user.
5. Goal does not decide whose goals prevail, optimize stakeholder welfare, select methods, plan execution, or certify achievement.
6. Architect, Multi-Object, Show Me the Math, Raise the Ceiling, and ICC remain optional consumers or analytical capabilities, not mandatory Goal dependencies.

A universal stakeholder optimizer, autonomous goal generator, or project-wide priority scheduler would be a different job. That expansion is not part of this candidate.

## 7. Preferred candidate model

### 7.1 Goal slot

Introduce a typed **GoalSlot** (the word "slot" is deliberate: it is not a hierarchy position, rank, G0/G1/G2 label, or priority).

A slot identifies one distinct question whose goal or purpose is being recovered within a declared frame.

Candidate fields:

| Field | Meaning |
|---|---|
| `slot_id` | Stable identity for this goal question |
| `bearer_ref` | Person, organization, role, artifact, system, or other bearer of the stated goal/purpose |
| `bearer_kind` | Typed bearer category, admitted only where evidence supports it |
| `claim_mode` | INTENT, INTRINSIC_PURPOSE, ASSIGNED_FUNCTION, ROLE_PURPOSE, or another explicitly admitted mode |
| `goal_type` | Existing intentional-object type; not replaced by bearer kind |
| `scope` | The context and boundary of this goal question |
| `authority_ref` | Source with authority over the goal claim or its interpretation |
| `source_evidence` | Evidence supporting the slot and its attribution |
| `required_for_frame` | Whether this slot is required for the declared frame's closure |

The exact bearer-kind and claim-mode vocabularies remain candidates for reconciliation against the authoritative ontology. They are not a new primary intentional-object ontology.

A slot is not identified by bearer alone. One person can have several distinct goals. A school can have several distinct organizational goals. An artifact can have several functions under different design briefs. Each materially distinct question requires its own slot identity.

### 7.2 Goal candidates

Each existing GoalCandidate belongs to exactly one declared slot.

Candidate additions under consideration:

- `slot_id`
- optional typed bearer/claim-mode receipt if not already carried by the slot
- evidence linking the candidate to the slot

The existing `GoalObject` and its four-coordinate semantics remain protected pending a separate mathematical decision.

Important typing issue: Goal Specification §5 says X identifies the bearer, while some recovered descriptions use the broader phrase "object/bearer of pursuit." The successor must settle this exact meaning. It must not silently reinterpret an existing X value. Where the bearer and target referent cannot be distinguished from the evidence, retain an OPEN coordinate.

### 7.3 Goal frame

Introduce a **GoalFrame** as a structured input to the existing Goal tool.

Candidate fields:

- frame identity and version;
- declared GoalSlots;
- candidate goals grouped by slot;
- one explicitly designated `focal_slot_id`;
- declared required and optional slots;
- typed cross-goal relation claims;
- evidence and authority basis;
- declared candidate and slot inventory;
- unresolved coordinates and reopening conditions.

The frame is an analysis boundary, not proof that its declared inventory is globally complete.

### 7.4 Goal frontier result

Return a **GoalFrameResult** containing:

- one independent recovery result per slot;
- each slot's admitted, rejected, and unresolved candidates;
- the active goal for each closed slot;
- unresolved alternatives within each slot;
- the focal goal projection;
- separate goal-spine references;
- typed cross-goal relationships and their evidence;
- authority, provenance, and OPEN coordinates;
- declared coverage and its limitations.

The existing `active_goal` field remains a backward-compatible projection for a single focal slot. A multi-slot frame exposes `active_goals` and per-slot results without collapsing them into one scalar answer.

## 8. Candidate semantics

Let P be the finite set of declared GoalSlots. For each p in P, let C_p be the candidates assigned to p.

A candidate is admitted only when the existing requirements hold: nonempty identity and evidence, grounding, authority typing, determinacy, and complete nonempty goal coordinates. The slot attribution and bearer mapping are additional admission obligations.

For each slot:

```text
A_p = {c in C_p : Admissible(c,p)}
G_p = {G(c) : c in A_p}
```

Recovery is evaluated per slot:

- `|G_p| = 0`: OPEN.
- `|G_p| = 1`: CLOSED_RELATIVE on the declared evidence and inventory basis, subject to all other required slot obligations.
- `|G_p| > 1`: OPEN / PLURAL_WITHIN_SLOT.

A reused candidate ID with materially different content remains CONFLICT. A candidate referencing an undeclared slot remains OPEN or is rejected under a declared admission rule. Multiple candidates supporting the same goal preserve their separate evidence and constraint attachments.

Across slots, multiple closed goals coexist. They do not trigger `PLURAL_GOVERNING_GOALS` merely because the frame contains more than one goal.

The frame's focal goal is selected by explicit user/host authority, never inferred from order, hierarchy depth, frequency, apparent importance, or a tool's preferred plan.

### 8.1 Required and optional context

A contextual stakeholder goal can be important without being required to close the user's focal goal.

The frame therefore distinguishes:

- required slots, whose unresolved state keeps the declared frame OPEN;
- optional/contextual slots, whose unresolved state remains visible without falsely blocking a narrower focal-goal recovery.

If the task is to understand all materially relevant actors, those slots are declared required. If the task is only to recover the user's focal goal, contextual slots can remain optional.

This is a declared scope decision, not a silent downgrade of missing evidence.

### 8.2 Goal spines and the portfolio graph

Each goal slot may have its own separately rooted, acyclic primary-parent tree where decomposition is warranted.

Let S_p denote the spine for slot p. The frame-level graph is:

```text
N = <P, {S_p}, E_x, K, A, E, Open>
```

where:

- P is the set of goal slots;
- S_p is the separate goal spine for p;
- E_x is the typed cross-slot relation set;
- K is the applicable constraints and invariants;
- A is the authority basis;
- E is evidence and provenance;
- Open is the unresolved state.

No single artificial parent is added merely to connect independent goals. Separate spines are not merged without an explicit equivalence or composition witness.

Cross-slot relations are evidence-bearing claims. Lexical similarity, analogy, co-occurrence, or usefulness alone does not establish a relation.

### 8.3 Joint satisfaction and compatibility

The existing user/object-purpose model remains the starting point.

For a declared group Q of goals that are actually required to be jointly satisfiable, use evidenced mappings into a common outcome domain W. For each i in Q:

```text
S_i = {w in W : Sigma_i(pi_i(w))}
```

With an applicable protected-constraint set F:

```text
J_Q = (intersection of S_i for i in Q) intersection F
```

Interpretation:

- a witnessed member of J_Q establishes joint feasibility on the represented basis;
- a sound proof that J_Q is empty establishes incompatibility on that basis;
- missing mappings, incomplete domains, uncertain semantics, or incomplete search yield OPEN.

This intersection is not automatically a new goal. It is a relation result about the declared group.

Not every goal belongs in a common intersection. A resume's designed purpose may contribute to the applicant's goal and the employer's decision process without being a third actor goal that must be jointly satisfied in the same outcome domain. A role requirement may be a constraint or gate. The relation type and its evidence determine the appropriate treatment.

## 9. Alternatives considered

| Alternative | Advantages | Defects | Disposition |
|---|---|---|---|
| A. Run the existing single-goal function once per actor and aggregate externally | Minimal code change; preserves current native function | Host must invent and maintain slot identity; no native per-slot ambiguity; cross-slot provenance and relations can drift | Retain as a compatibility fallback, not the target architecture |
| B. Add `slot_id` to GoalCandidate and return per-slot results | Smallest native extension; preserves four-coordinate GoalObject | Does not by itself provide a coherent frame, focal-goal projection, or cross-spine relations | Viable implementation increment |
| C. Add GoalFrame / GoalFrameResult with slot-indexed recovery, separate spines, and typed cross-slot links | Integrates the existing specification's goal frontier, active goals, spine family, authority and provenance; distinguishes within-slot ambiguity from across-slot plurality | More extensive contract and regression work; host still owns candidate generation and relation evidence | **Preferred candidate** |
| D. Replace the four-coordinate GoalObject immediately with a new multi-actor tuple | Could expose bearer and target referent explicitly | Prematurely breaks existing semantics and may mis-map historical X values | Defer pending mathematical and historical reconciliation |
| E. Create a separate Multi-Actor Goal tool | Superficially isolates new work | Duplicates Goal, splits authority, and creates competing recovery contracts | Reject |
| F. Force all goals under one synthetic parent | One convenient tree | Confuses independent goals with decomposition and violates the ontology's multi-view architecture | Reject |

Recommended path: C as the target contract, implemented incrementally through B while preserving the existing single-slot API.

## 10. Tool-by-tool assessment

These are specification-grounded analytical passes, not native invocation receipts.

### 10.1 Raise the Ceiling

The candidate preserves Goal's governing job and adds a way to represent multiple legitimate goal positions without weakening single-goal recovery.

Potential gains:

- distinguish same-slot ambiguity from cross-slot plurality;
- preserve multiple active goals and separate spines;
- retain one focal governing goal;
- attribute each goal/purpose to a typed bearer and authority source;
- preserve evidence and constraints per slot.

Protected behaviours include existing single-goal results, plurality fail-open within one slot, ID conflict detection, source authority, constraint separation, procedure independence, and no claim of achievement from recovery.

RTC cannot issue a native GAIN disposition from this review. Its current implementation requires a frozen comparison basis, exact objective vectors, continuation admission, and protection evidence. Those measurements have not been supplied or independently verified. The candidate remains a plausible strict-improvement successor, not a certified gain.

### 10.2 Multi-Object

The three frozen objects for this investigation are:

1. the multi-actor goal problem;
2. Goal Specification 2.12;
3. the current Goal Python implementation.

Pairwise analysis:

- Problem/specification: most conceptual foundations already exist; the missing work is integration and qualification of slot-indexed recovery.
- Problem/implementation: the native interface cannot distinguish cross-slot plurality from same-slot alternatives.
- Specification/implementation: the richer goal frontier and multiple-active-goal carrier are not represented in the native return.

Joint residual:

The combined gap is the absence of a native, evidence-preserving frame that groups candidates by goal slot, identifies a focal slot, returns independent slot results, and preserves cross-spine relationships.

This is a structured semantic analysis, not a native Multi-Object execution. The native provider requires an explicit frozen-object relation provider. The built-in declared-reference provider only analyzes declared references; it cannot establish semantic relations among these three objects. A semantic provider and its evidence basis are required for a native run.

Multi-Object remains optional. It is not a mandatory Goal dependency. When used for three or more objects, its independent pair and full-joint routes remain distinct; pairwise findings alone do not establish the full joint result.

### 10.3 Architect

Architecture finding:

- one rooted acyclic tree remains appropriate for each individual goal spine;
- multiple independent goal spines belong in a frame-level typed graph;
- cross-spine links require their own relation and evidence records;
- focal-goal authority must not be inferred from graph position;
- Goal owns semantic recovery; Architect owns structural review;
- the controller owns ascent and reentry where configured.

The existing `audit_hierarchy` checks one declared single-root hierarchy. It can be applied separately to individual spines. It does not itself provide a cross-spine semantic relation audit. The semantic analyzer required by `run_architecture_analysis` is host-supplied.

This is an analytical architecture review, not a native Architect receipt.

### 10.4 Show Me the Math

The candidate has a typed finite domain, per-slot candidate sets, per-slot admission, a focal-slot selector, separate spines, typed cross-slot relations, and explicit OPEN states.

The central mathematical correction is to partition candidates by slot before counting distinct recovered goals. The existing global count over all distinct GoalObjects is insufficient for a multi-slot frame.

The joint-satisfaction formula is conditional on common-domain mappings and a declared joint-satisfaction policy. It cannot be applied to every goal in a frame.

A native Show Me the Math assessment has not been run. The current implementation requires a complete package and environment mapping; this review has not supplied a verified realizer or proof witnesses for all candidate obligations.

### 10.5 ICC

ICC is suitable for coordinating a later bounded investigation. Its native code accepts host-supplied read-only capabilities and callbacks. It does not import the specialized tools, discover a ChatGPT tool registry, or call connected services merely because their names appear in a capability list.

A real adapter is required for each invocation. The host remains responsible for evidence truth, semantic interpretation, candidate generation, action ranking, and authorization. ICC can account for actual calls and completion reviews once those adapters exist.

No native ICC run is claimed here.

## 11. Independent finite model check

A small independent Python prototype tested the proposed slot-partition rule. It did not import or modify the repository's Goal implementation.

Thirteen fixtures were exercised:

| Case | Expected result | Observed |
|---|---|---|
| One slot, one admissible goal | CLOSED_RELATIVE | PASS |
| Two distinct candidates in one slot | OPEN | PASS |
| Three required, distinct slots | All coexist; frame CLOSED_RELATIVE on fixture basis | PASS |
| Same goal signature in different slots | Retained separately | PASS |
| Same bearer with two distinct slots | Retained separately | PASS |
| Candidate ID reused across different claims | CONFLICT | PASS |
| Candidate references unknown slot | OPEN | PASS |
| Focal slot not declared | OPEN | PASS |
| Missing evidence | OPEN | PASS |
| Optional contextual slot unresolved | Does not block focal closure; remains OPEN in its slot | PASS |
| Required contextual slot unresolved | Frame OPEN | PASS |
| Declared candidate inventory mismatch | OPEN | PASS |
| Multiple evidence-bearing candidates support same goal in one slot | One recovered goal; supporters retained | PASS |

This validates the basic partitioning logic for the declared fixtures. It does not validate the semantic adequacy of slot assignment, prove candidate-generation completeness, test cross-slot relation semantics, or certify the repository implementation.

## 12. Required regression and qualification programme

Before any change to `Tools/goal.py`, the candidate requires:

1. Exact legacy single-goal equivalence.
2. Same-slot rival candidates remain OPEN.
3. Multiple closed slots coexist without global plurality failure.
4. Identical goal signatures in separate slots remain separate.
5. One bearer can have multiple distinct slots.
6. Different bearers cannot be merged by matching target wording.
7. Reused candidate IDs with changed slot or claim semantics return CONFLICT.
8. Unknown slot references remain OPEN or fail the declared admission rule.
9. Missing focal slot remains OPEN.
10. Missing bearer type or claim mode remains TYPE_OPEN when result-sensitive.
11. Missing evidence or authority remains OPEN.
12. Optional context does not silently block a focal-only task.
13. Required context does block frame closure when unresolved.
14. Candidate-ID inventory matching is not presented as generator completeness.
15. Slot inventory matching is not presented as exhaustive actor discovery.
16. Goal-like objects are distinguished from constraints, gates, invariants, validation tasks, and standing mandates.
17. Artifact purpose is not attributed as conscious agent intent.
18. Stakeholder goals do not inherit the user's authority.
19. Separate goal spines remain separate unless an explicit composition witness licenses a merge.
20. No synthetic parent is introduced merely to connect independent goals.
21. Cross-slot relations require typed evidence and preserve directionality.
22. Pairwise compatibility does not certify a higher-order joint result.
23. Joint satisfaction requires evidenced common-domain mappings.
24. Procedure changes do not silently rewrite the recovered goal.
25. Recovery closure remains distinct from actual goal achievement.
26. Material upstream changes reopen affected downstream contracts.
27. D36_C coverage is evaluated as six scopes by six mode faces, not 36 distinct native operators.
28. Existing configured wrapper and MT-gate behaviour remains protected where that profile is invoked.
29. Host-generated candidates and semantic providers remain explicit external responsibilities.
30. A real-task application case preserves the applicant, employer, role, resume, requirements, and authority distinctions.

The test suite also needs negative controls: false bearer attribution, a resume treated as an agent, an employer's goal treated as user authority, two goals forced into a parent-child relation, and an incomplete relation provider claiming joint compatibility.

## 13. API and migration strategy

The preferred implementation path is additive.

1. Preserve `GoalObject` and the current single-goal `recover_goal` behaviour.
2. Introduce a typed GoalSlot/GoalFrame input contract.
3. Add slot attribution to candidate admission.
4. Group and reconcile candidates per slot.
5. Add a per-slot result collection and a focal-goal projection.
6. Add a frame-level goal frontier that preserves separate spines and typed cross-slot links.
7. Keep the old `active_goal` projection for the single-focal-goal case.
8. Keep host candidate generation, evidence extraction, authority, and semantic relation providers outside the native core.
9. Add tests before promoting the candidate into Goal Specification.
10. Only after the specification and tests agree, evaluate an implementation successor with RTC.

A new function such as `recover_goal_frame` may be a useful interface within the existing Goal module. It is not a separate tool. Whether to expose a new function or overload the current entry point remains an implementation decision for the next design pass.

No current Goal source, test, specification, Core constant, or portable release is changed by this research candidate.

## 14. Open decisions

The following items remain genuinely unresolved:

- Exact semantics of X where historical material alternates between "bearer" and "object/bearer of pursuit".
- Whether the slot identity is supplied entirely by the host or can be partially recovered from evidence under a bounded typed provider.
- Final bearer-kind and claim-mode vocabularies.
- How to represent a goal claim whose bearer, source authority, and target referent are three different entities.
- Whether an optional contextual slot can carry a provisional candidate frontier without affecting focal closure.
- Which cross-slot relations are native Goal output and which belong to optional Multi-Object analysis.
- Whether a GoalFrame's relation inventory is required for frame closure or only for a declared alignment task.
- How the historical D36_C and same-level Goal/Architect recursion contracts apply to multiple independent spines.
- Whether the richer cross-stage carrier in Goal §9 already supplies the correct result schema or needs a narrower native projection.
- Which historical source contract is authoritative for each field where recovered sources differ.

These questions must be resolved before a Python implementation is selected.

## 15. Recommended next sequence

1. Reconcile this candidate against the exact Goal Specification 2.12 sections and the source authority documents.
2. Complete a claim-level Multi-Object comparison using a qualified semantic provider, including pair and joint routes.
3. Complete the Architect boundary and hierarchy review for the proposed frame and separate spines.
4. Complete Show Me the Math's package, definitions, proof obligations, and counterexample review.
5. Freeze the same-job RTC comparison basis and explicit protection witnesses; do not issue GAIN without them.
6. Use ICC only when real read-only tool adapters and independent completion review are available.
7. Resolve the open decisions and then produce a successor Goal specification candidate.
8. Only after specification review, implement and test the native Python changes.

## 16. Execution truth and change record

| Activity | Result |
|---|---|
| Personal-Tools source inspection | Read-only; main commit recorded above |
| Reaserch ontology and typed Goal source inspection | Read-only |
| Goal Python and test inspection | Read-only |
| RTC specification/code review | Analytical only; no native GAIN receipt |
| Multi-Object review | Three-object semantic comparison by analysis; no qualified native semantic provider |
| Architect review | Analytical boundary review; no native analyzer receipt |
| Show Me the Math review | Candidate formalization and independent fixture check; no native assessment receipt |
| ICC review | Controller contract inspected; no native controller run |
| Independent prototype fixtures | 13/13 expected outcomes |
| Goal specification changed | No |
| Goal Python changed | No |
| Goal tests changed | No |
| Core or ICC changed | No |
| GitHub Actions or runners used | No |
| Main branch changed | No |

This document is a research candidate, not an authoritative Goal specification, mathematical proof, implementation certification, or permission to mutate canonical goals.

## 17. Sources and provenance

The following source files define the current baseline and the boundaries of this candidate:

- [Goal Specification 2.12](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Goal%20Specification.md)
- [Goal Python implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/goal.py)
- [Goal regression tests](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tests/test_goal.py)
- [Raise the Ceiling Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md)
- [Architect Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Architect%20Specification.md)
- [Multi-Object Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Multi-Object%20Specification.md)
- [Show Me the Math Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md)
- [ICC Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/ICC/ICC%20Specification.md)
- [ICC Python controller](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/ICC/icc.py)
- [Intentional Object Ontology](https://github.com/thytabakman-jpg/Reaserch/blob/main/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md)
- [GOAL Typed Current Semantics 003](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md)
- [GOAL Nested Box Architecture](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)
- [GOAL/Architect Meta-Recursion Contract](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml)
- [Goal Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md)
