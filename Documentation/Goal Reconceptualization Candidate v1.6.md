# Goal Reconceptualization Candidate

Version: 1.6 | Status: bounded native GoalFrame implementation, native synthetic Multi-Object handoff and Python 3.12/3.13 repository regression qualification passed; full real-domain semantic qualification OPEN; PR #3 pending merge.

Baseline: Personal-Tools `main` at `e7d60f43dcb43d69bfdaf25b36a4887a1791d747`.

This document develops an additive successor candidate for the existing Goal tool. The research branch now contains a bounded native GoalFrame implementation, regression tests, and Goal Specification 2.16. Repository CI passed on Python 3.12 and 3.13. It does not create a new tool, change Core, or authorize a canonical goal mutation. Main remains untouched pending merge of PR #3.

## 1. Decision

Proceed with an enhancement of Goal's existing semantic model.

The best candidate is a **root-question-indexed goal frontier with separately preserved goal spines, a typed object registry, and an optional Multi-Object relation-analysis handoff**.

The central distinction is:

- Multiple admissible root candidates for the same governing-goal question can be genuine alternatives. They remain plural or OPEN until resolved.
- Multiple independently meaningful governing goals can coexist, whether their distinctions concern bearers, targets, systems, processes, responsibilities, scopes, or other evidenced features.
- A goal's decomposed children belong to its spine; they are not rival root candidates merely because they are separately describable.
- A frame may have one focal goal, several co-governing goals, or no single focal goal. Coexistence does not imply equal authority or priority.

The proposed change is not a new planner, scheduler, stakeholder optimizer, or relationship-discovery tool. Goal continues to recover and formalize goals from typed, evidence-bearing inputs. It preserves relation-ready object packets and supplied relation claims, while optional Multi-Object analysis owns its own relation-discovery and reconciliation contract. Goal does not choose methods, authorize mutation, decide whose interests prevail, or certify achievement.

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

