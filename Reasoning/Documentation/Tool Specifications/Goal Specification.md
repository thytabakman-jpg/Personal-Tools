# Goal Specification

## Practical orientation

**Bounded object and file reviews.** For a bounded object review, keep the requested target separate from the context that gives it purpose. Inspect the actual object and the nearest governing outcome, real consumers/callers, and any load-bearing constraints; use only the context needed to resolve its role. A support file (test, validator, configuration, documentation) is an instrument unless its improvement is the user's actual outcome. Recover why the object exists, what broader outcome it contributes to, and when its job is already satisfied. Existing checks and restrictions are evidence or methods, not automatically requirements. Preserve the user's target and scope; broader context informs the review but does not authorize a broader audit or new obligations. Prefer no change when the object already serves its purpose. Missing nonmaterial context is not a new execution gate.

**Question:** What outcome is requested?

**Example:** A request to inspect a draft may aim to establish readiness, rather than simply read a file. Separate desired outcomes from instruments.

**Native starting points:** `Tools.goal.goal_capability_guide`, `Tools.goal.recover_goal`, `Tools.goal.recover_goal_frame`, `Tools.goal.recover_goal_task`.

**Inputs:** Grounded candidate goals or frame evidence, including authority and unresolved alternatives.

**Interpretation boundary:** CLOSED_RELATIVE concerns the admitted goal frame, not the achieved outcome or execution authority.

**Transfer exercise:** If an audit is requested but the candidate describes deployment, which goal coordinate changed?

**Related tools:** Plan chooses routes; Verify checks outcome evidence. These are optional routes, not required invocations.


## Relevant object and reference recovery

Conversational Goal recovery owns identifying material referents in the user's goal, even when the user does not know their names, identities or locations. Files are one instance of a general capability; other instances include folders, repositories, sites, deployments, people, accounts, records, tools, tasks, events, concepts and physical objects. Object types use an open vocabulary. A locator can be a path, URL, record ID, defining source or other resolvable reference; do not fabricate a physical or digital location for an abstract object.

For object-dependent tasks the host sets `objects_required=True` and binds `discover_objects(sources, goal_result, previous_report)` in `recover_goal_task`. The provider identifies needs and uses available, authorized search, listing, metadata and content inspection. It returns cumulative `GoalReferentInventory` records with a declared search scope and coverage, sources searched, needs (typed object, role, requiredness), and candidates (identity, locator, version when known, disposition, access state and relevance evidence). Search can continue in bounded rounds. If recovered material changes goal interpretation, use the existing source-recovery/context hooks and recover the goal on the expanded basis. A need is one referent identity; enumerate members where the goal requires a collection.

Roles distinguish TARGET, EVIDENCE, CONTEXT, RESOURCE, CONSTRAINT and INSTRUMENT. MATCH identifies the intended object; RELATED can help locate it but cannot satisfy the need. UNKNOWN preserves ambiguity and REJECTED records eliminated alternatives. Different identities or versions remain ambiguous; multiple locators of one evidenced identity and version may be retained. A match of the wrong type is invalid. Identity resolution does not imply read access, authority to mutate, or actual goal satisfaction.

Task output includes `relevant_objects`, `object_resolution` (scope, coverage, candidates, needs, unresolved identities and access gaps) and the original goal contract. Required unresolved identities or open coverage return OPEN for referent resolution and prevent Plan and ICC from proceeding on that result; explicit material referents without a provider remain NOT_ASSESSED and also block continuation. Non-object tasks can declare an empty complete-relative inventory. The host investigates first and reports a precise blocker when available routes are exhausted. The native tool does not independently access storage or prove semantic completeness; judgments remain host-attested. Access gaps are reported separately from identity resolution for downstream route assessment.

The file-only API (`discover_files`, `assess_goal_files`, `relevant_files`, `file_resolution`) remains a compatibility adapter and projection of this single generic engine, not a parallel resolution system. Goal resolves referents; Plan chooses execution routes; Architect assesses structure; Multi-Object assesses relations among resolved objects; Verify tests outcome evidence.


### Host connection for referent discovery

For a conversational request, use the host's actual authorized file search, file read, repository lookup, calendar, task or other relevant connector. First identify required referents from the recovered goal; discover candidates, inspect evidence, and continue search where ambiguity matters. Pass the real observations to `Core.goal_host.make_discovery(search_host)` for an in-process provider, or run `python -m Core.goal_host < observations.json` in the portable runtime for a native assessment of a host's connector findings. The JSON keys are needs, candidates, searched, scope and coverage, with field names from GoalReferentNeed and GoalReferentMatch. Keep data local to the authorized host; never post private search receipts to the public Personal-Tools repository. A chat host lacking connector access reports OPEN and does not manufacture an observation. The bridge does not itself grant connector access or automate the host's semantic judgments.

## Goal application extension

[Goal Applications v1](../Goal%20Applications%20v1.md) documents twelve lenses on Goal's existing semantic job. Four additive native operations (`audit_goal_change`, `audit_goal_trace`, `audit_goal_evidence`, `audit_goal_portfolio`) classify declared coordinate changes, incidence, admitted witnesses and goal-pair reviews. Preserve independent verification, joint sufficiency and semantic interpretation as OPEN. Existing recovery, GoalFrame and configured preflight interfaces are unchanged. The finite regression and collaboration fixture evidence is documented in the extension.


Version: 2.20 | Status: general referent resolution added; qualification pending; prior status: bounded native dependency assessment added; 466 scoped local tests passed on the combined current source candidate; distribution refresh OPEN. Prior qualification: six source-backed domain fixtures and optional native Goal/Architect/Show Me the Math/Raise the Ceiling/ICC composition pass on Python 3.12/3.13; full natural-language partition recovery, semantic hierarchy and global completeness remain OPEN.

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
14. [Multi-root GoalFrame extension and qualification](#14-multi-root-goalframe-extension-and-qualification)
15. [Source-backed cross-domain qualification](#15-source-backed-cross-domain-qualification)

## 1. Identity and intentional architecture
<a id="1-identity-purpose-and-scope"></a>

### 1.1 Identity and definition

GOAL, the governing-goal recovery and formalization tool.

### 1.2 Purpose and problem

Prevent solution-first reasoning and ambiguity about what is being pursued.

### 1.3 Governing goal and goal type

The goal-bearing evidence and candidates; recover the actual governing target and a typed, evidence-grounded contract for the declared task and authority basis; success is relative, justified recovery or a faithful OPEN/CONFLICT result when recovery is not determinate. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

Separate the user’s desired outcome from the examined object's intrinsic job; alignment is evaluated on a declared common outcome domain, not assumed (§5).

### 1.5 Roles and responsibilities

Own semantic goal recovery and its result contract; the host supplies evidence and candidates, Architect evaluates organization, and a controller (if present) owns ascent/reentry (§9).

### 1.6 Scope and applicability

Typed goal-like material or sufficiently decomposed composites; distinguish the independent and historical configured profiles.

### 1.7 Non-goals and ownership boundaries

Choosing methods, authorizing mutation, proving target achievement and automatically requiring a controller are outside this job.

### Contract detail and recovered foundations

Recover the actual governing target and its success conditions independently of any proposed solution, available tool, plan or current architecture. Distinguish what is being accomplished from how, why, under what constraints and by what evidence accomplishment is established. A goal may be a deliverable, epistemic or capability target, or another separately typed goal-bearing object. Do not confuse a standing mandate, gate or maintenance obligation with an achievement goal.

GOAL recovers and formalizes; it does not authorize mutation, choose a method, prove goal achievement, or silently promote a local milestone to global completion. Architect consumes the recovered contract to evaluate organization and improvement.

### Standalone synthesis candidate

Distinguish three levels: (1) the goal as a semantic object; (2) the evidenced recovery of that object, including unresolved alternatives; (3) the goal contract used by a consumer to evaluate achievement and admissible action. These are not three competing definitions of a goal. The four-coordinate semantic object and richer typed return in §5 are complementary candidate levels, not asserted historically identical. Historical configured wrappers are evidence of protected behaviour; they are not prerequisites for independent use in Personal-Tools. A tool can recover a goal with supplied evidence without invoking an ICC, a mandatory controller, Architect or another tool. Where evidence is incomplete the tool returns a partial contract, never invented closure.

Separate the user's governing intent from the job intrinsic to the object under examination. The former answers what the user wants to accomplish with the object; the latter answers what that object exists to accomplish. They may coincide, constrain one another, conflict, or be unrelated. Neither is inferred solely from the other. §5 gives an initial joint-satisfaction model. This is a new synthesis proposal, not a claim of exact historical recovery.

### Recovered source passage: 1. Root correction

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “1. Root correction”. Historical model; not reconciled or adopted by this recovery pass.*

GOAL no longer accepts an untyped prose statement as a coherent goal object.

The historical direct edge

```text
CANDIDATE PROSE -> GOAL
```

is RETIRED.

The current entry path is:

```text
INTENTIONAL OBJECT TYPING
-> GOAL only for GOAL_LIKE content or the goal-bearing coordinates of an explicitly typed COMPOSITE
-> AUTHORITY / ACTIVATION
-> GOAL SPINE where applicable
-> COMPLETION MONITORING
-> ARCHITECTURE
```

Authoritative typing basis:
[INTENTIONAL_OBJECT_ONTOLOGY.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md)

Historical prerequisite decision recovered and promoted into current semantics:
[IC_GOAL_PREREQUISITE_ARCHITECTURE_DECISION_001_2026-09-24.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/IC_GOAL_PREREQUISITE_ARCHITECTURE_DECISION_001_2026-09-24.md)

<a id="recovered-take-2-model-1-governing-identity"></a>
<a id="recovered-take-5-model-1-governing-identity"></a>

### Recovered Take-2 and Take-5 model: 1 Governing identity

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “1 Governing identity”. Historical candidate or predecessor contract; no synthesis or current promotion.*

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “1 Governing identity”. Historical candidate or predecessor contract; no synthesis or current promotion.*

For protected job J and basis K:

```
FullMath_(J,K)(GOAL)
=
<N_GOAL,W_GOAL,G_GOAL,P_GOAL,L_GOAL>
```

This package specializes the current
`architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md`.

GOAL is a governing-goal recovery operator. It does not manufacture goal
candidates from arbitrary prose and it does not authorize object mutation.

### Recovered historical model: GOAL_FULL_MATH_RECOVERY_002_2026-09-26 — 1. Recovered job

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_FULL_MATH_RECOVERY_002_2026-09-26.md), “1. Recovered job”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Recover the actual target and the exact success/completion condition for the current task independently of a proposed plan, preferred answer, downstream architecture, or tool sequence.

GOAL does not own the support architecture for an already-typed goal. That is Goal Spine.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 2A. Goal umbrella contract

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “2A. Goal umbrella contract”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

`ARCHITECTURAL_TERMS.yaml` treats `goal` as a controlled human-facing umbrella term.

For subtype-sensitive operations, the umbrella resolves through this ontology:

`goal -> intentional_object_type`.

A bare use of `goal` is permitted when the statement applies across the relevant
intentional/control types or when context has already frozen one unique typed
referent. Lifecycle, completion, priority, dependency, and permitted-action rules may
not be inferred from the bare word, a G0/G1/G2 label, parent/child placement, or
membership in `GOALS.yaml`.

When the subtype materially matters and cannot be resolved, preserve
`TERM_TYPE_OPEN` rather than silently selecting ordinary goal semantics.

The portfolio-wide derived resolution surface remains
`INTENTION_ARCHITECTURE_REGISTRY.yaml`. Existing canonical goal wording remains unchanged unless `GOAL_CHANGE_POLICY.md` separately authorizes a substantive mutation. Operational type correction is governed by this ontology and may supersede stale classification when the target meaning is preserved.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A — 3. Usage audit

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/goal/research-web/target-identity-and-typing/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A.md), section “3. Usage audit”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Repository usage currently applies "goal" to several different kinds of object:

1. strategic research target;
2. research question;
3. production/deliverable objective;
4. publication track;
5. maintenance objective;
6. generated-project container;
7. infrastructure objective;
8. benchmark/control item;
9. parent label in a goal graph;
10. shorthand for "what counts as done."

These uses are not extensionally identical.

Some are genuine goals of different kinds.
Some are questions that specify information sought.
Some are controls or containers.
Some are means or constraints.
Some are completion criteria.

Therefore GOAL cannot be defined merely by any one existing label class.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

A justified goal contract or faithful unresolved alternatives on the declared basis; do not conflate recovery with satisfaction of the recovered goal.

### 2.2 Completion and reopening criteria

Reopen when material goal, scope, authority or evidence changes; hierarchical/configured closure has additional claim-specific obligations (§8, §11).

### 2.3 Constraints

Grounded admission, valid typing, procedure independence for nonconstitutive methods and separately declared path/evidence constraints.

### 2.4 Invariants

Preserve goal identity, candidate plurality, authority, evidence and the distinction between recovery and actual achievement.

### 2.5 Optimization objectives

No invented ranking of rival goals; better recovery means stronger justified coverage and clarity without changing the target; no universal scalar order adopted.

### 2.6 Authority and gates

Recovery does not authorize activation or mutation; configured receipt requirements apply only to the corresponding configured claim.

### Contract detail and recovered requirements

### Success and completion

Relative closure is not proof of actual goal accomplishment. Full hierarchical closure additionally requires a governing anchor, applicable same-level GOAL/Architect pairs, reconciliation and resolved reentry. Missing prerequisites remain OPEN.

### Protected requirements