- [Goal Specification 2.16](https://github.com/thytabakman-jpg/Personal-Tools/blob/research/goal-reconceptualization-candidate-v1/Documentation/Tool%20Specifications/Goal%20Specification.md)
- [PR #3](https://github.com/thytabakman-jpg/Personal-Tools/pull/3)
- [GoalFrame repository CI](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47875134300)
- [Goal Python implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/goal.py)
- [Goal tests](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tests/test_goal.py)
- [Intentional Object Ontology](https://github.com/thytabakman-jpg/Reaserch/blob/main/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md)
- [GOAL Typed Current Semantics 003](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md)
- [GOAL Nested Box Architecture](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)
- [GOAL/Architect Meta-Recursion Contract](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml)
- [Goal Full Tool Mathematical Identity](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md)

## 3. The actual problem

At the main-branch baseline, the native recovery function groups admitted candidates by exact GoalObject value and has no native goal-slot or multi-root frame input. The research branch now adds recover_goal_frame while preserving the existing single-goal entry points.

Its single-question rule is conservative:

- no admitted goal: OPEN;
- one distinct admitted goal: CLOSED_RELATIVE;
- more than one distinct admitted goal: OPEN with `PLURAL_GOVERNING_GOALS`.

That is appropriate when the candidates are rival interpretations of one governing-goal question. It is incomplete when a task contains several independently governed root questions.

The applicant/employer/resume/role example exposes the problem, but it is not the architecture:

1. Applicant: obtain a particular teaching position.
2. School: hire a suitable teacher for its vacancy.
3. Resume: communicate verified qualifications and evidence to the selection process.
4. Teaching role: carry its defined responsibilities.
5. Role requirements: impose conditions on acceptable performance.

These are not five rival answers to one question, and they are not five interchangeable goal claims. The applicant and school have separately attributable goals. The resume has a designed function, not subjective intention. The role may carry a standing responsibility. Requirements may be constraints or gates. Each enters Goal recovery only under its existing intentional-object type and authority rules.

The same structural problem appears outside employment: a software system and its subsystems; a product and its designed purpose; a research question, method and deliverable; a learner outcome and an assessment gate; an organization and its service process; or one person pursuing independently governed near-term and long-term outcomes.

Four distinctions are necessary:

1. **Within-question plurality:** rival root interpretations remain OPEN.
2. **Across-question plurality:** independently recovered governing roots can coexist.
3. **Root versus decomposition:** a subgoal belongs in a root's spine unless evidence establishes it as an independent governing question.
4. **Goal versus context/control:** dimensions, methods, artifacts, evidence, constraints, gates, invariants and standing duties do not become goal slots merely because they matter.

The applicant/employer/resume example is one fixture family, not a closed actor taxonomy. A slot is not allocated by counting people, objects, roles, stages, or dimensions.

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
3. Where a task has one focal goal, the user or authorized host identifies its slot. A frame may instead have several co-governing goals or no focal slot.
4. Goal preserves other entities' goal claims, assigned functions, and object purposes without transferring their authority to the user.
5. Goal does not decide whose goals prevail, optimize stakeholder welfare, select methods, plan execution, or certify achievement.
6. Architect, Multi-Object, Show Me the Math, Raise the Ceiling, and ICC remain optional consumers or analytical capabilities, not mandatory Goal dependencies.

A universal stakeholder optimizer, autonomous goal generator, or project-wide priority scheduler would be a different job. That expansion is not part of this candidate.

## 7. Preferred candidate model

### 7.1 Goal slot: a governing-root question, not an actor category

Retain **GoalSlot** as a working name; **goal position** may ultimately communicate the semantics more clearly.

A slot is a recovery position for one independently governed root-goal question within a declared frame. It groups rival candidate interpretations of that root question. It does not contain every goal node associated with the question.

A slot is not:

- an actor, person, organization, stakeholder, artifact, system, role, or process category;
- one slot per actor or one slot per object;
- one slot per measurable dimension, lifecycle stage, time horizon, abstraction level, method, or deliverable;
- a hierarchy position, rank, priority, or G0/G1/G2 label;
- a new intentional-object type;
- a relation, constraint, gate, evidence item, or contextual object merely because it is independently describable.

**Slot separation protocol**

1. **Type first.** Apply the existing intentional-object ontology. Preserve GOAL_LIKE, CONTROL_LIKE, STANDING, and COMPOSITE distinctions. A claim mode does not promote an object into Goal recovery.
2. **Identify the object's role.** Determine whether it is a root-goal candidate, a decomposed spine node, a constitutive dimension, a method, evidence, context, constraint, invariant, gate, validation task, standing obligation, or unresolved composite.
3. **Test root independence.** For GOAL_LIKE material, examine target, satisfaction condition, scope, authority, responsibility, lifecycle, dependencies and reopening conditions. No single field decides the partition.
4. **Separate only on evidence.** A distinct slot is warranted when the material represents an independently governed root question, not merely a different bearer or a separately measurable aspect.
5. **Preserve uncertainty.** If both a split and a merge remain plausible and would change the recovered frame, retain the competing partition hypotheses and return OPEN rather than forcing a slot assignment.

Useful evidence questions include:

- Can the proposed root be stated as a distinct governing question without borrowing the other root's wording?
- Does it have a materially distinct target or satisfaction condition?
- Can it be authorized, satisfied, revised, superseded, or reopened independently?
- Would merging it conceal a real authority boundary, conflict, or independently relevant outcome?
- Would splitting it merely turn a metric, constraint, method, milestone, or child goal into a false peer objective?

These are evidence-guided tests, not a universal mechanical scoring rule.

**Four partition dispositions**

| Disposition | Meaning |
|---|---|
| `INDEPENDENT_SLOT` | Evidence supports a separate governing root question |
| `SPINE_NODE` | A goal-bearing child belongs within an existing root's decomposition |
| `SAME_ROOT_DIMENSION` | A descriptor or constitutive dimension remains attached to one root |
| `NON_GOAL_CONTEXT` / `CONTROL_OBJECT` / `STANDING_OBJECT` | Preserve the object's existing typed role; do not create a goal slot |
| `PARTITION_OPEN` | Available evidence does not settle split versus merge |

One person can have several independent slots. Several people or organizations can have separate slots. A system, artifact, process, or other non-person entity can be the bearer of a designed purpose or assigned function without being treated as conscious. The slot itself is not identified by its bearer.

Candidate slot fields:

| Field | Meaning |
|---|---|
| `slot_id` | Stable identity for this governing-root question |
| `question_identity` | What makes this a distinct root-recovery question |
| `root_candidate_ids` | Candidate interpretations of this root only |
| `separation_basis` | Evidence supporting the partition from neighbouring roots or objects |
| `partition_status` | INDEPENDENT_SLOT, PARTITION_OPEN, or another declared disposition |
| `descriptors` | Optional horizon, abstraction, lifecycle, role, or other dimensions; not slot generators |
| `authority_ref` | Source with authority over this root claim or its interpretation |
| `source_evidence` | Evidence supporting the question, attribution and separation |
| `required_for_frame` | Whether this slot is required for the declared frame's goal-recovery closure |

The existing `GoalObject` remains `G=<X,T,I,Sigma>`. Under Goal Specification 2.12, X identifies one nonempty bearer referent; T, I and Sigma retain their existing meanings. Bearer, target, claim mode and authority remain distinct coordinates. The slot does not replace or reinterpret them.

### 7.2 Root candidates, spine nodes and bearer identity

Each root candidate belongs to exactly one declared slot and proposes an interpretation of that slot's governing root question. Multiple candidates may support the same root while preserving their separate evidence and constraint attachments. Distinct root interpretations within one slot remain plural or OPEN.

**Spine nodes are a separate collection.** A root may have many decomposed child goals. Those child nodes are not added to the root candidate set and do not create false `PLURAL_WITHIN_SLOT` results. Architect evaluates the hierarchy and its typed links. A child becomes a separate slot only when evidence establishes an independently governed root question.

The existing `GoalObject` is protected. In particular:

- `GoalObject.X` remains one nonempty bearer referent per GoalObject.
- A bearer may be a person, organization, system, artifact, process, or an evidenced collective entity. A non-person bearer does not imply subjective intention.
- Do not put an unsupported list of different bearers into X.
- If two people or organizations each hold a goal with similar wording, preserve their bearer-specific GoalObjects and their separate recovery positions. Relate them only when evidence licenses a relation.
- A shared target or similar wording does not prove a jointly held goal. A `JOINTLY_PURSUED` or `SHARED_COMMITMENT` relation requires evidence of joint commitment, shared authority, or another defined basis.
- If an independently existing collective entity is the actual bearer, X may identify that entity only when the source evidence supports it.

A future multi-bearer claim bundle may be worth investigating, but it is not introduced here because the current GoalObject has a singular X coordinate. Until such a carrier is separately specified and qualified, preserve the distinct bearer-specific claims rather than silently collapsing them.

Candidate additions under consideration:

- `slot_id` on root candidates;
- a root-candidate versus spine-node discriminator or separate typed collections;
- an attribution receipt for the existing X bearer;
- a typed claim mode as attribution metadata, not an eligibility type;
- evidence linking the candidate, bearer attribution and slot-separation decision.

Where bearer, target, claim mode, authority, or split-versus-merge status cannot be distinguished from the evidence, retain the relevant OPEN coordinate.

### 7.3 Goal frame

Introduce a **GoalFrame** as a structured input to the existing Goal tool.

Candidate fields:

- frame identity and version;
- declared GoalSlots, with evidence for each material separation;
- root candidates grouped by slot;
- decomposed spine nodes, kept separate from root candidates;
- relevant frozen object packets, including non-goal objects in the declared task boundary;
- supplied typed relation claims, clearly distinguished from relations awaiting analysis;
- zero, one, or multiple explicitly designated focal slots;
- required and optional slots;
- split/merge partition hypotheses and unresolved partition coordinates;
- evidence and authority basis;
- declared root-candidate, slot, spine-node and object inventories;
- relation-analysis scope and whether relation closure is required for a separate alignment assessment;
- reopening conditions.

A frame may have one focal slot, several co-governing focal slots, or no focal slot. Focal designation is supplied by user/host authority; it is never inferred from ordering, hierarchy, frequency, apparent importance, or a tool's preferred plan.

The frame is an analysis boundary, not proof that its declared candidate, slot, spine-node, object or relation inventory is globally complete.

### 7.4 Goal frontier result

Return a **GoalFrameResult** containing:

- one independent root-recovery result per slot;
- each slot's admitted, rejected and unresolved root candidates;
- the recovered root goal for each closed slot;
- separate spine-node collections and their hierarchy references;
- unresolved split/merge partition hypotheses;
- an optional focal-goal projection or set of co-governing goals;
- stable, typed, evidence-bearing object packets for optional downstream relation analysis;
- supplied relation claims, labelled as supplied rather than independently discovered;
- any separately returned Multi-Object relation findings, with their execution mode and provider basis;
- authority, provenance, OPEN coordinates and declared coverage limitations;
- separate status fields for goal recovery, relationship analysis and any required alignment assessment.

The existing `active_goal` field remains a backward-compatible projection for a single-focal-goal case. A multi-slot frame exposes per-slot root results and an `active_goals` collection without collapsing them into one scalar answer. Relationship findings do not silently rewrite root candidates, goal authority, slot membership or goal-spine hierarchy.

## 8. Candidate semantics

Let P be the finite set of declared GoalSlots. For each p in P:

- R_p is the set of candidate interpretations for that slot's governing root question;
- S_p is the separate goal spine, containing the recovered root and any decomposed child nodes;
- O is the set of other frozen objects in the frame;
- E_x is the typed relation set;
- K is the applicable constraints and invariants;
- A is the authority basis;
- E is evidence and provenance;
- Open is the unresolved state.

A candidate is admitted only when the existing Goal requirements hold: nonempty identity and evidence, grounding, authority typing, determinacy, and complete nonempty GoalObject coordinates. Slot attribution and the root-question partition receipt are additional obligations.

For each slot:

```text
A_p = {c in R_p : Admissible(c,p)}
G_p = {G(c) : c in A_p}
```

Recovery is evaluated over root candidates only:

- `|G_p| = 0`: OPEN.
- `|G_p| = 1`: CLOSED_RELATIVE on the declared evidence and inventory basis, subject to all other required slot obligations.
- `|G_p| > 1`: OPEN / PLURAL_WITHIN_SLOT.

The child nodes in S_p are not included in G_p. A root with several legitimate decomposed descendants remains one root-goal recovery. A descendant becomes a separate slot only when its own independent governing authority, scope, satisfaction and lifecycle are evidenced.

A reused candidate ID with materially different content remains CONFLICT. A candidate referencing an undeclared slot remains OPEN or is rejected under a declared admission rule. Multiple candidates supporting the same root preserve their separate evidence and constraint attachments.

Across slots, multiple closed roots coexist. They do not trigger `PLURAL_GOVERNING_GOALS` merely because the frame contains more than one governing goal. Distinct bearers are not merged by matching target wording, and a shared outcome does not establish a shared-goal relation without evidence.

### 8.1 Required and optional context

A contextual goal claim or object purpose can be important without being required to close a particular focal goal.

The frame distinguishes:

- required slots, whose unresolved root recovery keeps the declared goal-recovery frame OPEN;
- optional/contextual slots, whose unresolved state remains visible without falsely blocking a narrower focal-goal recovery.

If the task is to understand all materially relevant goal claims, those slots are declared required. If the task is only to recover a particular focal goal, contextual slots can remain optional. This is a declared scope decision, not a silent downgrade of missing evidence.

Let P_req be the required slots. GoalRecoveryStatus is CLOSED_RELATIVE only when P_req is nonempty, every p in P_req has exactly one admitted root-goal signature, and the declared root-candidate coverage obligations are satisfied. An empty required-slot set is NOT_REQUESTED or NOT_APPLICABLE unless the frame explicitly asks to establish that no goal applies on a complete declared basis; it is never closed by vacuous truth. A required slot with no admitted root remains OPEN; conflicting candidate identity or attribution remains CONFLICT. Optional slots retain their own statuses without blocking this narrower closure.

RelationshipStatus is independent: NOT_REQUESTED, INAPPLICABLE, CLOSED_RELATIVE, OPEN, CONFLICT or EXTERNAL_BLOCK on its declared provider and evidence basis. AlignmentStatus is evaluated separately. If relation closure is declared necessary for alignment, an OPEN or unrun relationship analysis leaves AlignmentStatus OPEN while preserving any already closed GoalRecoveryStatus. If relation closure is not required, it does not become a hidden Goal recovery prerequisite.

### 8.2 Separate spines and a typed multi-object frame

The frame-level structure is:

```text
N = <P, {R_p}, {S_p}, O, E_x, K, A, E, Open>
```

No single artificial parent is added merely to connect independent roots. Separate spines are not merged without an explicit equivalence or composition witness. A hierarchy edge remains distinct from support, dependency, constraint, production, validation, or other cross-object relations.

Goal owns recovery and preservation of typed goal claims, their root slots, their separate spines, and any relations already established by supplied evidence. It does not need to become a general-purpose relationship-discovery engine.

**Multi-Object is an optional relation-analysis consumer when at least three genuinely distinct frozen objects are in scope.** The objects need not all be actors or goals. They can include goal claims, bearers, target objects, artifacts, roles, requirements, constraints, stages, systems, or other relevant objects. Do not pad a two-object problem with artificial objects. A direct typed relation analysis is appropriate below Multi-Object's minimum arity.

The handoff is a separation of responsibilities, not a mandatory dependency: Goal supplies stable object packets and evidence; Multi-Object analyzes relations under an admitted domain provider; the host decides whether those findings affect a separate alignment assessment. Goal does not import Multi-Object or silently claim its findings.

Cross-object relations are evidence-bearing claims. Lexical similarity, analogy, co-occurrence, or usefulness alone does not establish a relation. A pairwise finding does not establish global relation closure, and a different full-joint result does not by itself prove an irreducible higher-order residual.

#### 8.2.1 Multi-Object handoff contract

The native Multi-Object object packet is `FrozenObject(object_id, semantic_type, scope, target, primitives, dependencies, role, outputs, open_coordinates)`. The Goal-to-Multi-Object adapter must map the relevant GoalFrame objects into this shape without changing their identities or collapsing intentional-object types.

The handoff must preserve these distinctions:

- object identity and semantic type;
- relation participants/endpoints, where the relation type has them;
- relation direction and symmetry;
- the evidence-support set for each finding;
- source-span provenance and the declared relation vocabulary;
- unresolved coordinates and the completeness/search basis.

In the current native EvidenceRuleProvider, a relation proposition is represented by an opaque SemanticLiteral atom plus an explicit polarity. The host/provider is responsible for canonical atom identity. A directional relation must preserve endpoint order; a symmetric relation may use a canonical participant ordering. The native engine does not parse arbitrary natural language or infer the atom's meaning.

The Multi-Object specification defines a finding's support S as the frozen objects whose admitted evidence supports that finding. The EvidenceRuleProvider derives this support from the object IDs cited by source spans and preserves inclusion-minimal support alternatives. This support set is not the same thing as the route's full object scope, and it must not be casually substituted for a relation's endpoint list. A finding may have singleton support even when discovered by a pair or joint route.

A higher-order residual is support-relative. It requires completed independent joint and lower-order closures, at least three supporting objects, and a warranted non-reducibility challenge against the admitted proper-subpackage composition basis. A three-endpoint proposition alone does not establish a higher-order residual. If support is insufficient, a route is incomplete, or the reducibility challenge is incomplete, preserve OPEN_REDUCIBILITY. Conflicting signed claims remain CONFLICT.

The GoalFrame result and the Multi-Object result retain separate status fields. A closed Goal recovery can coexist with OPEN relationship analysis. If the declared task requires relationship closure for a separate alignment judgment, that alignment remains OPEN without erasing the recovered goal roots.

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

This intersection is not automatically a new goal. It is a relation result about the declared group. Not every goal belongs in a common intersection. A resume's designed purpose may contribute to an applicant's goal and an employer's decision process without being a third actor goal that must be jointly satisfied in the same outcome domain. A role requirement may be a constraint or gate. The relation type and its evidence determine the appropriate treatment.

## 9. Alternatives considered

| Alternative | Advantages | Defects | Disposition |
|---|---|---|---|
| A. Run the existing single-goal function once per actor and aggregate externally | Minimal code change; preserves current native function | Host must invent and maintain slot identity; no native per-slot ambiguity; cross-slot provenance and relations can drift | Retain as a compatibility fallback, not the target architecture |
| B. Add `slot_id` to GoalCandidate and return per-slot results | Smallest native extension; preserves four-coordinate GoalObject | Does not by itself provide a coherent frame, focal-goal projection, or cross-spine relations | Viable implementation increment |
| C. Add GoalFrame / GoalFrameResult with slot-indexed recovery, separate spines, and relation-ready object packets | Integrates the existing specification's goal frontier, active goals, spine family, authority and provenance; distinguishes within-slot ambiguity from across-slot plurality while leaving relation discovery to an optional consumer | More extensive contract and regression work; host still owns candidate generation and relation evidence | **Preferred candidate** |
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
- preserve an explicit focal-goal projection where applicable, without forcing every frame to have one;
- attribute each goal/purpose to a typed bearer and authority source;
- preserve evidence and constraints per slot.

Protected behaviours include existing single-goal results, plurality fail-open within one slot, ID conflict detection, source authority, constraint separation, procedure independence, and no claim of achievement from recovery.

RTC cannot issue a native GAIN disposition from this review. Its current implementation requires a frozen comparison basis, exact objective vectors, continuation admission, and protection evidence. Those measurements have not been supplied or independently verified. The candidate remains a plausible strict-improvement successor, not a certified gain.

### 10.2 Multi-Object

Multi-Object is a strong optional fit for the relationship-analysis part of this design. Its boundary and qualification state matter.

The current native `run_multiobject` orchestration requires at least three distinct `FrozenObject` packets and a provider implementing seven operations:

1. independent full-joint generation;
2. every required pair route;
3. lower-order pair synthesis;
4. reducibility challenge for every joint finding;
5. evidence-triggered view discovery;
6. analysis of each admitted triggered view;
7. typed reconciliation.

For n objects, the required unordered pair-route count is n(n-1)/2: three objects require three pairs; four require six; five require ten. The full-joint route is executed independently before pair results exist. Pair routes receive only their two frozen objects. Pair synthesis consumes pair findings and admitted lower-order rules, not the joint findings. The joint and lower-order results are reconciled only after their separate execution.

The frozen objects need not all be goals or actors. They may include goal claims, bearer entities, targets, artifacts, roles, requirements, constraints, process stages, systems, or other in-scope objects. No artificial object is added to satisfy the minimum arity.

**Provider boundaries**

- `DeclaredReferenceProvider` analyzes explicit source-reference edges, shared reference targets and cycles. It does not establish semantic dependency, causation or genuine higher-order meaning from static references.
- `FiniteRelationProvider` analyzes a finite, complete, explicitly declared relation table. It is appropriate for a finite relation domain with explicit domains and provenance, not arbitrary prose.
- `EvidenceRuleProvider` evaluates a finite explicit signed fact/rule ledger, validates exact quoted source spans, preserves proof provenance and challenges whether joint findings are derivable from lower-order evidence. It is the closest existing native starting point for a source-grounded goal-relation adapter, but it is not a natural-language interpreter.

The EvidenceRuleProvider boundary is explicit: text interpretation, atom identity, rule validity and domain completeness are host admissions. Its `complete` flag is an explicit caller attestation, not something the engine proves. One source is required for each frozen object. Exact source spans establish provenance of the admitted facts/rules; they do not establish that the host's semantic interpretation or rule is true. The provider's pair and joint routes are dataflow-isolated computations over the same admitted ledger, not independent empirical sources.

**Finding identity and support**

The native `RelationFinding` carries a finding ID, support, relation type, grounds and evidence. Support is the evidence-support set defined by the Multi-Object model; in EvidenceRuleProvider it is derived from cited source identities and minimized by inclusion. It is not automatically the endpoint list encoded by a relation proposition. If a relation's participants or direction are material, the host/provider must preserve them in a canonical atom or an explicitly typed sidecar. The engine does not infer endpoint semantics from the relation-type label.

The higher-order residual gate is deliberately stronger than "joint-only." The joint and lower-order closures must be complete, the finding must have support from at least three frozen objects, and the provider must warrant non-reducibility under the declared proper-subpackage composition basis. Insufficient support or an incomplete challenge remains OPEN_REDUCIBILITY. Pairwise findings are not global closure. A three-way endpoint list is not by itself proof of a higher-order residual.

**Relation vocabulary and views**

Existing relations such as SUPPORTS, CONSTRAINS, CONTRADICTS, REQUIRES, CONTRIBUTES_TO, PRODUCES, GOVERNED_BY, VALIDATES, ENABLES and MUTUALLY_CONSTRAINS may be relevant. Direction, symmetry, endpoint semantics, support, evidence and failure conditions must be defined. A new relation type requires its own semantics and licensing conditions.

The EvidenceRuleProvider currently returns no triggered semantic views; no extra view analysis is inferred from its presence. FiniteRelationProvider has a bounded projection-rank view for its exact declared-table domain. Additional view expansion is admitted only when a provider supplies a documented discriminator and the native gate accepts it.

**Goal boundary**

Multi-Object is not a priority engine, stakeholder-welfare optimizer, authority adjudicator or goal selector. It does not decide which goal prevails. It discovers/tests relation claims on a declared basis and preserves conflicts and uncertainty. Goal recovery, relation analysis and goal alignment remain distinct outputs.

The earlier three-object comparison of the problem, specification and implementation was an analytical comparison, not a native Multi-Object run for a real GoalFrame. The current Multi-Object specification still marks full implementation qualification OPEN, despite existing bounded test receipts. No native Multi-Object execution is claimed in this candidate.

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

The candidate has a typed finite domain, per-slot candidate sets, per-slot admission, an optional focal-goal selector, separate spines, relation-ready object packets, and explicit OPEN states. Relation discovery is a separate optional responsibility.

The central mathematical correction is to partition candidates by slot before counting distinct recovered goals. The existing global count over all distinct GoalObjects is insufficient for a multi-slot frame.

The joint-satisfaction formula is conditional on common-domain mappings and a declared joint-satisfaction policy. It cannot be applied to every goal in a frame.

A native Show Me the Math assessment has not been run. The current implementation requires a complete package and environment mapping; this review has not supplied a verified realizer or proof witnesses for all candidate obligations.

### 10.5 ICC

ICC is suitable for coordinating a later bounded investigation. Its native code accepts host-supplied read-only capabilities and callbacks. It does not import the specialized tools, discover a ChatGPT tool registry, or call connected services merely because their names appear in a capability list.

A real adapter is required for each invocation. The host remains responsible for evidence truth, semantic interpretation, candidate generation, action ranking, and authorization. ICC can account for actual calls and completion reviews once those adapters exist.

No native ICC run is claimed here.

## 11. Independent finite model check

The earlier independent prototype tested the basic slot-partition rule with thirteen fixtures. That result remains bounded to those fixtures.

A second independent Python reference-model pass was performed for this v1.2 revision. It did not import, execute or modify the repository's Goal or Multi-Object code. It exercised 122 assertions across:

- 32 cross-domain typed-position fixtures;
- 30 goal-frame recovery and structural checks;
- 32 additional attribution, relation and evidence checks;
- 19 hostile handoff and admission checks;
- 9 minimal-support and lower-order closure checks.

**Result: 122/122 independent reference-model assertions passed.**

### 11.1 Cross-domain typed-position fixtures

| Domain | Fixture | Expected disposition |
|---|---|---|
| Employment | Applicant's career outcome | INDEPENDENT_SLOT |
| Employment | Same applicant's financial outcome | INDEPENDENT_SLOT |
| Employment | Employer's vacancy outcome | INDEPENDENT_SLOT |
| Employment | Resume as evidence-bearing artifact | NON_GOAL_CONTEXT |
| Employment | Teaching role's standing responsibility | STANDING_OBJECT |
| Product design | Product owner's launch outcome | INDEPENDENT_SLOT |
| Product design | Product's independently specified designed function | INDEPENDENT_SLOT |
| Product design | User's accessibility outcome | INDEPENDENT_SLOT |
| Product design | Safety requirement | CONTROL_OBJECT |
| Software systems | Platform reliability objective | INDEPENDENT_SLOT |
| Software systems | Subsystem latency target decomposed under reliability | SPINE_NODE |
| Software systems | Latency metric | SAME_ROOT_DIMENSION |
| Software systems | System invariant | CONTROL_OBJECT |
| Software systems | Maintenance duty | STANDING_OBJECT |
| Software systems | Test-suite validation | CONTROL_OBJECT |
| Research | Research question | INDEPENDENT_SLOT |
| Research | Method used to answer the question | NON_GOAL_CONTEXT |
| Research | Publication deliverable | INDEPENDENT_SLOT |
| Research | Dataset as evidence | NON_GOAL_CONTEXT |
| Education | Learner mastery outcome | INDEPENDENT_SLOT |
| Education | Teacher's standing responsibility | STANDING_OBJECT |
| Education | Assessment gate | CONTROL_OBJECT |
| Education | Curriculum artifact | NON_GOAL_CONTEXT |
| Service process | Organization's service outcome | INDEPENDENT_SLOT |
| Service process | Process stage under the service outcome | SPINE_NODE |
| Service process | Eligibility gate | CONTROL_OBJECT |
| Negotiation | Party A's negotiated outcome | INDEPENDENT_SLOT |
| Negotiation | Party B's negotiated outcome | INDEPENDENT_SLOT |
| Negotiation | Shared agreement under an evidenced collective bearer | INDEPENDENT_SLOT |
| Time horizon | Near-term milestone as a descriptor | SAME_ROOT_DIMENSION |
| Time horizon | Independently governed long-term outcome | INDEPENDENT_SLOT |
| Cross-domain | Mixed goal-and-gate statement | COMPOSITE_REQUIRES_DECOMPOSITION |

Each INDEPENDENT_SLOT fixture assumes evidence of a distinct governing question, satisfaction condition and relevant authority/lifecycle boundary; the label is not assigned from object type or bearer identity alone. The fixtures demonstrate that the proposed partition is not based on a closed actor list. The same bearer may have multiple slots; distinct bearers may have separate slots; non-person purposes remain representable; and dimensions, methods, controls and standing duties retain their typed roles.

### 11.2 Structural and relationship checks

The independent model also checked:

- same-slot rival root candidates remain OPEN;
- multiple evidence candidates for one root preserve support without creating plurality;
- distinct slots coexist even when they share a bearer or have identical GoalObject signatures;
- root candidates are not confused with decomposed spine nodes;
- required and optional slots behave differently;
- zero, one and multiple focal slots are representable;
- an unresolved relationship result does not erase a closed Goal recovery;
- relationship-required alignment remains OPEN while the goal roots remain recovered;
- a shared outcome does not collapse distinct bearer-specific GoalObjects;
- similar wording alone does not establish a shared-goal relation;
- directionally reversed relation claims remain distinct;
- exact source-span checks reject mismatched or out-of-bounds quotes;
- all-pairs counts follow n(n-1)/2;
- incomplete pair coverage and insufficient higher-order support remain OPEN_REDUCIBILITY;
- explicit signed conflicts remain CONFLICT rather than being erased by negation-as-failure;
- incomparable minimal evidence supports are preserved.

### 11.3 Limits of this model check

These 122 assertions test a proposed reference model and declared synthetic fixtures. They do not test natural-language interpretation, host candidate-generation completeness, the repository's production Goal implementation, a native Multi-Object provider run, or global semantic completeness. The fixture labels and expected classifications were explicit inputs to the reference model. This is design-level counterexample checking, not a production certification or a native tool receipt.

### 11.4 Existing repository evidence

The main-branch baseline remains single-goal. The research branch adds recover_goal_frame and recover_goal_frame_configured, per-slot recovery, separate spine topology, independent relationship/alignment receipts, and a lossless adapter to Multi-Object FrozenObject. The existing recover_goal and recover_goal_configured entry points remain unchanged.

The Multi-Object specification records historical bounded verification of its native orchestration and providers, including a 205/205 cumulative test receipt and a 187-test baseline. That is repository-recorded historical evidence, not a fresh execution in this research turn. Full Multi-Object implementation qualification and general semantic-provider qualification remain OPEN.

An isolated local Python harness passed 60/60 unit-level Goal/GoalFrame cases before the native provider integration test was added. It reconstituted the existing Goal candidate/recovery contract and used a structural FrozenObject stand-in. Repository CI run [47875134300](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47875134300) then passed on Python 3.12 and 3.13: all 61 Goal/GoalFrame tests, including native EvidenceRuleProvider handoff, and all 22 Multi-Object regression tests passed on each version.

## 12. Required regression and qualification programme

The research branch now implements and locally exercises a bounded subset of this programme. The following remain qualification obligations, not claims already satisfied:

1. Exact legacy single-goal equivalence.
2. Same-slot rival candidates remain OPEN.
3. Multiple closed slots coexist without global plurality failure.
4. Identical goal signatures in separate slots remain separate.
5. One bearer can have multiple distinct slots.
6. Different bearers cannot be merged by matching target wording.
7. Reused candidate IDs with changed slot or claim semantics return CONFLICT.
8. Unknown slot references fail the declared admission rule.
9. Focal selection is explicit; unresolved additional focal slots prevent scalar projection.
10. Non-person bearer purposes remain distinct from subjective intention.
11. Missing evidence or authority remains OPEN.
12. Optional context does not silently block a required focal frame.
13. Required context does block frame closure when unresolved.
14. Candidate-ID inventory matching is not presented as generator completeness.
15. Slot inventory matching is not presented as exhaustive goal discovery.
16. Goal-like objects remain distinct from constraints, gates, invariants, validation tasks and standing mandates.
17. Artifact, process or system purpose is not attributed as conscious agent intent.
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
28. Existing configured wrapper and MT-gate behaviour remains protected.
29. Host-generated candidates and semantic providers remain explicit external responsibilities.
30. Real-task cases preserve goal bearers, target objects, designed purposes, assigned functions, requirements, constraints and authority.
31. Non-employment holdout cases establish that the model is not specific to job applications.
32. Root-candidate recovery remains separate from spine-node decomposition.
33. Ambiguous split/merge partitions remain OPEN and preserve alternatives.
34. GoalObject.X remains one evidenced bearer referent.
35. A shared-goal relation requires evidence beyond matching target wording.
36. Relationship analysis, goal recovery and alignment assessment retain separate status fields.
37. Multi-Object relation support is not conflated with route scope or participant encoding.
38. A higher-order residual requires at least three supporting objects and a completed non-reducibility challenge.
39. Multi-Object is not invoked for fewer than three genuinely in-scope objects.
40. EvidenceRuleProvider source spans, signed facts, rule admission and completeness attestation remain explicit host responsibilities.
41. A focal slot is required; optional context cannot be designated as the frame's focal root.
42. Every spine parent edge carries an explicit nonempty evidence reference.

The current new suite covers slot recovery, required/optional scope, candidate identity, focal projection, root/spine separation, evidenced parent edges, topology, relation receipts, alignment gating, Multi-Object packet adaptation, configured MT gating, and an end-to-end native EvidenceRuleProvider handoff using exact source spans, all six pair routes, independent full-joint analysis, synthesis and reducibility. Source-backed natural-language partition fixtures, real-domain provider runs, full hierarchy sufficiency, and complete semantic holdouts remain OPEN.

The test programme also retains negative controls: false bearer attribution; a resume or system purpose treated as subjective intention; an employer's goal treated as user authority; two goals forced into a parent-child relation; one goal split into artificial slots by its dimensions; a shared goal duplicated without evidence; a pairwise result promoted to a higher-order conclusion; and an incomplete relation provider claiming joint compatibility.

## 13. API and migration strategy

The implementation is additive and now exists on the research branch.

1. Preserve GoalObject, its four-coordinate semantics and the existing single-goal recover_goal behaviour.
2. Introduce GoalSlot and GoalFrame with explicit question identity, authority reference and evidence-based partition status.
3. Group root candidates by slot and recover each slot through the existing recover_goal function.
4. Keep decomposed GoalSpineNode records separate from root candidates.
5. Return zero/one/many focal projections without inferring focal status from order.
6. Preserve frame identity/version, relation objects and supplied typed relation claims.
7. Keep relationship, hierarchy, alignment and goal-recovery statuses separate.
8. Preserve the configured MT prerequisite through recover_goal_frame_configured.
9. Expose to_multiobject_frozen_objects as an optional, lazy, lossless packet adapter; Goal does not automatically run Multi-Object.
10. Keep host candidate generation, evidence extraction, authority, relation interpretation and provider completeness attestation explicit.
11. Preserve all legacy single-goal tests and run the new GoalFrame suite alongside the Multi-Object baseline.
12. Promote beyond the bounded implementation only after source-backed domain and provider qualification.

Public entry points are recover_goal_frame(frame), recover_goal_frame_configured(frame, mt_receipt), and to_multiobject_frozen_objects(frame). They live in the existing Tools/goal.py module. This is not a separate tool and does not change the legacy single-goal function signatures.

The research branch contains the implementation and tests. Goal Specification 2.16 records the native contract. Core and ICC remain unchanged; main remains unchanged pending merge of PR #3.

## 14. Open decisions

The following items remain genuinely unresolved:

- Final evidence thresholds and adjudication rules for split-versus-merge partition decisions; the 122 reference-model assertions do not validate natural-language interpretation.
- Whether a bounded provider can propose slot partitions or whether the host must supply every partition candidate.
- Whether a future multi-bearer shared-claim bundle is worth adding; until then, bearer-specific GoalObjects remain separate and may be related by evidence.
- Final claim-mode vocabulary and its mapping to the existing intentional-object ontology.
- How to represent a goal claim whose bearer, source authority, target referent and responsible role are different entities without changing G.
- Whether optional contextual slots can carry provisional frontiers without affecting focal recovery.
- Which relation claims Goal merely preserves and which optional Multi-Object analysis is authorized to discover and reconcile.
- Whether relation closure is required for the goal-recovery task, a separate alignment task, or neither.
- Which source-grounded provider is adequate for each real domain; EvidenceRuleProvider is a bounded starting point, not autonomous semantic discovery.
- How to encode relation participants, direction and symmetry in canonical atoms or typed sidecars while preserving Multi-Object support semantics.
- How the historical D36_C and same-level Goal/Architect recursion contracts apply to multiple independent spines.
- Whether the richer cross-stage carrier in Goal §9 already supplies the correct result schema or needs a narrower native projection.
- Which historical source contract is authoritative where recovered sources differ.

These questions remain open and limit stronger semantic or cross-domain certification. They do not erase the bounded native frame implementation; the host/provider boundary and OPEN states preserve the unresolved work.

## 15. Recommended next sequence

1. Confirm the Goal Specification 2.16 commit receives the configured Python 3.12/3.13 regression run.
2. Merge PR #3 after the final branch head has successful Goal, GoalFrame and Multi-Object checks.
3. Build source-backed GoalFrame packets for employment, product design, software, research, education and service-process holdouts.
4. Extend the native Multi-Object handoff from the synthetic four-object ledger to source-backed employment, product-design, software and research GoalFrames. Preserve every pair route, independent joint route, synthesis, reducibility, source support, conflict and OPEN handling.
5. Complete Architect's review of separate spines and typed cross-spine relations.
6. Complete Show Me the Math's formal package and counterexample review.
7. Freeze same-job RTC comparison and protection evidence; do not issue GAIN without them.
8. Use ICC only when real read-only adapters and independent completion review are available.
9. Reassess the remaining claim-mode, shared-bearer and source-authority questions against real cases.

The bounded GoalFrame implementation and its repository regression tests are complete. These remaining steps qualify its semantic reach; they are not reasons to leave the bounded implementation unfinished.

## 16. Execution truth and change record

| Activity | Result |
|---|---|
| Personal-Tools source inspection | Read-only baseline at main commit recorded above |
| Goal Python | Additive GoalFrame implementation on research branch |
| Goal regression tests | 48 new GoalFrame tests added; existing Goal test file unchanged |
| Goal Specification | Version 2.16 on research branch |
| Multi-Object | Specification, implementation and tests inspected; no native provider run for a real GoalFrame |
| Independent reference-model checks | 122/122 bounded synthetic assertions passed |
| Isolated local Python harness | 60/60 unit-level Goal/GoalFrame cases passed; reconstituted Goal contract and FrozenObject structural stand-in |
| Repository CI | Run 47875134300 passed on Python 3.12 and 3.13; 61 Goal/GoalFrame and 22 Multi-Object tests passed on each |
| Pull request | PR #3 open, targeting main |
| Core or ICC | Unchanged |
| Main branch | Unchanged |
| Public runner use | Standard GitHub-hosted runners on the public repository |
| Paid/private/self-hosted runner minutes | Not used |

This document remains a research candidate, not a mathematical proof or full semantic certification. The native implementation is bounded to explicit frame inputs, per-slot recovery, declared spine topology, typed relation packet adaptation, and separate receipts. Natural-language interpretation, exhaustive discovery, full hierarchical sufficiency, source-backed provider adequacy, and alignment truth remain OPEN.

## 17. Sources and provenance

The following source files define the current baseline and the boundaries of this candidate:

- [Goal Specification 2.16](https://github.com/thytabakman-jpg/Personal-Tools/blob/research/goal-reconceptualization-candidate-v1/Documentation/Tool%20Specifications/Goal%20Specification.md)
- [PR #3](https://github.com/thytabakman-jpg/Personal-Tools/pull/3)
- [GoalFrame repository CI](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47875134300)
- [Goal Python implementation](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tools/goal.py)
- [Goal regression tests](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Tests/test_goal.py)
- [GoalFrame regression tests](https://github.com/thytabakman-jpg/Personal-Tools/blob/research/goal-reconceptualization-candidate-v1/Tests/test_goal_frame.py)
- [GoalFrame public CI workflow](https://github.com/thytabakman-jpg/Personal-Tools/blob/research/goal-reconceptualization-candidate-v1/.github/workflows/goal-frame-tests.yml)
- [Goal Frame Cross-Domain Qualification v1.1](https://github.com/thytabakman-jpg/Personal-Tools/blob/research/goal-reconceptualization-candidate-v1/Documentation/Goal%20Frame%20Cross-Domain%20Qualification%20v1.1.md)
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