- Grounded admission, explicit authority, nonempty goal coordinates and evidence.
- Goal distinct from method, constraints, success evidence, optimization and nonconstitutive mechanisms.
- Preserve plural admissible goals, conflicting IDs and incomplete evidence; no manufactured closure.
- Child success does not establish parent completion without warranted composition.
- Full configured claim requires robust MT execution evidence; an OPEN but genuine MT receipt can preserve unresolved residue. Configured recovery carries the admitted MT receipt's ordered `open_objects` as the immutable `GoalRecoveryResult.mt_open_objects` tuple, separately from goal coordinates and constraints. The tuple is empty for independent recovery and invalid MT receipts. It remains available on valid configured OPEN, CONFLICT and CLOSED_RELATIVE results; goal-relative closure does not close MT obligations.
- No unauthorized goal revision, mutation, invented evidence, or inference from hierarchy labels alone.
- No promotion of native-core success to full configured execution.

### Recovered source passage: 5. Protected distinctions

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “5. Protected distinctions”. Historical model; not reconciled or adopted by this recovery pass.*

GOAL must preserve:
- target != method;
- target != mechanism;
- target != success evidence;
- target != constraint;
- target != optimization objective;
- target != deliverable unless the deliverable itself is the typed target;
- local milestone != completion;
- child success != parent completion;
- hierarchy position != ontology.

<a id="recovered-take-2-model-5-protected-behavior-identity-p_goal"></a>
<a id="recovered-take-5-model-5-protected-behavior-identity-p_goal"></a>

### Recovered Take-2 and Take-5 model: 5 Protected behavior identity P_GOAL

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “5 Protected behavior identity P_GOAL”. Historical candidate or predecessor contract; no synthesis or current promotion.*

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “5 Protected behavior identity P_GOAL”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Tool-specific protected behaviors:

```
P_GOAL_specific =
{
 GOAL_EVIDENCE_GROUNDED_ADMISSION,
 GOAL_CONSTRAINT_SEPARATION,
 GOAL_OBJECT_X_T_I_SIGMA,
 GOAL_PLURALITY_FAIL_OPEN,
 GOAL_FULL_TOOL_IDENTITY
}
```

Common configured protections are inherited from the canonical tool manifest:
wrapper, closure, reentry, OPEN preservation, PTI, HF002 recurrence, and the full
configured invocation profile.

Protected result distinctions include:

```
goal != protected_constraints
```

```
plural_admissible_goals != one_selected_goal
```

```
missing_grounding != rejection_as_false
```

```
native_program_recovered != arbitrary_prose_candidate_generation_recovered
```

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 7. Goal-eligibility test

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “7. Goal-eligibility test”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For a current entry x, ask:

1. Is there a target state attributable to x?
2. Is there a satisfaction condition under which x can meaningfully become achieved,
   determined, or operational while retaining its identity?
3. Is x primarily a condition on other work rather than a target state?
4. Is x expected to remain active indefinitely?
5. Does x mix target, method, constraint, artifact, and maintenance semantics in one
   statement?
6. Does changing x require a different state machine from its current siblings?
7. Does its present parent relation describe dependency, control, preservation,
   production, or merely historical grouping?

Answers 3-5 trigger control/standing/composite review rather than automatic treatment as
an ordinary goal.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 9. Priority rule

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “9. Priority rule”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Priority operates over actionable candidates/frontiers, not over every intentional or
control object as peers.

Constraints, invariants, and gates normally filter or license candidate moves.
Maintenance and routing objects generate work when their trigger conditions fire.
Standing mandates define continuing responsibility.
Goal-like targets and bounded operational tasks can supply prioritized frontier items.

A control object can still become urgent, but its urgency is derived from violation,
blocking, regression, dependency leverage, or risk rather than from pretending it is a
peer terminal objective.

### Recovery closure: material OPEN coordinates

*Recovery provenance: [transfer-006](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-006). Source qualifications retained; no implementation certification follows.*

The typing receipt, typed target, determinate completion predicate, protected invariants and constitutive meaning, scope, authority, reopen conditions and recovery evidence are required for a closure claim. Merely naming a material unresolved coordinate OPEN does not discharge it: withhold closure of that coordinate and every dependent claim. Relative closure of the resolved portion is distinct from full goal recovery, hierarchical closure and actual achievement. This qualifies the older historical wording permitting explicitly OPEN coordinates; it does not retroactively certify that historical procedure. Type first, recover the goal second.

## 3. Inputs, outputs and state

### Inputs and admission

Supply the target material and its evidence, source authority, scope, represented parent relationships, proposed candidates and known constraints. Before recovery, type materially distinct intentional objects. Decompose composites into target, constitutive dimensions, constraints, evidence, supporting states, optimization objectives, mechanisms and control obligations where applicable. Only goal-bearing coordinates enter goal recovery. Return TYPE_OPEN when unresolved typing is result-sensitive.

The Take-5 native interface takes GoalCandidate records: candidate_id, GoalObject, constraints, evidence, grounded, authority_typed, determinate_enough. The host is responsible for actual evidence extraction and candidate generation; arbitrary prose is not a validated native input. Configured Take-5 GOAL also requires a genuine robust-MT preflight receipt with the correct identity, profile, gate, admissible status and evidence.

### Outputs

Return goal status, active goal (if determined), admitted/rejected candidate IDs, active candidate IDs, distinct constraint sets, evidence and blocker. The richer intended result also exposes typed goal trace, success criteria, invariants, scope, authority, reopening conditions and unresolved coordinates. Report what remains unverified and the evidence needed to resolve it.

For multiple independently governed root questions, the additive GoalFrame API supplies a frame identity/version, typed GoalSlots, slot-attributed root candidates, separate spine nodes, a frozen relation-object registry, supplied relation claims, and separate relationship/alignment receipts. The single-goal APIs remain unchanged. See §14.

### Recovered source passage: 2. Entry typing

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “2. Entry typing”. Historical model; not reconciled or adopted by this recovery pass.*

For candidate intentional material X, type each materially distinct clause/object before goal recovery.

```text
kappa_I(x) in {
  DELIVERABLE_OBJECTIVE,
  EPISTEMIC_TARGET,
  CAPABILITY_TARGET,
  OPERATIONAL_TASK,
  VALIDATION_TASK,
  CONSTRAINT,
  INVARIANT,
  GATE,
  STANDING_MANDATE,
  MAINTENANCE_OBLIGATION,
  ROUTING_WATCH,
  COMPOSITE
}
```

A bare G0/G1/G2 label, GOALS.yaml membership, hierarchy position, document heading, or use of the word "goal" never supplies ontology.

Goal compatibility is a separate classification from primary type. Under the authoritative ontology, GOAL_LIKE includes DELIVERABLE_OBJECTIVE, EPISTEMIC_TARGET, CAPABILITY_TARGET, and a bounded OPERATIONAL_TASK when its completed state is itself intended. VALIDATION_TASK functioning as test control, constraints, invariants, gates and standing responsibilities retain their own control semantics. A capability target can itself concern a method; procedure independence protects that target rather than excluding it.

When typing is result-sensitive and unresolved, return TYPE_OPEN.

### Recovered source passage: 3. Composite rule

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “3. Composite rule”. Historical model; not reconciled or adopted by this recovery pass.*

A COMPOSITE may not pass into ordinary GOAL recovery as one undifferentiated target.

Decompose enough to distinguish at minimum:
- target / desired state;
- constitutive dimensions;
- constraints;
- success evidence;
- supporting states;
- optimization objectives;
- mechanisms;
- control/standing obligations where present.

Only goal-bearing coordinates enter ordinary GOAL recovery. The associated constraints, evidence and other typed attachments remain part of the recovered contract or its supporting record without becoming achievement targets.

### Recovered source passage: 7. Entry admissibility

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “7. Entry admissibility”. Historical model; not reconciled or adopted by this recovery pass.*

#### Admission requirements

Admission establishes permission to attempt recovery, not that recovery is complete. GOAL entry passes only when:
- a TypeReceipt exists;
- GOAL_LIKE content is identified, or a COMPOSITE has sufficient typed decomposition;
- non-goal controls remain outside ordinary achievement semantics;
- unresolved alternatives remain plural/OPEN;
- no mechanism or available tool defines the target by availability.

#### Rejection conditions

Fail closed when:
- candidate prose is passed directly without typing;
- a constraint, invariant, gate, validation task, standing mandate, maintenance obligation, or routing watch is silently treated as an achievement goal;
- G0/G1/G2 position is used as ontology;
- a mixed statement is accepted as one goal because it is convenient.

## 4. Mathematical foundations

The native model uses the four-coordinate goal G, typed candidates, evidence, authority and distinct constraint sets. The richer typed result uses GT, Succ, Inv, Scope, Auth, Reopen, Open, Witness and TypeReceipt as defined in §5. Neither model treats constraints or methods as goal coordinates.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 2. Governing principle

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “2. Governing principle”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Entity typing precedes relation typing and hierarchy interpretation.

For each registered intentional/control object x, record a candidate type

  kappa_I(x) -> K_I

before inferring what parent, dependency, priority, completion, or spine semantics apply.

G0/G1/G2 remains a positional or historical label unless a separate typed relation
establishes stronger semantics.

Operational typing may be corrected without rewriting a goal's ID, wording, target, scope, or user intent.

A typing correction changes which lifecycle/control semantics apply. It is not a substantive goal rewrite when the protected intentional content remains invariant.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 3. Primary intentional/control types

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “3. Primary intentional/control types”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### DELIVERABLE_OBJECTIVE

A satisfiable target whose achievement centrally consists in an artifact or product
existing at a declared quality/completion threshold.

Normal lifecycle:
OPEN -> IN_PROGRESS -> ACHIEVED, with later regression/reopen possible.

#### EPISTEMIC_TARGET

A question, proposition family, characterization problem, or evidential determination
whose success consists in establishing the strongest licensed answer under a declared
scope.

Normal lifecycle:
OPEN -> PARTIAL / BLOCKED -> BOUNDED_RESULT or DETERMINED -> REOPENED when evidence or
scope changes.

#### CAPABILITY_TARGET

A target ability, method, protocol, process, or reusable competence to be developed and
validated.

Normal lifecycle:
UNAVAILABLE / FORMATIVE -> OPERATIONAL -> VALIDATED, with regression/revision possible.

#### OPERATIONAL_TASK

A bounded action or transformation whose completion advances another intentional
object. Examples include reconstruct, compare, verify, close a source gap, or execute a
declared analysis.

Normal lifecycle:
PENDING -> ACTIVE -> COMPLETE / BLOCKED / SUPERSEDED.

#### VALIDATION_TASK

A bounded test of an object, claim, method, result, or capability against a declared
basis. It is separated from the target being validated.

Normal lifecycle:
UNRUN -> RUNNING -> PASSED / FAILED / OPEN / INCONCLUSIVE.

#### CONSTRAINT

A condition admissible work, evidence, inference, artifact, or successor must satisfy.
Constraints are evaluated, not "achieved" in the ordinary goal sense.

Normal semantics:
candidate/process/result -> SATISFIES / VIOLATES / NOT_APPLICABLE / OPEN.

#### INVARIANT

A property, distinction, protected result, or identity condition that must remain true
across specified changes or operations.

Normal semantics:
HOLDS -> PRESERVED or REGRESSED; explicit reopen or authorized revision can change the
protected basis.

#### GATE

A condition whose satisfaction licenses progression, promotion, release, publication,
activation, or another state transition.

Normal semantics:
CLOSED / OPEN / PASSED / FAILED / PENDING_EVIDENCE.

#### STANDING_MANDATE

An indefinitely continuing responsibility or program function that does not normally
terminate by becoming "achieved."

Normal lifecycle:
ACTIVE -> PAUSED / RETIRED / SUPERSEDED.

#### MAINTENANCE_OBLIGATION

A continuing duty to keep a state, artifact, benchmark, registry, or capability within
declared bounds.

Normal semantics:
SATISFIED -> DRIFT / VIOLATED -> REPAIRED. Completion is not terminal.

#### ROUTING_WATCH

A continuing detection, routing, or transfer responsibility.

Normal semantics:
ACTIVE with individual detected items receiving separate dispositions. The watch itself
normally closes only by retirement or supersession.

#### COMPOSITE

A single current statement that materially combines two or more primary types whose
different semantics affect completion, priority, dependency, or mutation.

COMPOSITE is a diagnosis, not a preferred final design. A composite can remain intact
when the combination is genuinely load-bearing, but migration must make its internal
typed roles explicit.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 4. Goal compatibility

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “4. Goal compatibility”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

The audit uses a separate goal-compatibility field.

GOAL_LIKE:
- DELIVERABLE_OBJECTIVE
- EPISTEMIC_TARGET
- CAPABILITY_TARGET
- bounded OPERATIONAL_TASK when the task itself is an intended completed state

CONTROL_LIKE:
- CONSTRAINT
- INVARIANT
- GATE
- VALIDATION_TASK when it is functioning primarily as a test control

STANDING:
- STANDING_MANDATE
- MAINTENANCE_OBLIGATION
- ROUTING_WATCH

COMPOSITE:
- statements spanning materially different lifecycle semantics.

Goal compatibility is analytical metadata only. It does not remove an object from
GOALS.yaml or alter canonical authority without GOAL_CHANGE_POLICY.md approval.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 5. Secondary roles

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “5. Secondary roles”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

An object can have secondary roles without becoming several authoritative objects.

Initial secondary-role vocabulary:
- deliverable
- research_question
- construction
- comparison
- source_closure
- validation
- publication_readiness
- quality_control
- methodological_constraint
- scope_constraint
- preservation
- benchmark
- production
- routing
- maintenance
- transfer
- synthesis
- application

A secondary role never overrides the primary lifecycle semantics.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 6. Typed relation vocabulary

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “6. Typed relation vocabulary”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Parent/child is not assumed to express the actual load-bearing relation.

Candidate intentional/control relations include:

- REQUIRES
- CONTRIBUTES_TO
- PRODUCES
- CONSTRAINS
- GOVERNED_BY
- PROTECTED_BY
- VALIDATES
- TESTS
- ENABLES
- GATES
- MAINTAINS
- PRESERVES
- ROUTES_TO
- INSTANTIATES
- APPLIES_TO
- DERIVES_FROM
- COMPOSES_WITH
- MUTUALLY_CONSTRAINS

Hierarchy can coexist with these relations but does not substitute for them.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A — 2. Recovered prior work

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/goal/research-web/target-identity-and-typing/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A.md), section “2. Recovered prior work”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Existing repository work already establishes several durable distinctions.

From PD_GOAL_ARCHITECTURE_PDAUDIT_2026-09-21:
- goal identity asks what research object or success condition is being pursued;
- program architecture is distinct from goal identity;
- current state is distinct from goal identity;
- priority control is distinct from goal identity;
- a candidate goal must have a research object, success condition, and failure state
  not already fully captured elsewhere.

From GOAL_SPINE_AUDIT_PROTOCOL:
- the formal audit object is O_g = <T_g, S_g, I_g, Omega_g, C_g, A_g>;
- T_g is the goal target;
- S_g is the dependency spine;
- I_g contains indices needed to interpret the target;
- Omega_g contains unresolved result-sensitive coordinates;
- C_g is the success/completion condition;
- A_g contains authority/provenance/mutation constraints.

Therefore the protocol already treats the spine, unresolved coordinates, and authority
metadata as analytically separable from the goal target.

From PD_G0_GOAL_SPINE_HM001_AUDIT_2026-09-22:
- goal != dependency spine != spine-growth process != ceiling/audit method.

From PROGRAM_ARCHITECTURE_CANDIDATE:
- goal identity answers what is being pursued;
- program architecture answers how goals relate and what must be preserved;
- current state answers where work stands;
- priority control answers what runs next.

The missing step is a minimal concept of goal that explains these distinctions.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A — 4. Candidate semantic decomposition

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/goal/research-web/target-identity-and-typing/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_A.md), section “4. Candidate semantic decomposition”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For portfolio-control purposes, a goal requires enough information to answer four
questions:

1. OBJECT: what bearer, project object, state, result, artifact, capability, or
   relation is being pursued?
2. TARGET: what change, property, result, or state concerning that object is intended?
3. INDEX: under what scope/task/domain/population/regime is that target interpreted?
4. SATISFACTION: what would make the target count as achieved rather than merely
   progressed toward, attempted, or approximated?

Candidate operational representation:

G = <X, T, I, Sigma>

where:

- X is the object/bearer of pursuit;
- T is the intended target condition or transformation;
- I is the interpretation/scope index;
- Sigma is the satisfaction relation or achievement criterion.

This tuple is an audit representation, not a claim that every natural-language goal
must literally expose four separate clauses.

A project goal is an action-guiding control object because it makes some indexed
states/results count as success and thereby constrains rational move selection.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B — 7. Goal versus neighboring objects

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/validation-and-applications/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B.md), section “7. Goal versus neighboring objects”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### Goal versus target

TARGET is the desired property/change/state.

GOAL is the control object that fixes the target relative to an object and indices and
makes achievement evaluable.

A target can therefore be a component of a goal without being the entire goal.

#### Goal versus research question

A research question specifies an information gap.

An epistemic goal specifies the state in which that information gap is resolved to the
required standard.

Question:
"What epistemic grounds, if any, are available...?"

Goal:
"Establish the strongest warranted answer to what epistemic grounds, if any, are
available..."

The question can remain open while the goal remains active.

#### Goal versus success condition

The success condition Sigma evaluates whether the goal has been achieved.

It is part of an operational goal representation but is not identical to the target.

This distinction matters when the target is intensional and the evidence required to
certify it can change.

#### Goal versus completion condition

Completion can include administrative, evidential, publication, handoff, or closure
requirements that are not constitutive of the substantive target.

Therefore:

goal success != project/workstream closure in general.

#### Goal versus constraint

A constraint restricts admissible realizations, paths, evidence, representations, or
operations.

Some apparent constraints are actually goal-internal indices or success predicates.

Operational classification test:

1. Hold the intended object and target fixed.
2. Vary the candidate condition.
3. Ask whether a state violating that condition can still instantiate the same target.
4. If yes, the condition is external to goal identity and functions as a constraint,
   method, quality rule, delivery rule, or governance rule.
5. If no because the condition changes what counts as target success, it belongs
   inside X/T/I/Sigma rather than in the external constraint set.

#### Goal versus deliverable

A deliverable is an artifact to be produced.

It can be:
- a means for communicating a substantive goal;
- evidence that a goal was achieved;
- or a distinct production goal in its own right.

"Produce a paper" is therefore not automatically the substantive research goal.

#### Goal versus project identity

A project can preserve identity through a bundle of:
- one or more goals;
- protected constraints/invariants;
- fixed cases;
- provenance;
- audience or publication commitments.

Project identity is therefore broader than a single goal.

#### Goal versus spine

The spine is the load-bearing dependency structure required to achieve or establish
the goal.

Goal identity determines what the spine is relative to.

The spine does not define the goal merely by being necessary for it.

#### Goal versus ceiling

A ceiling is an ordering or frontier over admissible same-goal successors.

Ceiling raising presupposes a sufficiently stable goal identity because "gain" is
goal-relative.

A purported ceiling raise that changes X/T/I/Sigma is candidate goal change or project
change, not automatically improvement of the same goal.

#### Goal versus priority

Priority selects which admissible move/goal to pursue next.

It does not alter the identity of the goals being compared.

#### Goal versus result/state

The result is the current attained epistemic or constructed state relative to the
goal.

The same goal can survive many successive results.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B — 8. Constraint taxonomy

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/validation-and-applications/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B.md), section “8. Constraint taxonomy”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

To prevent another Canonical G0 bundle, distinguish at least:

1. IDENTITY CONDITIONS
   Conditions without which the success state is a different goal.
   These belong inside X/T/I/Sigma.

2. PATH / METHOD CONSTRAINTS
   Restrictions on how the target may be pursued.

3. EVIDENCE / WARRANT CONSTRAINTS
   Standards for what licenses a claim that Sigma is satisfied.

4. REPRESENTATION / DELIVERY CONSTRAINTS
   Required artifact, format, audience, or interface conditions.

5. GOVERNANCE CONSTRAINTS
   Mutation, approval, ownership, provenance, and authority rules.

6. RESOURCE / ENVIRONMENT CONSTRAINTS
   External limits such as source access, time, tools, or data.

7. PROJECT-IDENTITY INVARIANTS
   Fixed-case or historical commitments that preserve the current project's identity
   even when the abstract substantive goal could be pursued another way.

Do not collapse all seven into "goal."

### Goal decomposition relation vocabulary

*Recovery provenance: [transfer-009-c](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-009-c). Source qualifications retained; no implementation certification follows.*

The primary containment relation is DECOMPOSES_INTO (parent to child). Other typed links are CONTRIBUTES_TO (child to requirement or goal), COVERS (child or retained-parent work to constitutive dimension), INHERITS (ancestor constraint to descendant applicability), DEPENDS_ON (not necessarily nesting), SHARES_RESOURCE_WITH (lateral coordination), EVIDENCES (proof of satisfaction), REALIZES_VIA (mechanism), and OPTIMIZES (quality criterion, not automatically a goal). The graph view distinguishes their semantics rather than representing all as containment.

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

### Candidate unified semantics

Let a goal be G=(X,T,I,Sigma), where X identifies the bearer, T the intended target, I the interpretation index and Sigma the satisfaction relation on outcomes admissible to that interpretation. G is not the entire recovery result. Let C=(G,Inv,Scope,Auth,Reopen,Open,Witness,TypeReceipt) be a recovery contract with the goal's version in its identity. Succ is the operational predicate induced by Sigma on the declared scope with the relevant constitutive requirements; the bridge between Sigma and Succ must be specified, not assumed. Path constraints, evidence for recovery, evidence of satisfaction, and authority remain separate attachments with explicit types. The richer return can be viewed as a candidate elaboration of G, not a replacement for the goal concept.

Let Y denote the admitted evidence and K the admission and authority basis. Recovery first generates or receives candidate typed goals; it classifies candidate evidence, preserves conflicting IDs and returns equivalence classes only under a justified semantic comparison. A singleton class of admitted complete candidates licenses relative recovery closure only if the required recovery obligations are evidenced; it never establishes that the actual outcome satisfies Sigma, nor that the candidate generator is globally exhaustive. Preserve plural or ambiguous candidates rather than inventing a ranking. If two candidates share G but differ in relevant constraints or authority, retain the distinct contract attachments and reconcile separately.

#### User intent and object purpose

For a user goal G_u and a target object's purpose G_o, use typed alignment maps pi_u and pi_o into a common outcome domain W only when an evidenced mapping exists. Define, for a fully specified satisfaction basis, U={w in W : Sigma_u(pi_u(w))}, O={w in W : Sigma_o(pi_o(w))}, and F={w in W : applicable protected constraints hold}. The joint feasible satisfaction region is J=U intersect O intersect F. Preserve U and O independently. A witnessed element of J establishes joint feasibility on the represented basis; a proof of J being empty establishes incompatibility on that basis; missing evidence, incomplete mappings or an unsearched domain yield OPEN. The intersection is not necessarily the new goal: user authority determines whether object purpose is protected, may be changed, or is merely descriptive. Do not conflate user intent, object purpose, admissible methods or an externally imposed constraint. The domain, alignment, constraint semantics and source authority are explicit obligations. This is an initial formalization to test, not a proven universal reduction of intention.

### Recovered source passage: 4. GOAL job

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “4. GOAL job”. Historical model; not reconciled or adopted by this recovery pass.*

After typing, GOAL recovers the actual governing target and exact success/completion contract independently of a proposed plan, mechanism, preferred answer, architecture, artifact, or available tool.

For basis K:

The recovered GOAL_K(Y) signature is displayed earlier in §5; this source supplies the field interpretation below.

where:
- GT = versioned goal trace;
- Succ = success/completion predicate;
- Inv = protected invariants / constitutive meaning;
- Scope = target boundary;
- Auth = authority/mutation boundary;
- Reopen = reopen/supersession conditions;
- Open = unresolved goal coordinates;
- Witness = evidence for recovery;
- TypeReceipt = intentional-object typing receipt that licensed GOAL entry.

Interpretation of the carrier: GT identifies the intended target and its version; Succ evaluates candidate outcomes against that target and Scope, preserving Inv. Witness supports recovery of the contract; evidence for actual satisfaction of Succ is a separate downstream obligation. Auth bounds permitted actions; Reopen specifies when the frozen basis ceases to license the same contract; Open records unresolved coordinates rather than supplying their values. A recovered contract alone authorizes neither activation nor mutation nor an achievement verdict.

<a id="recovered-take-2-model-2-native-semantics-n_goal"></a>
<a id="recovered-take-5-model-2-native-semantics-n_goal"></a>

### Recovered Take-2 and Take-5 model: 2 Native semantics N_GOAL

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “2 Native semantics N_GOAL”. Historical candidate or predecessor contract; no synthesis or current promotion.*

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “2 Native semantics N_GOAL”. Historical candidate or predecessor contract; no synthesis or current promotion.*

```
N_GOAL
=
<Type_GOAL,Dom_GOAL,Cod_GOAL,State_GOAL,Graph_GOAL,Adm_GOAL,Obs_GOAL>
```

#### Type

```
Type_GOAL = GoverningGoalRecovery
```

#### Domain

A candidate carries:

```
c
=
<CandidateID,G,Constraints,Evidence,Grounded,AuthorityTyped,DeterminateEnough>
```

with:

```
G=<X,T,I,Sigma>
```

Protected constraints remain outside the four-coordinate goal object.

#### Codomain

```
Cod_GOAL
=
GoalRecoveryResult
```

with terminal semantic status in:

```
{CLOSED_RELATIVE, OPEN, CONFLICT}
```

#### State

The native core is deterministic and has no hidden mutable state:

```
State_GOAL = supplied candidate tuple
```

Cross-run/controller state is owned by the configured wrapper/controller, not by
`runtime/goal.py`.

#### Admission

```
Admissible_GOAL(c)
iff
CandidateID(c) != empty
and Evidence(c) != empty
and Grounded(c)
and AuthorityTyped(c)
and DeterminateEnough(c)
and X(c),T(c),I(c),Sigma(c) are nonempty.
```

This is the executable specialization of the recovered Goal-Math predicate:

```
Goal(E)
=
ND{g : Grounded(g,E) and AuthorityTyped(g) and DeterminateEnough_J(g)}
```

No scalar ranking is introduced by the runtime.

#### Native transition graph

Let `A` be the admitted candidate set after exact candidate-ID conflict checks.

```
|A| = 0
=> OPEN(NO_ADMISSIBLE_GOVERNING_GOAL)
```

Group admitted candidates by exact `G=<X,T,I,Sigma>`.

```
|Goals(A)| = 1
=> CLOSED_RELATIVE(active_goal)
```

```
|Goals(A)| > 1
=> OPEN(PLURAL_GOVERNING_GOALS)
```

Reusing one `CandidateID` for materially different candidate semantics gives:

```
CONFLICT(GOAL_CANDIDATE_ID_CONFLICT)
```

Multiple evidence-bearing candidates may support one goal. Their constraint sets
and evidence remain separately observable rather than being silently collapsed.

#### Observables

```
Obs_GOAL
=
<status,
 active_goal,
 active_candidate_ids,
 constraint_sets,
 admitted_candidate_ids,
 rejected_candidate_ids,
 blocker,
 evidence>
```

### Recovered historical model: GOAL_FULL_MATH_RECOVERY_002_2026-09-26 — 2. Historical goal contracts recovered from prior work

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_FULL_MATH_RECOVERY_002_2026-09-26.md), “2. Historical goal contracts recovered from prior work”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

#### G0 goal contract

G0 = <T,C,P,Gamma>

T = target.
C = completion criteria.
P = protected meaning/result.
Gamma = reopening conditions.

Interpretation:
A goal is not just a sentence. It binds a target to completion criteria, protected meaning, and the conditions that reopen an apparent completion.

#### FT task contract

FT = <J*,O,M,C,Sigma>

J* = user/governing goal.
O = object set / target boundary.
M = requested mode.
C = completion gate.
Sigma = supersession/reopening condition.

Related distinctions recovered:

Executed(a) != Advances_FT(a) != Completes_FT(S).

A completed action is not automatically progress, and progress is not automatically completion.

Typed effect candidate:

TE(Delta) in {DIRECT, BLOCKER_REMOVAL, SUPPORT, META_ONLY, NONE}.

The exact historical implementation of this effect classifier is not treated as current primitive GOAL mathematics unless the current job requires it.

#### Historical unified success witness

G* = <F,M,V,P,R,D,L,A>

Success(G*) iff F and M and V and P and R and D and L and A.

The eight letter expansions remain unrecovered from the available historical evidence.

Therefore their conjunction is preserved, but no semantic names are invented for F,M,V,P,R,D,L,A.

### Recovered historical model: GOAL_FULL_MATH_RECOVERY_002_2026-09-26 — 3. Current FullMath identity

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_FULL_MATH_RECOVERY_002_2026-09-26.md), “3. Current FullMath identity”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

For protected job J and basis K:

FullMath_GOAL = <N_GOAL,W_GOAL,G_GOAL,P_GOAL,L_GOAL>.

#### Native semantics N_GOAL

Type:
goal-recovery / completion-contract reconstruction relation with set-valued OPEN output when evidence underdetermines the goal.

Input:

Y = <X,S,J0,K,E,A,B>

X = target/referent or candidate target.
S = current reconciled state.
J0 = supplied/requested objective language, possibly incomplete.
K = representation/evidence/admission basis.
E = admitted evidence.
A = authority constraints.
B = OPEN/BLOCKED/CONFLICT state.

Output:

GOAL_K(Y)
=
<GT,Succ,Inv,Scope,Auth,Reopen,Open,Witness>

GT = versioned GoalTrace / recovered target identity.
Succ = success/completion predicate.
Inv = protected invariants.
Scope = object/task boundary.
Auth = authority/mutation boundary.
Reopen = conditions that invalidate apparent completion.
Open = unresolved goal coordinates/discriminators.
Witness = evidence linking the reconstruction to request/state.

Admissibility:
- current referent/state sufficiently identified or explicitly plural;
- evidence/provenance basis typed;
- unresolved alternatives remain OPEN/plural;
- no plan/tool is allowed to define the goal merely by being available.

Protected observable:
whether two candidate goal reconstructions change success, protected meaning, scope, authority, reopening, or justified continuation.

#### Procedure-independence law

For downstream procedures P1,P2 not constitutive of the target:

GOAL_K(Y | P1) ~=_(goal,K) GOAL_K(Y | P2).

A material procedure-dependent change is GOAL_LEAKAGE unless P1/P2 produce new admitted evidence that changes Y.

### Branching goal model: formal refinements

*Recovery provenance: [transfer-009](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-009); [transfer-009-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-009-b); [transfer-009-d](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-009-d); [transfer-010-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-010-b). Source qualifications retained; no implementation certification follows.*

Use the existing branching contract in §8A as the single substantive home for topology, six reconciliation obligations and the typed-box view. In notation, G = (V,E_p,E_x), with goal-node set V, rooted acyclic single-primary-parent edges E_p, and typed lateral edges E_x. At node g retain target, S_g (success), D_g (constitutive requirements), K_g (applicable inherited constraints), version/freeze/authority, evidence and unresolved coordinates. FIT includes constitutive requirements and admissible realization, not just wording; CONTRIBUTION is not entailed by compatibility; INHERITANCE permits only authorized scoped exceptions. For an AND decomposition, a candidate implication is K_p ∧ S_c1 ∧ … ∧ S_cn ⇒ S_p, conditional on parent-retained obligations; for each certified OR route i with child set C_i, the corresponding obligation is K_p ∧ (∧_{c∈C_i} S_c) ⇒ S_p, conditional on parent-retained obligations, with that route individually covering unretained dimensions. The singleton-route case reduces to K_p ∧ S_ci ⇒ S_p. Mixed routes use an explicit formula. A mode may remain OPEN. These are proof obligations, not tautologies. The existing §8 contract preserves sibling conflict, ancestor propagation, alternative achievement, leaf status and semantic-witness requirements. Edge/composition dispositions are PASS, OPEN, BLOCKED or CONFLICT; PASS is not proof merely because a receipt exists.

## 6. Mathematical justification

For nonconstitutive procedures P1 and P2, goal recovery remains equivalent relative to the same admitted basis. A material change caused by method alone is goal leakage.

These are distinct source contracts. The second is a target requirement for future integration, not an assertion that the current native port implements it.

Formal proof of procedure independence and hierarchical sufficiency beyond the stated basis remains OPEN.

For the joint-satisfaction candidate in §5, nonempty intersection supplies exactly a witness to all three set-membership conditions; no inference of attainability is licensed unless W is a justified feasible outcome domain. If W is only a represented possibility domain, the result is possibility rather than executable feasibility. A counterexample to automatic parent sufficiency is a parent requiring both a delivered product and an independent validity witness, with children covering only the product. Even unanimous child success does not establish the omitted obligation. OR coverage must be checked route-wise, not over the union.

### Recovered source passage: 6. Procedure independence

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “6. Procedure independence”. Historical model; not reconciled or adopted by this recovery pass.*

For downstream procedures P1 and P2 that are not constitutive of the target:

```text
GOAL_K(Y | P1) ~=_(goal,K) GOAL_K(Y | P2).
```

A material procedure-dependent change is GOAL_LEAKAGE unless new admitted evidence changes Y.

### Recovered historical model: GOAL_FULL_MATH_RECOVERY_002_2026-09-26 — 6. Protected behavior/proof identity P_GOAL

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_FULL_MATH_RECOVERY_002_2026-09-26.md), “6. Protected behavior/proof identity P_GOAL”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Protected witnesses:
G1 recover target before architecture/plan selection.
G2 distinguish target from method.
G3 distinguish success from milestone/executed action.
G4 bind goal to current/versioned referent.
G5 preserve protected meaning/invariants.
G6 preserve authority boundaries.
G7 preserve reopening/supersession conditions.
G8 preserve unresolved goal ambiguity as OPEN/plural.
G9 procedure choice does not silently rewrite the goal.
G10 observer bootstrap follows ASSERT and is nonmutating.
G11 material goal change invalidates dependent work.
G12 one successful action does not imply Completes_FT.

Closure:
relative GOAL closure requires a typed target, completion predicate, protected invariants, scope, authority, reopen conditions, and no unresolved coordinate capable of changing the protected goal contract unless that coordinate is explicitly OPEN.

Counterexample family:
same requested words with different target identity/scope/completion/reopen conditions can require different continuations.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B — 9. Result-sensitivity tests

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/validation-and-applications/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B.md), section “9. Result-sensitivity tests”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### Change wording but preserve X/T/I/Sigma

Same goal, new representation.

#### Change method/path while preserving X/T/I/Sigma

Same goal under a changed constraint set, unless the method is itself target-defining.

#### Change artifact format while preserving substantive X/T/I/Sigma

Same substantive goal; potentially different dissemination/production goal.

#### Change scope/index I in a result-sensitive way

Goal identity changes or becomes a different indexed instance.

#### Change satisfaction criterion Sigma

Goal identity changes when the new criterion changes which admissible states count as
achievement.

#### Change current answer/result while preserving target

Same goal, new state of progress.

#### Change priority

Same goal.

#### Change ceiling dimension

Potentially same goal if the dimension is genuinely same-goal and preserves
X/T/I/Sigma; otherwise this is hidden goal drift.

## 7. Algorithms and complexity

1. Establish the object, scope, sources and authority; type the intentional material.
2. Recover plausible governing goals from admitted evidence independently of solutions; distinguish target, success, constraints, mechanisms and evidence.
3. Test admissibility; reconcile only evidenced equivalence; retain alternatives and conflicts.
4. Freeze the goal contract before architecture evaluation or transformation.

Complexity bounds for native candidate admission and reconciliation, including evidence representation costs, remain to be established.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 10. Goal-spine rule

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “10. Goal-spine rule”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Before constructing or reusing a goal spine:

1. freeze the authoritative current entry;
2. type the entry under this ontology;
3. determine whether goal-spine semantics are appropriate;
4. when the object is primarily a constraint, invariant, gate, maintenance obligation,
   validation task, routing/watch function, or standing mandate, use the corresponding
   control semantics rather than forcing a target-achievement spine;
5. preserve existing IDs and authority until any reclassification is separately
   approved.

A composite entry requires an internal typed decomposition before claims of spine
completeness or minimality.

## 8. Execution architecture

5. Where hierarchy is relevant, recover same-level goals and pair each with Architect. Ascend represented parents to a declared governing anchor; the depth is not fixed.
6. For branching goals, maintain a rooted acyclic primary-parent tree; represent lateral dependencies independently. For each child verify fit, contribution and inheritance; for siblings verify parent coverage, sufficiency/composition and interactions. Record parent-retained obligations. Unresolved sufficiency remains OPEN.
7. Reconcile local and governing contracts. Changed upstream goals invalidate affected downstream analysis. The controller owns ascent and reentry; GOAL owns goal recovery.

#### Recovered hierarchy refinements

[Typed nested-goal contract](https://github.com/thytabakman-jpg/Reaserch/blob/e01a5b8d277eedf7dffb71df7f9f8f9b8b20ecf1/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md), §§2, 4–6 and 8, supplies the following material refinements to the abbreviated branching rules. For OR decomposition, each admitted alternative route must individually cover all parent dimensions not retained at the parent; union coverage across alternatives does not establish sufficiency of any one. A leaf has no decomposition obligation; it does not thereby satisfy its goal. Propagate unresolved internal reconciliation through structural ancestors, preserving the distinction between unresolved decomposition and possible independent achievement. Inheritance is scope-sensitive: local constraints may strengthen child restrictions but may not silently weaken the governing parent. Positive structural receipts require witnesses; checking their presence is not checking their semantic truth. Goal mutation and approval remain external authority decisions. An AND/OR/formula relation is an explicit proof obligation, not a proof. These source-derived refinements are integrated into the standalone candidate; source-system validators and policy remain in their historical home.

Take-5 full configured identity includes native semantics, wrapper, geometry, protected behaviours and lineage (N,W,G,P,L); its configured geometry D36_C is six scopes by six mode faces, not 36 distinct native GOAL operators. Its recurrence is HF002 under FULL_CONFIGURED_HF2_V1, with closure, reentry and protected transition requirements. The Reaserch directed source-scope by target-scope surface is distinct; the cross-repository integration is unqualified.

### Recovered source passage: 8. Hierarchical recursion

*Source: [GOAL_TYPED_CURRENT_003_2026-10-07.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md), original section “8. Hierarchical recursion”. Historical model; not reconciled or adopted by this recovery pass.*

At each represented level:

```text
TYPE_i
-> GOAL_i^36
-> ARCHITECT_i^36
```

The [GOAL–Architect meta-recursion contract](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml) governs controller-owned ascent, reconciliation and same-level pairing. No pair is valid without the same-level TypeReceipt.

#### 8A. Typed nested-goal decomposition (branching extension)

A goal hierarchy may branch into sibling subgoals recursively, not merely form one local-to-governing-anchor chain. The readable *nested box* view is restricted to separately typed GOAL_LIKE nodes or goal-bearing coordinates of decomposed COMPOSITEs. Constraints, evidence, optimizations, mechanisms, and control obligations remain typed attachments, not nested goal nodes by default.

The primary decomposition relation is a rooted, acyclic tree (at most one primary parent per node). Lateral support, shared constraints, and dependencies are independent typed cross-links; position never supplies ontology.

##### Parent-child checks

Every primary child edge requires distinct recorded evaluations of:
- FIT: child compatible with frozen parent identity and applicable constraints;
- CONTRIBUTION: child has a warranted route to an identified parent requirement;
- INHERITANCE: scoped parent/ancestor constraints remain protected.

##### Sibling and composition checks

Every parent with multiple or materially subordinate children requires:
- COVERAGE of required parent dimensions, with explicit parent-retained obligations;
- a warranted COMPOSITION rule (AND, OR, or specified formula) linking child outcomes to parent success;
- SIBLING interaction review for collision and resource/assumption conflicts.

For a parent p with child set C(p), let F_p be its declared composition rule over child outcomes, and let R_p denote the parent-retained requirements. A sufficient completion witness establishes that F_p together with R_p and applicable inherited constraints entails Succ_p on the admitted basis. AND/OR over child statuses is not itself such a witness. Child success does not imply parent completion; even all child success does not imply parent completion absent a verified sufficiency/composition argument. Do not synthesize child goals merely to fill levels. Mark unknown fit, contribution, coverage, or composition OPEN rather than certifying completion.

##### Operational sources and authority

Operational contract:
[GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)

Structural runtime:
[Shared Tool System/Controllers and Runtime/Runtime Implementations/Reaserch Runtime/runtime/goal_nested_hierarchy.py](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Shared%20Tool%20System/Controllers%20and%20Runtime/Runtime%20Implementations/Reaserch%20Runtime/runtime/goal_nested_hierarchy.py) (checks topology, typing, and witness presence; does not prove semantic sufficiency).

The existing single-chain [Shared Tool System/Controllers and Runtime/Runtime Implementations/Reaserch Runtime/runtime/goal_architect_meta_recursion.py](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Shared%20Tool%20System/Controllers%20and%20Runtime/Runtime%20Implementations/Reaserch%20Runtime/runtime/goal_architect_meta_recursion.py) remains valid for a selected ancestor path. Branching reconciliation is an additional sibling-set check, not a replacement for same-level TypeReceipts or for the GOAL/Architect controller.

This operational clarification cannot auto-mutate canonical goals. Any substantive parentage, wording, target, scope, constitutive, or success-condition change still follows [GOAL_CHANGE_POLICY.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Research%20Operations/Repository%20Responsibilities/GOAL_CHANGE_POLICY.md).

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

Architect may consume the recovered contract when architecture analysis is selected. The host extracts evidence and generates candidates; configured execution additionally depends on the robust-MT preflight. The current module imports the shared execution profile constant from Core; the controller owns hierarchy ascent and reentry. See §§3 and 8.

### Recovered foundation: INTENTIONAL_OBJECT_ONTOLOGY — 8. Architecture rule

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Research%20Operations/Repository%20Responsibilities/INTENTIONAL_OBJECT_ONTOLOGY.md), section “8. Architecture rule”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

A project's intention architecture is not presumed to be one tree.

A project can contain:
- goal-like target hierarchies;
- orthogonal control objects;
- standing mandates;
- maintenance rails;
- validation relations;
- production/deliverable relations;
- cross-project routing relations.

A project-level representation may therefore be a typed graph with several views rather
than a strict goal hierarchy.

### Collective ownership and optional composition

A recovered goal is an output, not an obligation to invoke Architect or a controller. Any admissible user/host/provider evidence may support recovery; any consumer may use the resulting contract. Goal does not select tools, prescribe methods, evaluate organization, certify achievement or own a subsequent execution. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

<a id="reconciled-cross-stage-goal-control"></a>

### Reconciled cross-stage goal control

Keep TypeValidity separate from RecoverySupport: admissible shape is not evidence of the actual goal, and evidence of a candidate cannot silently redefine the typing rules. Candidate-generation completeness is a distinct independent obligation even when every expected ID in a declared frame is checked. The existing bounded inventory implementation does not supply that independent completeness certificate.

Recovering a candidate and authorizing it as active are distinct. In the historical configured pipeline, Activate(Recover(x)) can preserve competing candidates before authorization; Recover(Activate(x)) can merely reconstruct the preselected state, hiding alternatives. Do not presume these operations commute. If a permitted activation remains plural, associate each active goal g with its own applicable support structure S_g; do not merge their spines without a separate equivalence or composition witness. Goal Spine is a distinct semantic responsibility.

A candidate cross-stage carrier preserves the goal frontier, typed coordinates, authority, active goal(s), spine family, completion predicate, coverage, OPEN/conflict and provenance. Its identity trace retains bearer, target, interpretation, satisfaction relation, authority, provenance and version. Every downstream object refers to that same trace or an explicitly licensed successor trace, avoiding drift through locally valid handoffs. This is a candidate representation for optional composition, not a new tool, mandatory stage order or automatic activation.

Recovery provenance: [transfer-026](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-026), [transfer-027](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-027), [transfer-028](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-028), [transfer-029](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-029), [transfer-030](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-030), [transfer-031](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-031). Existing finite inventory evidence: [bounded Goal implementation](https://github.com/thytabakman-jpg/Personal-Tools/commit/d31bd4395e5d7c3bac45b3e497d49506f83435b9). General generation coverage and cross-stage semantic qualification remain OPEN.

### Goal retention during execution

`audit_goal_progress(governing=..., current=..., outcomes=..., constraints=..., intermediates=..., witnessed=..., claims_complete=...)` checks the frozen GoalObject against the current declared governing object at material plan changes and before a completion claim. Let O, C and I be disjoint declared outcome, constraint and intermediate ID sets, with O nonempty; W is the independently witnessed subset of their union. Goal drift is a changed governing object; a genuine authorized revision starts a new basis rather than silently substituting the objective. Missing outcomes O−W and unverified constraints C−W remain visible. A completion claim with either nonempty is PREMATURE_COMPLETION; otherwise incomplete work is OPEN. PASS_RELATIVE requires both sets empty and unchanged goal. Witnessed intermediate work cannot discharge an outcome merely by being successful. Exact object equality is structural; the host owns semantic identity, coverage, evidence and authorization. Complexity is linear in declared IDs apart from sorted reporting. This is an independent diagnostic, not an obligatory controller or a substitute for recovery.

## 10. Implementation correspondence

Local implementation: [Tools/goal.py](../../Tools/goal.py); shared constants: [Core/core.py](../../Core/core.py); local tests: [Tests/test_goal.py](../../Tests/test_goal.py).

Entry points: `recover_goal(candidates, *, expected_candidate_ids=None)`, `recover_goal_configured(candidates, mt_receipt, *, expected_candidate_ids=None)`, `recover_goal_frame(frame)`, `recover_goal_frame_configured(frame, mt_receipt)`, and `to_multiobject_frozen_objects(frame)`. The original single-goal APIs and MT gate remain unchanged. GoalFrame recovery is stateless and has no network dependency. The optional adapter imports Multi-Object lazily and only converts caller-declared frozen objects. Original single-goal native blob: `0d3df4ace948ad179da5079e56e553271b44e32b`.

Native single-goal admission and reconciliation map to `recover_goal`; its configured receipt gate maps to `recover_goal_configured`. Multi-root admission and per-slot recovery map to `recover_goal_frame`; its configured receipt gate maps to `recover_goal_frame_configured`. The adapter maps GoalFrameObject fields to the native Multi-Object FrozenObject shape. Host candidate generation, semantic typing, evidence interpretation, relation-provider execution, alignment adjudication and full hierarchy proof remain external responsibilities.

**Finite candidate inventory.** Let D be the supplied set of expected candidate IDs and O the IDs of the frozen input rows, including rows that later fail admission. The bounded receipt is `MATCHED_DECLARED_SET` iff both set differences `D - O` and `O - D` are empty. Otherwise the result is OPEN with both difference sets and no selected goal; conflicting content under a repeated ID retains its typed CONFLICT. With no D, inventory coverage is UNDECLARED and the bounded native calculation remains relative to supplied evidence. On a configured call blocked at MT, coverage is NOT_EVALUATED. This compares declared identities, not search completeness, authority or evidential support. For example, a fully inventoried ill-typed or unsupported row remains inadmissible, and an admissible candidate alone does not show that an omitted rival was examined. The caller owns the scope and justification of D; neither a match nor CLOSED_RELATIVE proves that all possible goals were generated.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Goal/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/goal.py`: `recover_goal, GoalCandidate` | `Tests/test_goal.py`: `test_no_evidence_remains_open`, `test_declared_inventory_uses_ids_before_admission` | OPEN — Missing evidence and pre-admission IDs are checked; source authenticity and candidate discovery remain open. |
| Goal/I02 | [§5](#5-mathematical-model) | `Tools/goal.py`: `recover_goal, GoalCandidate` | `Tests/test_goal.py`: `test_unexamined_alternative_blocks_declared_frame_only` | OPEN — Declared alternatives constrain closure; semantic goal inference remains open. |
| Goal/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/goal.py`: `recover_goal, GoalCandidate` | `Tests/test_goal.py`: `test_mt_gate_and_identity_conflict_are_preserved` | OPEN — MT gate and identity conflicts are preserved; provider semantic adequacy remains open. |
| Goal/I04 | [§11](#11-verification-and-evidence) | `Tools/goal.py`: `recover_goal, GoalCandidate` | `Tests/test_goal.py`: `test_all_small_id_frames_against_membership_oracle` | OPEN — Finite ID coverage checked independently; exhaustive candidate discovery remains open. |
| Goal/F01 | [§4](#4-mathematical-foundations) | `Tools/goal.py`: `recover_goal, GoalCandidate` | `Tests/test_goal.py`: `test_rejects_bare_text_expected_ids` | OPEN — Typed candidate/ID frame is bounded; recover and reconcile full historical assumptions. |
| Goal/F02 | [§5](#5-mathematical-model) | `Tools/goal.py`: `audit_parent_coverage` | `Tests/test_goal.py`: `test_all_two_dimension_routes_against_oracle` | OPEN — Parent coverage routes have a finite oracle; broader goal satisfaction semantics remain open. |
| Goal/F03 | [§6](#6-mathematical-justification) | `Tools/goal.py`: `audit_parent_coverage` | `Tests/test_goal.py`: `test_or_routes_do_not_borrow_each_others_coverage` | OPEN — Route separation has a counterexample witness; reconcile proof with the full historical model. |
| Goal/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/goal.py`: `recover_goal_configured` | `Tests/test_goal.py`: `test_missing_mt_is_not_bypassed` | OPEN — Configured gate is preserved; historical and open-domain generalization remains open. |

## 11. Verification and evidence

Guarded collaboration regression evidence: `Tests/test_integration.py:CollaborationRegressionTests` exercises objective substitution, intermediate-only closure, route dominance and unknown costs, stale outcome evidence, rejected planning actions and independent closure. Full scoped suite: 209/209 passed in ordinary local Python on the candidate derived from the 205-test v1.13 runtime; broader semantic qualification remains OPEN.


**Bounded execution receipt (CPython 3.13.5).** Two existing Goal tests passed; the cross-tool test also executes a host-supplied goal candidate and checks relative closure and the recovered contract. No claim of autonomous prose extraction or configured MT execution. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt. The bounded inventory also has tests that compare all small declared and observed ID sets, isolate typing and grounding from coverage, and check that an MT prerequisite or candidate-ID conflict cannot be bypassed. The MT witness fixture illustrates interface behaviour, not proof of an actual configured run.

### Standalone bootstrap acceptance obligations (not executed)

Use synthetic cases that distinguish the user's desired outcome from the object's function; an authorized redesign from an incompatible protected purpose; a method as an incidental proposal from a method that is itself the capability target; ambiguous alternatives from contradictory evidence; an OR route with missing coverage from a valid alternative; and recovery closure from actual achievement. Test the frozen goal against at least two nonconstitutive methods. The historical [superseded recovered mathematics](https://github.com/thytabakman-jpg/Reaserch/blob/e01a5b8d277eedf7dffb71df7f9f8f9b8b20ecf1/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_CURRENT_RECOVERED_MATH_001_2026-09-26.md) explicitly preserves observer nonmutation, procedure independence, and the distinction between GOAL and Goal Spine. The old eight-letter success conjunction remains historical with undefined coordinate expansions; no new definition is inferred from the labels. Current standalone qualification is OPEN.

Existing smoke checks target no-candidate OPEN and missing-MT OPEN; not a certification. Required qualification includes valid single/multiple supporting candidates, plural goals, conflicting candidate IDs, malformed evidence, genuine MT receipt, typing, procedure independence, hierarchy/sibling checks and real-task host integration. The bounded inventory closes only the finite declared-ID check; richer generation and authority remain OPEN.

### Branching goal regression obligations

*Recovery provenance: [transfer-010](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-010). Source qualifications retained; no implementation certification follows.*

Test a three-level branching tree with multiple children; missing siblings/dimensions; conflicting child constraints with ancestor propagation; all child successes without composition evidence; OR versus AND; rejection of untyped control/mechanism nodes; a lateral edge that is not a second parent; proposal-only mutation absent authorization; and preservation of the earlier single-path GOAL/Architect procedure where that procedure is used. These are historical acceptance conditions, not a new observed test result. The independent design does not require the predecessor's approval-token mechanism.

### Bounded parent-coverage realization

For required dimensions D, retained dimensions R ⊆ D, and declared child contributions C_i ⊆ D, let each route Q be a conjunction of child IDs; the set of routes represents alternatives. Compute M_Q = D ∖ (R ∪ ⋃_{i∈Q} C_i). Declared coverage holds iff every M_Q is empty. Combining alternative routes before checking conceals gaps: separate product-only and verification-only alternatives cannot each satisfy a product-and-verification parent. The native `audit_parent_coverage` returns gaps by route and leaves sufficiency OPEN; supplied contributions and route sufficiency are not established by set membership. This realizes the coverage component of §8A, not full hierarchical closure. Tests enumerated 192 two-dimension cases; the integrated 62-test suite passed.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

Current native candidate receives structured inputs; full semantic recovery, typing and hierarchical verification remain OPEN (§10–11).

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Design alternatives remain open to evidence-led comparison. Recover the ideal contract before selecting a new implementation. Evaluate simpler designs against the same protected behaviours, preserve distinct source contracts, and record real unresolved obligations rather than manufacturing completeness. The existing port is reference material, not an architectural constraint. See §11 for the current qualification boundary.

<a id="recovered-take-2-model-8-portability-and-external-boundary"></a>
<a id="recovered-take-5-model-8-portability-and-external-boundary"></a>

### Recovered Take-2 and Take-5 model: 8 Portability and external boundary

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-2/blob/fb129e431f7f94bcf028ab606c9d1d88673af0b6/dump/full-system-sources/Take-5/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “8 Portability and external boundary”. Historical candidate or predecessor contract; no synthesis or current promotion.*

*Source: [GOAL_FULL_TOOL_MATH_001_2026-09-27.md](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md), original section “8 Portability and external boundary”. Historical candidate or predecessor contract; no synthesis or current promotion.*

Repository-native program recovery is closed relative to the supplied-candidate
interface.

The following stronger claims remain OPEN:

- automatic generation of adequate goal candidates from arbitrary unstructured prose;
- global completeness of all possible candidate-goal generators;
- universal interception by an unrelated ChatGPT host;
- global proof that Q20 is the unique minimal goal-question formalization;
- universal termination when candidate generation is externally recursive.

These OPEN coordinates do not change the native GOAL admission law. They prevent
promotion to a stronger universal-autonomy or host-integration claim.

### Recovered historical model: GOAL_FULL_MATH_RECOVERY_002_2026-09-26 — 8. Full reconstruction verdict

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_FULL_MATH_RECOVERY_002_2026-09-26.md), “8. Full reconstruction verdict”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Current GOAL semantic object is reconstructible under the Full Tool Mathematical Identity Contract.

The historical G* symbol expansions are not recovered.

Thus:
CURRENT GOAL FULLMATH = RECOVERED RELATIVE TO DECLARED OPEN COORDINATES.
ALL HISTORICAL GOAL NOTATION = NOT FULLY RECOVERED.

### Recovered foundation: T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B — 6. Rival-definition audit

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/validation-and-applications/mathematics/T20_09_GOAL_CONCEPT_PDAUDIT_2026-09-22_EVIDENCE_B.md), section “6. Rival-definition audit”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### Rival A: "A goal is what counts as done."

Strength:
Captures the need for a completion criterion.

Failure:
Collapses the target with completion/closure and fits poorly for open-ended,
maintenance, comparative, and epistemic goals. It also encourages publication,
source-closure, or external-review conditions to be inserted into a substantive
research goal merely because they are required before the project is considered done.

Verdict:
REJECT AS DEFINITION.
Retain as a heuristic question about Sigma.

#### Rival B: "A goal is a desired outcome."

Strength:
Captures direction.

Failure:
Too weak. It leaves object, scope, and achievement discrimination implicit and permits
goal drift.

Verdict:
UNDER-SPECIFIED.

#### Rival C: "A goal is a research question."

Strength:
Fits epistemic research goals.

Failure:
Excludes production, construction, validation, maintenance, transfer, and
infrastructure goals. It also confuses a question with the state in which the project
has established an answer.

Verdict:
TYPE-SPECIFIC, NOT GENERAL.

#### Rival D: "A goal is target plus all constraints."

Strength:
Makes execution requirements explicit.

Failure:
Conflates what is being pursued with restrictions on permissible paths, evidence,
governance, representation, or delivery. Changing a path constraint would then
silently create a new goal even when the pursued end state is unchanged.

Verdict:
OVER-BUNDLED.

#### Rival E: "A goal is an authoritative target statement."

Strength:
Matches governance.

Failure:
Authority tells us which statement controls, not what makes the semantic object a
goal. It also lacks explicit success discrimination.

Verdict:
GOVERNANCE DESCRIPTION, NOT SEMANTIC DEFINITION.

#### Rival F: indexed object + target + satisfaction relation

A goal is an action-guiding specification of an indexed target concerning an object of
pursuit, with a satisfaction relation sufficient to distinguish achievement from
non-achievement.

This survives the current destructive and cross-type tests.

Verdict:
BEST CURRENT CANDIDATE.

<a id="recovered-root-goal-reattachment-and-refocus"></a>

### Recovered root goal reattachment and refocus

A local finding r on target x is not root-goal progress merely because x has become clearer. For the protected governing goal J*, require a typed, licensed bridge B from r to a result-sensitive consequence under J*'s completion contract before claiming root progress. When a deliberately goal-decoupled observation pass is used, freeze its observation delta on the stabilized representation, then restore the same protected J* and completion contract. Compare subsequent goal-directed deltas with that observation baseline. These are conditional handoff refinements of the existing goal identity and activation contract; they do not require Observe or any fixed sequence.

Historical research provenance: [capability 1](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-1), [capability 2](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-2). The source excerpts preserve the original distinctions and exact source locations. These are bounded research refinements, not claims of implementation or complete qualification.

<a id="reconciled-nested-goal-validator-residuals"></a>

### Reconciled nested goal validator residuals

The predecessor nested hierarchy validator checks one rooted parent tree, subject-bound GOAL_LIKE or COMPOSITE_DECOMPOSED typing receipts, one child-fit/contribution/inheritance receipt per edge, one composition/sibling receipt per internal parent, AND/OR/FORMULA/OPEN composition, retained dimensions and typed cross-links. A declared PASS requires a nonempty witness; OPEN composition cannot PASS, and each OR alternative independently needs a witness and full parent coverage. Unresolved descendant statuses propagate bottom-up; change impact projects ancestors, descendants and incident typed lateral links without authorizing changes. Declared success is pending semantic review, not proof of entailment.

Current audit_parent_coverage generalizes conjunctive groups inside alternate routes and checks every route independently; retain it rather than regress to the predecessor's single-child OR model. Architect already checks declared rooted topology and propagates unresolved review coverage. Residual research: bind same-node typing and exact edge/internal-parent receipt inventories; distinguish fit, contribution, inheritance and sibling compatibility; verify typed formula and route witnesses, cross-link kinds and conservative change-impact propagation. Negative fixtures include unbound or control-like typing, unwitnessed PASS, omitted/duplicated edge or composition receipts, missing OR witnesses and OPEN mode marked PASS. Preserve original tests as predecessor evidence, not tests executed against the new implementation. A combined validator is conditional on actual job needs; no mandatory tool or controller.

Recovery provenance: [transfer-047](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-047), [transfer-049](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#transfer-049). Exact original legacy sources remain unchanged and were verified against staged snapshots. The comparison is specification-level and source-level, not a native historical-equivalence test.

## 13. Sources and provenance

- [Take-5 native GOAL](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/goal.py)
- [FullMath 001](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/GOAL_FULL_TOOL_MATH_001_2026-09-27.md) and [002 MT strengthening](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/GOAL_FULL_TOOL_MATH_002_2026-09-30.md)
- [Take-5 tool package](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/projects/tool-system/current-tools/goal/README.md)
- [Reaserch typed current GOAL](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_TYPED_CURRENT_003_2026-10-07.md)
- [GOAL–Architect meta-recursion](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_ARCHITECT_META_RECURSION_CONTRACT_001_2026-10-02.yaml) and [nested hierarchy](https://github.com/thytabakman-jpg/Reaserch/blob/88caa80e54fd2a876fd662dd997b4c97680de910/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/GOAL_NESTED_BOX_ARCHITECTURE_001_2026-10-08.md)

This specification owns the intended Personal-Tools design. It does not supersede historical source authorities or certify cross-repository equivalence. Independent proof, execution receipts, historical research and full configured integration remain separate.


## 14. Multi-root GoalFrame extension and qualification

### 14.1 Purpose and protected boundary

GoalFrame is an additive native extension of the existing Goal tool. It represents several independently governed root-goal questions in one declared task frame without treating those roots as rival interpretations of one question.

It does not replace GoalObject G=<X,T,I,Sigma>, change the meaning of X, create a second Goal tool, infer a focal goal from ordering, rank stakeholders, choose a method, authorize mutation, or claim that a recovered goal has been achieved. The existing recover_goal and recover_goal_configured entry points retain their prior contracts.

A GoalFrame is a declared analysis boundary. It does not prove that the host discovered every materially relevant goal, object, source, partition, or relation.

### 14.2 Input records

The public data records are:

| Record | Required meaning |
|---|---|
| GoalFrame | Stable frame_id and version, slots, root candidates, spine nodes, relation objects and supplied relation claims, plus optional relationship and alignment receipts |
| GoalSlot | slot_id, question_identity, authority_ref, required/focal flags, partition status, separation evidence, unresolved partition alternatives and optional expected candidate IDs |
| GoalFrameCandidate | One existing GoalCandidate attributed to exactly one declared slot |
| GoalSpineNode | One decomposed GoalCandidate, its slot, its primary parent (the slot root or a node in the same spine), and nonempty parent-edge evidence |
| GoalFrameObject | A frozen relation-analysis object with the same identity/type/scope/target/primitives/dependencies/role/outputs/open-coordinate fields as Multi-Object FrozenObject |
| GoalRelationClaim | A supplied relation type, ordered participant IDs, evidence references and direction flag |
| GoalRelationshipReceipt | External provider identity, status, evidence, coverage basis, explicit completeness attestation and finding IDs |
| GoalAlignmentReceipt | Separate alignment status, evidence, basis and explicit completeness attestation |

The new frame collections and evidence sequences are immutable tuples. Each frame has a nonempty identity and version. Each slot has a nonempty governing-question identity and authority reference. Existing GoalCandidate admission still requires a nonempty candidate ID, evidence, constraints sequence, groundedness, typed authority, determinacy and all four nonempty GoalObject coordinates.

Goal does not generate candidate prose or decide the ontology of an arbitrary object. The host supplies already typed, evidence-bearing candidates and records the authority and separation basis. A non-person bearer remains possible where the existing ontology and evidence support it; this does not imply subjective intention.

### 14.3 Slot partition and per-slot recovery

A GoalSlot is one independently governed root-goal question, not one actor, person, organization, artifact, role, system, stage, metric, or time horizon.

For a frame with more than one slot, each slot marked INDEPENDENT_SLOT requires a nonempty separation_basis. Missing separation evidence makes that slot PARTITION_OPEN. An explicitly PARTITION_OPEN slot must preserve at least one declared partition alternative. The native core does not autonomously decide a split/merge question from natural language.

Root candidates are grouped by slot and passed through the existing recover_goal function independently. Therefore:

- no admitted root candidate in a required slot leaves frame goal recovery OPEN;
- one recovered GoalObject signature in a slot closes that slot relative to its declared evidence and candidate inventory;
- multiple distinct admitted root signatures within the same slot remain OPEN / PLURAL_GOVERNING_GOALS;
- a candidate ID reused across different slots is CONFLICT;
- candidate ID inventory checks remain per-slot and do not certify candidate-generation completeness;
- separate slots may coexist even when their bearer or GoalObject signature is the same;
- required slots determine frame goal-recovery status, while unresolved optional slots remain visible without blocking a narrower required frame;
- an empty required-slot set returns NOT_REQUESTED, never CLOSED_RELATIVE by vacuous truth.

GoalSlot.focal is supplied explicitly, and a focal slot must also be required. active_goals contains recovered roots across slots; focal_goals contains recovered roots in declared focal slots. The backward-compatible active_goal scalar is populated only when exactly one focal slot is declared and that slot has a recovered root. Multiple focal slots, including a frame with one recovered and one unresolved focal slot, do not collapse to a scalar.

### 14.4 Separate spine family and topology status

A GoalFrame keeps each root's decomposed spine separate. A GoalSpineNode parent_id is either its own slot_id, denoting the recovered root, or another node ID within that same slot. Every parent edge carries nonempty parent_evidence. A node cannot borrow a parent from another slot. Missing parents and cross-slot parents remain OPEN; duplicate node identities and cycles are CONFLICT.

The native check returns TOPOLOGY_CLOSED_RELATIVE only for the declared single-primary-parent rooted acyclic topology with a nonempty evidence reference on every parent edge. This checks that edge evidence is declared, not that its semantic interpretation is correct. This is deliberately not full hierarchical closure. It does not prove child FIT, CONTRIBUTION, INHERITANCE, sibling compatibility, parent coverage, AND/OR/formula sufficiency, semantic witnesses, or actual achievement. Those remain governed by §8A, the applicable source contract, and Architect or other authorized semantic review. A root can remain recovered while its hierarchy status is OPEN or CONFLICT.

Cross-spine relations are not parent-child edges. They remain typed relation claims in the relation registry and are not used to merge spines.

### 14.5 Multi-Object handoff

GoalFrameObject is mapped field-for-field to the native Multi-Object FrozenObject type by to_multiobject_frozen_objects(frame). The adapter:

- requires at least three genuinely declared distinct objects;
- preserves object IDs, semantic types, scope, target, primitives, dependencies, role, outputs and OPEN coordinates;
- does not invent or pad objects;
- does not infer relation endpoints from Multi-Object support sets;
- does not interpret arbitrary prose, create SemanticLiteral identities, generate rules, or attest provider completeness.

GoalRelationClaim preserves participant IDs, order/direction and evidence references separately from Multi-Object finding support. The host/provider remains responsible for source spans, canonical atom identity, relation semantics, signed facts/rules, route isolation and the completeness basis. A two-object problem does not invoke Multi-Object merely to satisfy its minimum arity.

The adapter is optional. Goal does not import or automatically run Multi-Object during root recovery. A native Multi-Object result is represented in Goal only through an explicit GoalRelationshipReceipt supplied by the host. Its complete flag and coverage basis are caller/provider attestations on a declared scope, not proof of global relation completeness.

The regression suite executes the native EvidenceRuleProvider through the GoalFrame adapter on both a synthetic ledger and six source-backed domain packets. The source-backed qualification is specified in §15. It validates the bounded handoff and route mechanics under explicit host-admitted facts and rules; it does not qualify autonomous prose interpretation or the truth of host semantic admissions.

### 14.6 Independent status vector

GoalFrameResult exposes separate statuses:

| Status | Meaning |
|---|---|
| goal_recovery_status | Recovery of required governing roots |
| relationship_status | Supplied relationship-analysis receipt, or NOT_REQUESTED/OPEN where appropriate |
| alignment_status | Separate alignment assessment and its own receipt |
| hierarchy_status | Declared spine topology only, or NOT_REQUESTED |

Relationship analysis does not silently change goal recovery. A closed goal can coexist with OPEN, CONFLICT or EXTERNAL_BLOCK relationship analysis. Alignment has its own evidence and receipt. Setting relationship_required_for_alignment also makes alignment required; if relationship analysis is not CLOSED_RELATIVE, alignment remains OPEN, CONFLICT or EXTERNAL_BLOCK as appropriate. A closed relationship receipt alone does not establish alignment.

The configured recover_goal_frame_configured wrapper preserves the existing robust-MT prerequisite. An invalid or absent MT receipt returns OPEN / MT_PREREQUISITE_REQUIRED without evaluating the frame. A valid MT receipt is carried separately as mt_status, mt_evidence and mt_open_objects. An OPEN MT receipt can coexist with CLOSED_RELATIVE goal recovery, exactly as in the existing configured single-goal contract. Independent recover_goal_frame calls do not claim configured execution.

### 14.7 Complexity and failure behaviour

Candidate grouping and per-slot reconciliation are linear in the supplied candidates apart from the existing sorted inventory-difference reporting. Spine parent validation and cycle detection are linear in the declared nodes and parent links. Relation-object adaptation is linear in the supplied object count.

Malformed frame structure, undeclared slot references, invalid immutable sequences, duplicate slot IDs, invalid relation endpoints, and malformed receipts raise typed input errors. Evidential uncertainty, missing required candidates, incomplete partitions, missing spine parents, incomplete provider receipts and unresolved alignment return OPEN rather than invented closure. Structural candidate identity conflicts and spine identity/cycle conflicts remain CONFLICT in their respective status dimensions.

### 14.8 Implementation and bounded verification

Implementation correspondence:

- Tools/goal.py: GoalSlot, GoalFrameCandidate, GoalSpineNode, GoalFrameObject, GoalRelationClaim, GoalRelationshipReceipt, GoalAlignmentReceipt, GoalFrame, GoalSlotResult, GoalFrameResult, recover_goal_frame, recover_goal_frame_configured and to_multiobject_frozen_objects.
- Tests/test_goal_frame.py: multi-slot recovery, within-slot plurality, slot partition OPEN, required/optional slots, candidate inventory, focal projection, root/spine separation, topology, relation receipt independence, alignment gating, Multi-Object packet mapping and configured MT gate.
- Tests/test_goal_frame_domains.py: six source-backed domain frames; native Multi-Object provider execution; optional applicant/student goals; separate research/system goals; Architect spine review; Show Me the Math structural negative control; bounded RTC comparison; optional read-only ICC composition.
- .github/workflows/goal-frame-tests.yml: public pull-request regression matrix on Python 3.12 and 3.13, including all Goal/GoalFrame tests and the existing Multi-Object regression suite.

The earlier implementation qualification passed 61 Goal/GoalFrame tests and 22 Multi-Object regression tests on Python 3.12 and 3.13 in run [47875134300](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47875134300). The subsequent six-domain source-backed qualification and optional native tool composition are recorded in §15. Run [47885110263](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47885110263) passed 70 Goal/GoalFrame tests and 22 Multi-Object regression tests on each Python version.

The six bounded source-backed domain packets and optional native tool composition now pass the declared tests. Full natural-language candidate generation, autonomous split/merge adjudication, semantic rule truth, global source completeness, full hierarchical sufficiency, independent mathematical proof, alignment truth, global RTC maximality and configured cross-repository geometry remain OPEN. The implementation is a bounded native extension, not a certification of those stronger claims.

## 15. Source-backed cross-domain qualification

### 15.1 Admission boundary

Goal remains a typed recovery tool. It does not manufacture candidate goals from arbitrary prose or autonomously decide natural-language split/merge questions. The host supplies the candidate slots, source authority, candidate GoalObjects, object registry, relation claims, and admitted evidence. The six fixtures in [Goal Frame Source-Backed Domain Fixtures v1.0](../Goal%20Frame%20Source-Backed%20Domain%20Fixtures%20v1.0.md) freeze short excerpts and source locators. Repository sources are pinned to their recorded commit SHAs; the employment source is pinned to the public posting URL and access date.

Each fixture has four frozen GoalFrameObjects and a bounded source excerpt per object. The native provider validates each SemanticSpan against its frozen excerpt. The source locator is retained in the GoalFrameObject primitives. The tests do not fetch or independently re-authenticate remote sources at runtime.

### 15.2 Domain dispositions

| Domain | Recovered roots | Explicit unresolved distinction |
|---|---:|---|
| Employment | 1 employer-defined role goal | Applicant's personal goal remains optional and OPEN; an employer posting cannot establish it |
| Product design | 1 workshop-service goal | Website remains a presentation artifact; no separate website outcome is invented |
| Software system | 2 independent roots | Repository-wide system objective and GOAL's distinct tool-family job remain separate |
| Research | 2 independent roots | Canonical Authority and Truth Apt remain standalone works; shared methodology is an object, not a third root |
| Education | 1 programme goal | An unspecified student's project goal remains optional and OPEN; the community fair is a spine node |
| Service process | 1 integrity-process goal | Workflow triggers, tracked inventory and validation targets remain process conditions or objects, not separate goals |

All six frames close their required root recovery relative to their declared candidates and evidence. Optional unknown goals remain visible without blocking the required frame. Research has two co-governing roots and no invented scalar focal goal.

### 15.3 Native Multi-Object provider qualification

Each four-object frame is mapped losslessly through to_multiobject_frozen_objects. EvidenceRuleProvider receives one frozen SemanticSource per object, exact spans, four signed facts and three host-admitted rules. The test executes:

- the independent joint route;
- all six unordered pair routes;
- lower-order pair synthesis;
- reducibility challenge;
- triggered-view handling and reconciliation;
- proof replay of returned findings.

Every source object appears in the union of joint-route finding support. The relationship receipt is then built from the native result and passed back to GoalFrame recovery.

**Scope limit:** the finite fact/rule ledger is supplied by the host and declared complete only for the bounded fixture. EvidenceRuleProvider checks span identity, proof provenance, support and route closure. It does not interpret prose, establish canonical atom identity, certify the truth of the supplied rules, or prove that the source corpus is globally complete. The resulting relationship status is CLOSED_RELATIVE only on that declared fixture basis.

### 15.4 Independent tool reviews

- **Architect:** reviews the declared employment and education spines as rooted trees. Both return REVIEWED_IN_DECLARATIONS with semantic_adequacy OPEN. Parent-edge meaning and full hierarchy sufficiency remain unresolved.
- **Show Me the Math:** the GoalFrame request package receives STRUCTURAL_PASS. A hidden undeclared dependency returns STRUCTURAL_FAIL. The result's complete field remains false and its verification scope remains STRUCTURAL_DECLARATIONS_ONLY. This is not a mathematical proof of the GoalFrame semantics.
- **Raise the Ceiling:** on the same six-frame finite population, the legacy single-goal API closes four frames as one-root cases; it cannot represent the two multi-root frames as one frame. GoalFrame closes all six. The bounded objective vector therefore improves from (4,1) to (6,1), while the legacy single-goal contract and fail-closed plurality behaviour remain protected. The result is GAIN on this finite comparison only. Global maximality remains OPEN. Without explicit continuation admission, the same candidate remains OPEN.
- **ICC:** a guarded read-only composition invokes GOAL, Multi-Object, Architect, Show Me the Math and Raise the Ceiling through five explicit host adapters. It returns COMPLETE_RELATIVE for those five declared obligations. ICC remains optional; no universal controller prerequisite or automatic semantic authority is introduced.

### 15.5 Repository verification

The source-backed domain suite is Tests/test_goal_frame_domains.py. The public Goal Frame Regression workflow runs all files matching test_goal*.py and the existing Multi-Object regression suite on Python 3.12 and 3.13. Run 47885110263 passed on both versions: 70 Goal/GoalFrame tests and 22 Multi-Object tests on each.

### 15.6 Remaining limits

The fixtures do not certify exhaustive candidate generation, autonomous natural-language partition recovery, source-authority truth, full hierarchical sufficiency, cross-domain semantic rule adequacy, alignment truth, or global optimality. Optional unknown applicant/student goals remain OPEN. Architect's semantic adequacy, Show Me the Math's full proof status, Raise the Ceiling's global maximality, and any wider ICC completion claim remain OPEN. These limits are part of the tool's contract, not defects hidden by the finite test result.

## 16. Goal-relative dependency recovery

### 16.1 Distinct judgments and discovery

Goal recovery identifies the intended target and its satisfaction contract. A separate dependency assessment identifies conditions, capabilities, evidence, objects or other goal states on which that target depends. Neither the existence of a target nor a valid dependency graph proves achievement, readiness or complete semantic discovery.

For material goal dependencies, the host examines constitutive, logical, information, evidence, resource, capability, authority, artifact, temporal, cross-goal and conditional prerequisites and follows indirect dependencies to the relevant boundary. These are useful discovery perspectives, not mandatory fixed categories or a checklist for every trivial invocation. Retain identified alternatives, unknown applicability, unresolved sources and the scope/evidence for any claimed absence of dependencies. A relationship, constraint, shared resource, optional method or concurrent co-requisite is not automatically a strict prerequisite. An explicit choice of realization route may change its dependencies without changing the goal. Reassess the affected inventory after material goal, route, authority, resource or evidence changes.

### 16.2 Native records and admission

- GoalDependencyNode: stable node ID, state SATISFIED / UNSATISFIED / UNKNOWN, evidence references for determined states.
- GoalDependencyEdge: consumer ID, prerequisite ID, nonempty semantic kind and evidence, and applicability REQUIRED / OPTIONAL / INACTIVE / UNKNOWN. REQUIRED represents a strict load-bearing prerequisite under the declared basis; OPTIONAL and INACTIVE are preserved, not traversed as necessary links. UNKNOWN on a reached consumer preserves an unresolved condition. The kind is open-ended; indirect is a graph property, not a second edge type.
- GoalDependencyInventory: immutable root, node and edge tuples; nonempty scope basis; explicitly covered root IDs and coverage evidence. The host is responsible for independent semantic discovery and the coverage attestation. An empty edge set is not a completeness witness. Duplicate IDs, duplicate typed edges, undeclared consumers/roots, invalid states and malformed evidence are rejected. Undeclared required prerequisite targets remain observable missing dependencies.
- GoalDependencyResult: immutable inventory and per-root GoalDependencyRootResult records with independent knowledge and readiness statuses, deterministic shortest paths to reached prerequisites, missing targets and paths to them, cyclic strongly connected components, unknown applicability, unsatisfied and unknown-state IDs.

### 16.3 Mathematical assessment

For each root r, let R be its reachable subgraph of admitted REQUIRED edges oriented consumer to prerequisite. Compute the reachable declared nodes by breadth-first search and preserve witnesses to missing endpoints. Compute cyclic components of R by iterative two-pass strongly connected component discovery, including self-loops. Cycle CONFLICT describes the declared strict-prerequisite graph, not an assertion that all real-world reciprocal relationships are impossible.

Knowledge is CONFLICT for a reached cycle, OPEN for missing required endpoints, unknown reached applicability or absent root coverage, and otherwise CLOSED_RELATIVE. Readiness is BLOCKED for a reached cycle or an evidenced unsatisfied prerequisite; OPEN for unresolved knowledge or unknown required-node state; otherwise READY_RELATIVE. This is dependency readiness only, not an action authorization or a proof of actual achievement. Independent roots retain separate statuses and can be processed independently. An explicitly attested empty required-dependency set can close relative to its declared basis. Traversal and SCC work is linear in the reached graph apart from deterministic sorting and path-witness construction; storing explicit paths can require quadratic space for a long chain.

### 16.4 Interfaces and protected behaviour

The standalone assess_goal_dependencies(inventory) remains independent of other tools. Ordinary recover_goal and recover_goal_configured accept optional keyword arguments dependency_inventory and dependency_basis. The caller supplies a single root and binds the inventory to its independently declared goal scope/version; mismatched basis or multiple roots is invalid. Goal identity recovery remains unchanged. GoalFrame accepts an optional dependency_inventory, bound with goal_dependency_basis(frame_id, version); its root IDs must include every required slot and contain only declared slots. Optional slot assessments remain visible without blocking the required-root aggregate. Untyped legacy GoalFrameObject.dependencies pairs not matched by admitted typed edges remain visible as dependency_warnings, conservatively keeping the aggregate OPEN; no automatic promotion to required edges occurs. A legacy call without assessment or warnings exposes NOT_EVALUATED, not a claim of dependency closure.

Both recovery results expose dependency_assessment, dependency_status and dependency_readiness separately from status. Frame results also expose dependency_warnings. Aggregate dependency readiness cannot be READY_RELATIVE when governing goal recovery is not CLOSED_RELATIVE. Configured MT preflight remains intact: a rejected or absent receipt does not evaluate dependencies. Other configured OPEN coordinates remain separately reported; relative dependency readiness does not close them.

### 16.5 Plan handoff and evidence limits

Plan owns strategy selection, action and work-package prerequisites, independent dependency discovery and sequencing. Goal supplies the scoped inventory, necessary paths, open applicability, unsatisfied/unknown states and evidence; an authorized host maps necessary goal conditions into appropriate work packages or external prerequisites, retaining the source basis. Plan independently reviews the resulting operation-level dependencies via its [dependency discovery and actionability contract](Plan%20Specification.md#dependency-discovery-and-actionability-refinement). Do not mistake a syntactically valid work graph for a complete dependency review. An investigation can be scheduled before a dependent operation while unrelated work proceeds. Neither Goal nor Plan imports the other as a runtime prerequisite. Verify remains an independent source of satisfaction evidence. No new mandatory tool chain, scheduler or shared Core primitive is created.

### 16.6 Implementation and verification

| Obligation | Implementation | Bounded witness |
|---|---|---|
| Dependency knowledge, relative readiness, evidence and missing/cyclic paths | Tools/goal.py assess_goal_dependencies, GoalDependency records | Tests/test_goal_dependencies.py: GoalDependencyTests |
| Frame version binding, legacy warnings, independent root status, preserved configured gate and single-goal recovery | Tools/goal.py goal_dependency_basis, recover_goal, recover_goal_frame, configured wrappers, result properties | GoalDependencyIntegrationTests |
| Deep graph and cycle handling | Tools/goal.py _dependency_cycles | test_deep_chain, test_cycle, test_self_loop |
| Host-mediated Plan handoff and missing predecessor detection | Goal inventory; current Plan DependencyAudit and validate_final_plan | test_handoff_to_plan_requires_missing_precedence |

Native Architect audit_handoffs returned RESOLVED_IN_DECLARATIONS for Goal/host/Plan/Verify responsibility assignments; authority and semantic completeness remain OPEN. A native baseline GoalFrame returned CLOSED_RELATIVE with an unreported cyclic and missing dependency fixture. Raise the Ceiling returned GAIN for the separate report candidate on a finite host-declared comparison, and guarded ICC returned COMPLETE_RELATIVE for the four read-only review obligations (Architect, Goal, Raise the Ceiling, Verify). These are review results, not execution authorization or a proof of general semantic adequacy. After the first implementation passed 78 Goal tests, native Plan selected additive frame and single-goal integration. Plan was rerun with the current dependency audit on source dfcd218d1e7941732a7cc8f329f90dfc580d5380; both the final work graph and independent dependency review passed relative to the supplied work packages. CPython 3.13.5: 88 Goal/GoalFrame tests and 466 full scoped tests passed on the combined candidate (18 new Goal dependency tests and six concurrently integrated Plan tests beyond the verified v1.23 baseline). Exact candidate blobs: goal.py 7ad3a355bf15d878f4891d04aaeac9eef664d5fc; test_goal_dependencies.py 5af1318e28493ccafabc349896a4c4e2477a1bbf. No paid or quota-consuming hosted runner use for these local checks. Autonomous natural-language dependency discovery, semantic truth, alternative-prerequisite formula sufficiency, external consumer qualification, and portable distribution refresh remain OPEN.


## Best-effort source recovery and missing-information analysis

`Tools.goal.recover_goal_task` runs primary and independent reviews against the same best-available source snapshot before attempting retrieval. Incomplete source coverage does not suppress useful review. When the reviews agree on a governing interpretation, the result may retain `provisional_recovery` while the overall Goal status remains OPEN. A missing retrieval adapter, unchanged retrieval result, or exhausted finite retrieval allowance produces ASK rather than an indefinite RECOVER state.

Reviews may add source-grounded `Observation`, `Hypothesis` and `QuestionProbe` records. Each hypothesis identifies the missing-information gap, candidate value, effect on the governing goal, supporting spans, and predictions for admitted observations. Each question records predicted YES/NO/UNKNOWN answers over the candidate set and an explicit user-burden value. These are candidate models, not assertions that the missing material has been observed.

Goal uses `Tools.show_me_the_math.infer_finite` to eliminate candidate explanations inconsistent with admitted observations. It uses PD to find minimal question-coordinate sets that distinguish different goal effects, `minimax_query` to choose the most informative yes/no split, and `Tools.question.select` to rank sensitivity, information gain, answer coverage and user burden. If the host has not supplied a candidate model, Goal falls back to a transparent source-availability or source-completeness question. No missing content is fabricated, and uniqueness remains relative to the declared candidate language and evidence.


## 17. AI-facing execution guide

### 17.1 Selection

The native goal_capability_guide function exposes six job-relative lenses: recover, distinguish, decompose, disambiguate, preserve and formalize. It returns all six or one selected lens. The guide is descriptive, not an invocation gate. The six lenses are not a mandatory sequence; select the smallest relevant subset.

### 17.2 Select the operation by the material need

| Need | Starting operation | Input and expected result | Boundary |
|---|---|---|---|
| Recover intent from conversation or sources | recover_goal_task | Source inventory and two source-only review callbacks; returns recovery, provisional result, gaps or a focused question | Host owns semantic extraction and candidate generation |
| Admit completed source reviews | recover_goal_grounded | Sources and two Review records; returns source-bound admission and relative recovery | Reviewer labels do not prove genuine independence |
| Recover one typed goal | recover_goal | Admissible GoalCandidate records; returns one goal or OPEN/CONFLICT | Coverage is relative to the supplied candidate frame |
| Use the configured single-goal boundary | recover_goal_configured | Typed candidates and valid MT preflight receipt | Do not substitute an informal receipt |
| Recover multiple independent roots | recover_goal_frame | GoalSlots, slot-attributed candidates and optional spine/relationship records | Do not merge independent roots or infer a focal goal from order |
| Use the configured multi-root boundary | recover_goal_frame_configured | GoalFrame and valid MT preflight receipt | The configured gate remains distinct from ordinary frame recovery |
| Assess prerequisites | assess_goal_dependencies | Typed dependency inventory and coverage basis | Readiness is not action authorization or proof of achievement |
| Bind a frame dependency basis | goal_dependency_basis | GoalFrame ID and version | Identity binding does not prove inventory completeness |
| Check parent coverage | audit_parent_coverage | Required dimensions, retained dimensions, child coverage and routes | Coverage is not sufficiency |
| Check progress | audit_goal_progress | Frozen/current GoalObjects, outcomes, constraints, intermediates and witnessed IDs | Intermediate activity is not outcome completion |
| Detect goal changes | audit_goal_change | Before/after GoalObjects and authority references | Structural identity does not prove semantic equivalence |
| Trace work to outcomes | audit_goal_trace | Outcome IDs, work IDs and evidence-linked pairs | A link does not prove contribution or necessity |
| Classify outcome evidence | audit_goal_evidence | Outcome IDs and basis-bound PASS/FAIL witnesses | Stale evidence cannot close the current basis |
| Review goal-pair conflicts | audit_goal_portfolio | Goal IDs and one relation per unordered pair | Pairwise review does not prove joint feasibility |

Use to_multiobject_frozen_objects only when declared GoalFrame relation objects need the Multi-Object interface. It is not a prerequisite for ordinary recovery.

### 17.3 Six functional lenses

1. **Recover.** Identify bearer, target, interpretation/scope and satisfaction relation. Include expected but unavailable sources as missing source records. Mark FULL versus EXCERPT honestly. Review the same snapshot from two distinct source-only perspectives. Attempt available retrieval before asking; use finite rounds and return ASK when retrieval cannot progress.
2. **Distinguish.** Separate outcome from method, mechanism, constraint, invariant, evidence, optimization objective, deliverable and control obligation. Type each material clause before recovering a composite. A method can itself be a capability target when the user intends to develop that method.
3. **Decompose.** Use GoalFrame for independently governed root questions and spine nodes for evidenced subordinate goals. Keep shared methods, resources and constraints as separately typed objects unless they have their own intended outcome. Preserve multiple focal goals when a scalar projection is not justified.
4. **Disambiguate.** Preserve alternative interpretations. Bind observations and predictions to exact spans. Use finite candidate elimination, PD sensitivity, minimax query selection and Question ranking where the supplied model supports them. Ask only when an answer can materially change the goal or a protected condition.
5. **Preserve.** Freeze the governing basis and constraints. Reassess after material changes to goal, scope, authority, route or evidence. Use change, trace, evidence and portfolio audits for their distinct jobs. Keep intermediate work separate from outcome witnesses.
6. **Formalize.** Return G=<X,T,I,Sigma> with constraints separate, plus applicable scope, authority, evidence, dependencies, reopening conditions and unresolved coordinates. Pass the contract to Plan for route selection or Verify for independent outcome assessment without transferring those jobs to Goal.

### 17.4 Worked examples and transfer practice

| Lens | Scenario | Correct distinction | Self-check |
|---|---|---|---|
| Recover | “Read my draft and tell me whether it is ready.” | The result is a readiness judgment; reading is an instrument. | Did the recovery identify what ready means and the evidence needed? |
| Distinguish | “Create a report in Python by Friday.” | The report is the likely deliverable, Python is a method, and Friday is a constraint. | Can the method change without changing the goal? |
| Decompose | “Prepare two independent research papers using one shared method.” | Recover two roots if each has its own success condition; the shared method is supporting work. | Are root questions and parent edges separately evidenced? |
| Disambiguate | “Make the Goal tool better.” | Native capability, AI discoverability and measured AI performance are different possible targets. | Would the clarification change the work? |
| Preserve | “Audit the release” changes to “deploy the release.” | Deployment changes the target; changing implementation language may only change the method. | Is the target change authorized, and what must reopen? |
| Formalize | “Make Goal more reliable for AI use.” | Identify the tool, intended capability, task scope and independently assessable success relation. | Can a downstream tool act without guessing scope or evidence? |

These examples are practice material, not proof that a model has mastered the operations. Each exercise needs a source-backed answer and review against its self-check.

### 17.5 AI-use evaluation

The frozen six-case benchmark and paired evaluation interface are documented in [Goal AI Evaluation Protocol v1](../Goal%20AI%20Evaluation%20Protocol%20v1.md). `Benchmarks.goal_evaluation.CASES` exposes straightforward, ambiguous, conflicting, evolving, multiple-goal and false-completion scenarios. `score_goal_response` scores one submitted response against a frozen case; `compare_paired_trials` compares matched WITH_GOAL and WITHOUT_GOAL outputs on the same model and source basis. The evaluator reports exact fractions and per-dimension gains, regressions and ties without hidden weights.

The native scenario suite exercises Goal interfaces against source-backed examples. The paired evaluator does not invoke a model. Real AI-use trials still require actual paired agent outputs, counterbalanced order, source-aware independent review and preserved disagreements. Exact quote matching establishes traceability only, not entailment. Native regression tests establish bounded implementation behaviour; they do not establish reliable AI extraction from arbitrary conversation, exhaustive candidate discovery or actual goal achievement. Keep untested model-use claims OPEN.

### 17.6 Optional collaboration and boundaries

Goal owns semantic recovery and its typed result. The host supplies sources and semantic review. Architect reviews organization, Plan selects routes, Pedagogy reviews instructional design, and Verify independently assesses outcome evidence. ICC may coordinate a consequential composition when useful. These are optional collaborators, not a fixed chain or universal prerequisite. Goal does not choose a plan, authorize mutation or certify actual achievement.

## 18. Capability inventory and semantic evaluation

The six-lens `goal_capability_guide` is the discovery index, not a mandatory workflow. Its union of `operations` covers every task-facing public Goal function: `recover_goal`, `recover_goal_configured`, `recover_goal_task`, `recover_goal_grounded`, `recover_goal_frame`, `recover_goal_frame_configured`, `to_multiobject_frozen_objects`, `audit_parent_coverage`, `audit_goal_progress`, `assess_goal_dependencies`, `goal_dependency_basis`, `audit_goal_change`, `audit_goal_trace`, `audit_goal_evidence` and `audit_goal_portfolio`. The index function describes itself as the discovery entry point rather than as a task operation. Tests compare the guide against the public function inventory so new public operations are visible as the API evolves.

`Tests/test_goal_semantic_scenarios.py` exercises six native semantic scenarios. `Tests/test_goal_evaluation.py` tests the frozen benchmark scorer and paired-comparison contract. `Tests/test_goal_icc_campaign.py` executes a read-only full ICC composition across ten Goal-relevant native tool families, with four host-reviewed supporting families per primary. The ICC result is `COMPLETE_RELATIVE` only for its declared transport and review obligations; this does not certify semantic truth or actual AI performance.


## Source-grounded operational continuity

For an ongoing task, recover the governing outcomes (including wider outcomes when evidenced), still-binding user decisions and constraints, instruments, observed project state, existing resources and preferences. Claim roles `STATE`, `RESOURCE` and `PREFERENCE` retain material context with exact source spans; they are not additional achievement obligations. Distinguish historical observations from verified current capability. Do not infer that a previously attempted action succeeded or that a correction authorizes a new action. The optional `recover_goal_task(..., context_provider=...)` admits host-retrieved prior sources before both source-only reviews; conflicting source identities and later replacement of complete sources are rejected. Missing expected sources remain explicit gaps. Independent host semantic review and retrieval coverage remain open; no automatic memory or new controller is implied.
