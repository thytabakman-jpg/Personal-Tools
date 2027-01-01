# Plan Specification


## Start here

Plan helps identify a viable route from the present situation to a goal. It compares alternatives, examines missing information and checks declared dependencies. Its output is a proposal or assessment, not evidence that execution occurred.

| Question | Native starting point |
|---|---|
| What is currently known or missing? | `audit_missing_information`, capability and availability snapshots |
| Which proposed strategy is preferable? | `evaluate_frontier`, `run_plan` |
| Does the work graph make structural sense? | `validate_work_graph` |
| Which work has its declared predecessors satisfied on this evidence basis? | `review_work_readiness` |
| What phase does the selected current route propose? | `plan_phases` |
| How does the plan adapt after actual work? | ICC's `run_adaptive_plan` with fresh observation and authorization |

These are alternative entry points, not mandatory stages. A dependency-ready package is not automatically resource-ready, authorized or independently verified. A phase is a proposed reassessment boundary, not a prediction of elapsed time.

### Worked example — review, repair and publish

A draft requires a review before repair, and repair before publish. An independent documentation task may proceed without that chain.

```python
from Tools.plan import WorkPackage, review_work_readiness

packages = (
    WorkPackage("review"),
    WorkPackage("repair", ("review",)),
    WorkPackage("publish", ("repair",)),
    WorkPackage("documentation"),
)
before = review_work_readiness(packages, basis="r1")
assert before["ready"] == ("review", "documentation")

after = review_work_readiness(packages, basis="r1",
    completion_evidence={"review": {"basis": "r1", "evidence": "review receipt"}})
assert after["ready"] == ("repair", "documentation")
assert after["packages"]["publish"]["pending_predecessors"] == ("repair",)
```

The same review receipt on basis r2 is stale unless a host independently establishes its continuing relevance. The projection does not infer that a reported completion is true, and a current completion claim whose declared predecessors are not accepted is flagged for reconciliation. Missing external predecessors and graph cycles remain visible. Independent unblocked branches can be identified without pretending the entire graph is valid.

Practice prompt: if review is reported complete at r1, but repair is reported complete at r2, what is the next question to ask? Distinguish evidence freshness from the validity of the original plan. For real execution, inspect capability, availability, authority and outcome evidence before dispatching.

## Full collaboration policy v2

Plan uses the same four-other-family full analysis minimum as every registered specialist; ten primary specialists in normal ICC each satisfy that gate. The current default direct ICC attempt ceiling is 20 and the shared collaboration ceiling defaults to 100. Adaptive Plan phase budgets remain independent. [Current policy](../Tool%20Collaboration%20and%20Optimization%20v2.md).


Version: 1.5 | Status: adaptive phase-planning refinement locally tested; persistent host and general semantic provider qualification OPEN.

## Recovery and current qualification (8 December 2026)

The original Plan implementation and its test file were recovered from the ChatGPT Library. Their exact recovered Git blobs are `05cc88da865b4f02f4c3d200aa807b6fd55831a8` and `29e8d016d7352a01797d0007efb13c12cbc9561a` respectively. The implementation SHA-256 matches the historical execution ledger. Against the v1.21 runtime, 50 focused Plan tests and 413 full regression tests passed locally. The earlier design-stage and working-copy qualification passages below are historical receipts, not current availability claims. The exact source was integrated and v1.22 was published; independent Library retrieval repeated all 413 tests and a native work-graph validation. Fresh-conversation availability and semantic provider qualification remain OPEN.

## Dependency discovery and actionability refinement

Acyclicity and topological ordering prove properties of declared edges, not completeness of the dependencies. A reproduced generic migration fixture passed the old final-plan validator despite omitting a necessary consumer census before retirement. The improved native path distinguishes independent dependency discovery from graph validation.

During strategy development, the semantic provider examines material inputs, outputs, consumers (including indirect and dynamic consumers), side effects, permissions, capabilities, resources, shared state, handoffs and acceptance evidence as relevant to the operation. Trace backward from each consequential action: what must be true, what must be produced, who or what consumes the changed object, and what evidence would establish safe readiness? Explore omissions outside the initially proposed work graph. Feed material unknowns into the existing Missing Information Audit and resolve or schedule investigation. Reconsider strategy and sequencing when discovery adds an obligation. Scale the investigation to consequence and uncertainty; do not impose a fixed ceremony on simple tasks or force independent work into sequence.

For an actionable final plan, `DependencyAudit` identifies the candidate and evidence basis and contains one evidenced `DependencyReview` per work package. Each review records required predecessor IDs, unresolved prerequisites, and relative coverage. An empty predecessor set is not evidence of independence by itself. The caller may supply the independent review directly or invoke a semantic provider via `run_plan(..., dependency_reviewer=...)` or `validate_final_plan(..., dependency_reviewer=...)`. The callback receives the final plan. A supplied review conflicting with the callback remains CONFLICT. The validator detects missing reviews, missing jobs or transitive precedence, stale scope/basis and unresolved coverage; absent review keeps actionability OPEN. It does not pretend that a host-supplied evidence label establishes global semantic completeness. Unknown dependencies can be converted into explicitly scheduled investigation predecessors, leaving unrelated work parallel; execution readiness for later stages depends on actual outcomes, not merely the existence of an investigation node. The [Goal dependency assessment](Goal%20Specification.md#16-goal-relative-dependency-recovery) can provide a scoped input to this review through an explicit host mapping; it does not substitute for operation-level predecessor discovery or require a Goal invocation.

Structural validation remains independently callable. Earlier final-plan callers can still construct their original objects, but without dependency evidence the final plan remains OPEN rather than silently earning PASS_RELATIVE. Strategic portfolio preservation is not authorization to execute. The external host remains responsible for real evidence collection and admission, including currentness and final verification.

Local regression on the portable v1.23 basis: 448 tests passed, including six new dependency-discovery cases covering missing reviews, omitted edges/jobs, transitive precedence, parallel independence, stale/incomplete evidence and conflict. Native Root Cause supported declared-edge-only validation as the surviving tested mechanism, with global causal coverage OPEN. Native Raise the Ceiling returned GAIN for the tested independent-review successor; unmeasured alternatives remain OPEN.

## Adaptive phase planning and implementation handoff

A selected actionable Plan returns the complete route from the present state to the governing goal as dependency-ready phases. Native `run_plan` exposes these in `PlanResult.phases`. Packages with no outstanding declared predecessors share the next phase; packages whose dependencies remain outstanding appear in later phases. A phase is an execution and reassessment boundary, not a commitment to the future validity of the remaining route. The host can develop material work packages at an appropriate granularity without forcing unrelated work into sequence.

Planning alone remains read-only. After presenting the phases, the host offers implementation as an explicit choice when the user has not already authorized it. Upon authorization, the default implementation mode is adaptive: execute only the next admitted phase, obtain actual receipts and independently observe the resulting state, then rerun Plan before dispatching any later phase. The same user authorization covers revised work within its original scope; new authority, cost or materially changed governing goals require fresh admission. An already authorized task does not require repeated approval of in-scope phases.

`PlanningObservation` identifies the current evidence basis, a material state fingerprint and evidence references. The fingerprint excludes mere attempt counters. `plan_phases(observation, request, ...)` requires a fresh PlanRequest and final-plan evidence basis matching that observation. It reruns the native `run_plan`, including candidate evaluation, route fit, missing-information audit and dependency validation. The semantic provider regenerates or revalidates candidate strategies and independently rediscovers dependencies on the new basis; no earlier assessment or phase is automatically inherited. The host may supply the existing route again if it remains best and current. Retain, remove, reorder, parallelize, replace or add future work as supported by the new assessment. Review failed or partially accomplished work rather than presuming the intended state change occurred. Preserve unresolved portfolios and do not dispatch from them. Independently verified goal satisfaction returns a terminal PhasePlan without generating unnecessary work.

Plan owns phase construction and revision assessment. [ICC](../../ICC/ICC%20Specification.md#adaptive-plan-implementation) owns the authorized phase-boundary invocation loop and receipt history; the execution host owns real work, scope admission, state observation and durable checkpoints, and an independent verifier owns the actual completion evidence. No new mandatory controller, general specialist dependency, or automatic external authority is introduced. A phase conflict stops dispatch; a repeated phase on the same material state is not automatically replayed. A finite budget retains the most recent plan for bounded continuation. Verification of real semantic providers and persistent host integration remains separate from deterministic fixture tests.

Native interface: `Tools.plan.run_plan`, `Tools.plan.plan_phases`, `Tools.plan.dependency_phases`; authorized loop: `ICC.icc.run_adaptive_plan`. The 12 adaptive integration tests exercise dependency-ready groups, retained/replaced routes, early closure, failed phases, stale evidence, authority, budget, conflicting evidence and uncertain dispatch. The complete scoped regression suite passed 478 tests in ordinary Python 3.13.5 before source integration. This is bounded controlled evidence, not autonomous semantic-provider or fresh-chat qualification.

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

### 1.1 Identity and definition

Plan is a strategy-development, comparison, synthesis and actionable-plan construction tool.

It transforms an admitted, evidence-grounded goal contract into either:

- one justified actionable plan on a declared basis; or
- a preserved portfolio of admissible, incomparable or unresolved plan candidates, with the discriminators and decisions still required.

Plan owns the semantic judgment about the development and comparison of plans. It does not own goal recovery, mathematical verification as a general capability, architecture diagnosis, causal diagnosis, execution coordination, work execution or completion verification.

### 1.2 Purpose and problem

A useful plan is not merely a sequence of steps. It is a defensible choice among materially different ways of reaching a target, with evidence about why the selected strategy is admissible, feasible and preferable on the declared basis.

A weak planning process can fail by:

- confusing a goal with a proposed method;
- generating several phrasings of one strategy and counting them as distinct;
- applying different standards to different candidates;
- using an arbitrary total score to hide trade-offs;
- treating unknown evidence as failure or success;
- discarding incomparable candidates to meet a quota;
- combining locally attractive components that conflict when combined;
- inheriting parent evaluations without reassessing a synthesized candidate;
- producing a strategy without operational dependencies, resources or contingencies;
- declaring a unique winner when the evidence does not establish one;
- treating a finite search or exhausted budget as proof of global optimality.

Plan addresses these failures through typed inputs, candidate provenance, common evaluation bases, admissibility gates, partial-order comparison, lineage-preserving synthesis, adaptive search and explicit stopping conditions.

### 1.3 Governing goal and goal type

**Bearer X:** the reusable Plan capability in Personal-Tools.

**Target T:** convert an independently recovered governing goal or typed goal bundle into a justified, feasible and actionable plan, or a faithful unresolved portfolio when unique selection is not justified.

**Interpretation I:** a bounded planning invocation with an admitted goal bundle, evidence basis, constraints, protected invariants, evaluation criteria, authority boundary, capability set and declared search budget.

**Satisfaction relation Sigma:** success requires a result that:
- preserves the identity and authority of every admitted governing goal;
- distinguishes goals, methods, constraints, invariants, preferences, evidence and deliverables;
- evaluates materially distinct strategies on a common declared basis;
- rejects only candidates with an evidenced inadmissibility or other licensed elimination reason;
- preserves unresolved and incomparable candidates;
- records synthesis ancestry and independently reassesses every synthesized candidate;
- identifies the selected plan or explains why a portfolio remains;
- supplies the operational detail required for action;
- reports search coverage, evidence limitations, unresolved obligations and reopening conditions;
- does not execute the plan or imply external action authority.

The standing function of Plan, a particular planning invocation and the development of the Plan capability are separate intentional objects. The user's requested task, the intrinsic goal of Plan and the goals of actors represented inside a planning problem are also distinct.

### 1.4 User and task goal alignment

Plan distinguishes at least three levels:

1. **Plan's intrinsic job:** develop and compare strategies while preserving the governing target.
2. **The user's planning request:** the task for which Plan is invoked.
3. **The represented actors' goals:** the goals, constraints and interests of people or organizations affected by the plan.

These levels are not silently merged.

A planning problem may contain several actors, several goals for one actor, and goals that conflict. Each goal retains its own identity, actor attribution, scope, satisfaction predicate and authority. A joint goal is created only when an authorized operation explicitly establishes its meaning and satisfaction relation. A convenient combined description is not sufficient.

### 1.5 Roles and responsibilities

- **Plan:** owns strategy-generation contracts, candidate identity, plan assessment, synthesis, candidate comparison, portfolio preservation, downselection, capability-fit assessment, the Missing Information Audit and final plan construction. It can propose evidence-backed Capability Knowledge Base updates but does not persist them itself.
- **Capability Knowledge Base:** owns the maintained cross-system capability profiles, evidence history, execution-route distinctions and update policy. Plan consumes a versioned snapshot; it does not own or duplicate this shared resource.
- **Host and authorized providers:** supply current capability bindings, live availability, source retrieval, safe test callbacks, semantic candidate generation, evidence admission and durable persistence. A declared route is not automatically callable.
- **Goal:** recovers and types governing goals and their success contracts.
- **Show Me The Math:** formalizes and challenges Plan's mathematical model and the mathematics of a particular goal or candidate.
- **Requirements:** recovers attributed requirements and preferences from admitted evidence.
- **Architect:** evaluates organization relative to a frozen job and protected contract.
- **Multi-Object:** evaluates relations and higher-order interactions among distinct goals, actors, components or candidate objects.
- **Raise the Ceiling:** evaluates finite, evidence-admitted strict improvements and nondominated frontiers on its declared numerical comparison basis.
- **Solve:** evaluates supplied problem-solution candidates against required effects and protections when its receipt contract applies.
- **Root Cause:** discriminates causal generators of evidenced failures.
- **Integrity:** evaluates obligation realization and grounding through support certificates.
- **Question:** evaluates the value of resolving a declared question.
- **Verify:** checks supplied witnesses, obligations, residuals and completion claims.
- **Project Manager:** identifies the observer-only actionable work frontier of a declared project.
- **ICC:** coordinates admitted tool calls, consumes actual receipts, maintains execution state and manages bounded continuation.
- **User or authorized host:** supplies or admits evidence, authority, preferences, capability availability and external-action permission.

These are semantic responsibilities, not mandatory imports. Plan does not import all specialist tools or duplicate their algorithms.

### Persistent-engine strategy boundary

For strategies requiring continuity beyond an invocation, Plan distinguishes the persistent execution host from the semantic supervisor. ChatGPT supplies design, planning, review, exception resolution and bounded execution only during actual invocations; a scheduled prompt does not establish continuous model liveness. Evaluate persistent host feasibility, current route evidence, independently admitted authority, durable queue/recovery, job isolation, concurrency and resource costs, and the handling of semantic exceptions. Construct an explicit handoff (goal/source pin, operation, prerequisites, execution route, resource and authorization envelope, expected output, verification and review trigger) without itself dispatching or operating the queue. Reuse qualified deterministic execution outside ChatGPT where useful; do not assume a local model or a new persistent engine exists. Preserve unresolved strategies when a host is unqualified, and continue independent work through admitted routes. See the current [Capability Knowledge Base](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Documentation/Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision). This is a specification clarification; production Plan integration remains OPEN.

### 1.6 Scope and applicability

Plan applies to bounded strategy-development problems with an identifiable target, a declared decision frame and sufficient evidence to distinguish at least some candidate properties.

It supports:
- one governing goal;
- multiple independently recovered governing goals;
- multiple actors and stakeholder goals;
- hierarchical goals where parent-child composition is evidenced;
- capability-development, deliverable, epistemic and bounded operational goals;
- strategic, organizational, technical and personal planning;
- finite candidate populations and bounded adaptive search;
- single-plan recommendations and multi-plan portfolios.

The initial population target of 20 is the default requested planning profile, not a mathematical requirement for every possible invocation. The count is configurable on an authorized basis.

### 1.7 Non-goals and ownership boundaries

Plan does not:
- define or silently revise the governing goal;
- infer actor authority from actor identity or organizational position;
- assume every stakeholder goal is equally binding;
- invent preferences, objective weights, probabilities or resource availability;
- claim exhaustive generation from a finite candidate set;
- guarantee a unique winner;
- treat a scalar score as a substitute for a declared comparison relation;
- execute tasks, schedule external systems, spend money, send communications or mutate repositories;
- authenticate evidence merely because a provider returned it;
- certify that a plan succeeded before its outcomes are independently witnessed;
- treat a capability profile as proof of current availability;
- assume that a source was searched or a test was run when the host supplied no receipt;
- write or publish a Capability Knowledge Base update without a separate authorized host persistence operation.

## 2. Success and governing conditions

### 2.1 Success criteria

A planning result is successful relative to its declared basis when:

1. the goal bundle and decision frame are admitted;
2. candidate generation and distinctness are reported honestly;
3. each assessed candidate has a common-basis evaluation record;
4. hard constraints and protected invariants are treated as admission gates;
5. comparison results distinguish dominance, known incomparability, equality on declared criteria, OPEN and CONFLICT;
6. synthesis candidates have traceable ancestry and a fresh whole-candidate assessment;
7. the resulting frontier and any downselection are justified;
8. a unique plan is selected only when the selection rule licenses uniqueness;
9. the final plan contains the required operational fields or explicitly records their absence;
10. an independent verification record supports the exact completion claim;
11. the exact Capability Knowledge Base version/commit and current availability snapshot are recorded;
12. the Missing Information Audit attempts admitted retrieval and safe-test routes before escalating a material gap to the user.

A single selected plan is not a success requirement when the evidence supports several incomparable alternatives. In that case, a faithful portfolio and the next discriminating question are the correct result.

### 2.2 Completion and reopening criteria

Closure is always relative to a frozen frame, evidence snapshot, candidate domain, generator and capability registry, authority basis and search budget.

Reopen affected work when any material element changes:
- goal identity, typing, actor attribution or satisfaction predicate;
- goal relationships or parent-child composition;
- hard constraints, protected invariants or authorized preferences;
- evaluation criteria, orderings, units or comparison semantics;
- resource availability, environment or execution context;
- authority or action permissions;
- candidate content, lineage or synthesis compatibility;
- evidence, provenance, freshness or witness status;
- generator family, candidate grammar or search coverage;
- specialist tool version, capability availability or tool contract;
- Capability Knowledge Base version, claim evidence, current availability, route permission or capability preconditions;
- information-source inventory, retrieval coverage or a material unresolved information need.
- dependency, risk or outcome evidence.

A change reopens the affected dependency cone, not automatically every unrelated assessment. The host must supply an admitted dependency map; Plan does not infer semantic invalidation solely from graph proximity.

### 2.3 Constraints

Hard constraints define admissibility. They cannot be compensated for by strength on a preference or optimization dimension.

Examples include a maximum authorized budget, a legal or safety boundary, a fixed deadline, a required actor authorization or a mandatory deliverable.

Preferences and optimization objectives order or distinguish candidates only after admissibility. A preference becomes a comparison coordinate only when its meaning, attribution and authority are explicit.

Resource ceilings can be hard constraints. Resource minimization can be a soft objective. The same subject can appear in both roles only when the two meanings are separately defined.

### 2.4 Invariants and protected capabilities

The following distinctions are invariant:

- goal identity is not a method;
- goal identity is not evidence of goal satisfaction;
- goal identity is not a constraint or preference;
- a stakeholder goal is not automatically a governing goal;
- a candidate's local merit is not whole-plan merit;
- pairwise compatibility is not higher-order compatibility;
- parent evaluation is not a certificate for a synthesized child;
- a rejected selection candidate can remain a valuable synthesis source;
- OPEN is not FAIL;
- absence of evidence is not evidence of absence;
- nondominance is not authorization;
- a finite frontier is not global maximality;
- a plan is not execution;
- a completed work item is not proof of parent-goal satisfaction.

### 2.5 Optimization objectives

Plan seeks:
- goal fidelity;
- evidence quality;
- feasibility;
- robustness;
- useful coverage of strategic alternatives;
- justified reduction of uncertainty;
- preservation of valuable trade-offs;
- synthesis gain without loss of protected behaviour;
- actionable completeness;
- efficient use of tool calls and human attention.

No universal scalar utility is adopted. A weighted aggregate is permitted only when the weights, units, interpretation, authority and compensation rules are explicitly admitted. The unaggregated frontier remains available.

### 2.6 Authority and gates

Plan may recommend, compare, synthesize and produce work packages. It does not authorize their external execution.

External actions require a separate authority path. A capability being available does not grant permission to use it. A plan's recommendation is not a mutation instruction.

## 3. Inputs, outputs and state

### 3.1 Planning problem

Represent an admitted planning problem as:

\[
\Pi=(G,R,C,I,O,E,K,A,Q,\Gamma,B,\mathcal{B}_{cap},\mathcal{M}_{info})
\]

where:

- \(G\): typed goal objects and actor attributions;
- \(R\): attributed requirements and preferences;
- \(C\): hard constraints;
- \(I\): protected invariants;
- \(O\): authorized optimization criteria;
- \(E\): evidence ledger and provenance;
- \(K\): frozen decision and comparison context;
- \(A\): authority, gates and action permissions;
- \(Q\): resource, environment and capability declarations;
- \(\Gamma\): candidate generators and declared search domain;
- \(B\): time, call, human-attention and other search budgets;
- \(\mathcal{B}_{cap}\): the versioned Capability Knowledge Base snapshot and cited capability claims;
- \(\mathcal{M}_{info}\): the Missing Information Audit ledger, including retrieval, testing, user-decision and authorization dispositions.

The tuple is a typed accounting model. It does not imply that every field is a scalar or that every field is supplied by one provider.

The Capability Knowledge Base is the maintained cross-system source for strengths, limitations, conditions, route suitability and evidence. It is not a live availability guarantee or an executable registry. Plan records the exact knowledge-base commit/version used and obtains a fresh availability snapshot for any route whose current state can change the decision. The Missing Information Audit is Plan's obligation to discover material gaps and resolve them through existing evidence, connected sources and safe tests before asking the user for information the system can obtain itself.

### 3.2 Goal bundle

Each goal object contains, to the extent material:

- stable goal ID;
- bearer or actor;
- intentional-object type;
- target;
- interpretation and scope;
- satisfaction predicate;
- constitutive dimensions;
- constraints and invariants kept separate from the target;
- evidence requirements;
- authority and source;
- parent or related-goal references;
- reopening conditions;
- unresolved coordinates.

A goal bundle preserves distinct goal IDs. Relationships such as SUPPORTS, CONFLICTS, CONTRIBUTES_TO, DEPENDS_ON, CONSTRAINS or COMPOSES_WITH require typed evidence. A relationship label is not itself proof of the relationship.

### 3.3 Candidate plan

A candidate \(p\) contains:

- candidate ID and version;
- strategy statement and strategic mechanism;
- typed strategy signature;
- component inventory;
- action or work-package sequence;
- dependency graph;
- actor and responsibility assignments;
- resource profile and assumptions;
- expected outcomes and observable indicators;
- risk register;
- contingencies and recovery routes;
- decision gates and stop conditions;
- evidence and provenance;
- generator identity and generation basis;
- parent candidate IDs and synthesis lineage;
- evaluation basis and assessment records;
- candidate status and unresolved coordinates;
- work-unit-to-system and execution-route assignments;
- the capability claim IDs supporting each assignment;
- current availability, permission, resource and security checks;
- route dependencies, data transfers, fallbacks and unresolved capability gaps.

A candidate can be a strategic outline during early rounds. It cannot be represented as an actionable final plan until the operational fields required by §5.11 are supplied or explicitly left OPEN.

### 3.4 Candidate status

Candidate-level dispositions are:

- `ADMISSIBLE`: every applicable hard gate passes on the current basis;
- `REJECTED`: at least one applicable hard gate is conclusively failed;
- `OPEN`: one or more material gates or evidence requirements remain unresolved;
- `CONFLICT`: admitted evidence materially contradicts itself;
- `TYPE_OPEN`: a material intentional object or requirement cannot yet be typed;
- `STALE`: the assessment basis no longer matches the current frame;
- `DUPLICATE_RELATIVE`: equivalence with another candidate is established on the declared strategy basis.

A candidate can carry several issue labels while having one aggregate disposition. A confirmed hard failure does not erase other unresolved findings.

### 3.5 Outputs

A Plan result contains:

- frozen problem and evidence basis;
- goal bundle and relationship record;
- generator and candidate-coverage record;
- candidate archive and distinctness classes;
- candidate assessment ledger;
- admissible, rejected, OPEN, CONFLICT and stale populations;
- confirmed and possible nondominated frontiers;
- synthesis proposals, outcomes and lineage;
- downselection rounds and reasons;
- selected plan or unresolved portfolio;
- final actionable plan fields;
- exact Capability Knowledge Base version and commit, current availability snapshot and route-fit ledger;
- Missing Information Audit ledger, source coverage, attempted retrieval/test routes and user-escalation decisions;
- proposed capability-knowledge updates and host persistence receipts where available;
- verification obligations and witnesses;
- remaining questions, risks, assumptions and reopening conditions;
- actual tool receipts and continuation state.

### 3.6 State

At iteration \(t\), Plan state is:

\[
S_t=(\Pi_t,\mathcal{A}_t,\mathcal{D}_t,\mathcal{V}_t,
\mathcal{F}_t,\mathcal{U}_t,\mathcal{L}_t,\mathcal{H}_t)
\]

where:
- \(\mathcal{A}\): append-preserving candidate archive;
- \(\mathcal{D}\): candidate distinctness and equivalence record;
- \(\mathcal{V}\): evidence and assessment ledger;
- \(\mathcal{F}\): admissible and nondominated frontiers;
- \(\mathcal{U}\): unresolved obligations and conflicts;
- \(\mathcal{L}\): synthesis lineage;
- \(\mathcal{H}\): search history, budgets and checkpoint state.

The archive preserves rejected, dominated and superseded candidates for provenance and possible component reuse. Removal from the active selection frontier does not mean deletion from the archive.

## 4. Mathematical foundations

### 4.1 Typed intentional objects and actor goals

Let \(X\) be the set of admitted intentional or control objects. Let \(\kappa:X\rightarrow T_X\) assign a type before goal or hierarchy interpretation.

Only objects admitted as goal-bearing enter \(G\). Constraints, invariants, gates, validation tasks, standing mandates and maintenance obligations retain their own types.

The current native Goal interface recovers one governing GoalObject per successful invocation. When multiple distinct admissible GoalObjects are supplied as competing candidates in one invocation, it returns `OPEN` with `PLURAL_GOVERNING_GOALS`; it does not construct a joint goal. A multi-goal Plan input therefore preserves separately recovered Goal results as separate goal records. If Goal returns a plural OPEN result, the host must resolve the typing or independently recover the distinct goals before treating them as admitted members of a goal bundle. Plan never converts a plural result into one joint target by convenience.

For each \(g\in G\), define:

\[
g=(id_g,actor_g,type_g,T_g,I_g,\Sigma_g,scope_g,authority_g)
\]

where \(T_g\) is the target, \(I_g\) its interpretation, and \(\Sigma_g\) its satisfaction predicate.

The actor relation is explicit. It is not inferred from a document heading, hierarchy position or tool availability.

### 4.2 Goal relationship structure

Let \(R_G\) be a set of typed, evidenced relations among goal objects. The graph may contain support, conflict, contribution, dependency, constraint and composition relations.

A plan may address several goals without collapsing them. A joint-goal representation is admitted only when its actor, target, scope, satisfaction predicate and authority are separately established.

Where goals conflict, Plan records the conflict and the authority or decision rule required to resolve it. It does not silently assign weights to actors or goals.

### 4.3 Requirements, constraints, invariants and objectives

These are separate typed sets:

- \(C\): hard admissibility constraints;
- \(I\): protected invariants;
- \(R_m\): mandatory requirements;
- \(R_p\): preferences;
- \(O\): authorized optimization criteria.

A requirement can be a hard gate or a preference only after its type and authority are established. An optimization coordinate cannot silently become a hard constraint, and a hard constraint cannot silently become a compensable score.

### 4.4 Evidence record

An evidence item is:

\[
e=(id,claim,source,authority,basis,scope,method,time,
freshness,status,limitations)
\]

The record identifies what the evidence supports and what it does not support.

Evidence status is claim-relative. A source citation, tool receipt, host assertion, empirical observation, exhaustive finite check and mathematical proof are different witness classes. Plan does not treat them as interchangeable.

A witness is usable for a current comparison only when its source, scope, interpretation, basis and freshness satisfy the relevant evidence contract. Stale or conflicting evidence cannot silently support a current PASS.

### 4.5 Evaluation criteria and ordered domains

Each authorized criterion is:

\[
o_j=(id_j,D_j,\succeq_j,unit_j,polarity_j,scope_j,evidenceRule_j)
\]

where \(D_j\) is its value domain and \(\succeq_j\) its declared preference ordering.

A criterion can use exact numeric, interval, ordinal, categorical or structured values. Its ordering may be partial rather than total. Units, polarity, scope and conversion rules are explicit.

For minimization criteria, the ordering is defined so that the preferred direction is consistent with \(\succeq_j\). This does not license converting unlike criteria into a common scalar.

Each candidate assessment contains a value and an evidence disposition for each applicable criterion. `NOT_APPLICABLE` requires a reason and witness. Missing values are not treated as zero, average, neutral or worst.

For a maximizing interval value \(x=[l_x,u_x]\) and \(y=[l_y,u_y]\), robust weak preference is established only when \(l_x\geq u_y\). Robust strict preference is established only when \(l_x>u_y\). The interval must represent a declared admissible value set or bound with explicit semantics. A statistical confidence interval is not automatically a hard bound; its confidence level, sampling model and interpretation remain part of the evidence contract. Overlapping uncertainty intervals remain `OPEN` unless the criterion explicitly defines a valid set-valued ordering. For ordinal values, the ordering must be supplied as an admitted ordered domain. For qualitative or categorical values, no lexical or intuitive order is inferred. An unknown or incomparable value is not silently removed from the comparison.

If a criterion is inapplicable to one candidate, the frame must define a valid conditional comparison or provide a justified non-applicability witness. Otherwise the pairwise comparison remains `OPEN`.

### 4.6 Comparison frame

All candidates in one comparison round share a frame:

\[
K=(G,C,I,R_m,O,context,resources,evidenceVersion,
authorityVersion,criteriaVersion,capabilityKnowledgeVersion,availabilitySnapshotVersion)
\]

A candidate assessed on another frame is not compared as if the frames were identical. It is stale or requires an explicitly justified mapping to the current frame.

The candidate population, generator basis and continuation scope are also recorded for any frontier or closure claim.

### 4.7 Strategy identity and equivalence

Let \(\sigma_K(p)\) be the typed strategic signature of candidate \(p\), covering result-relevant mechanisms, sequence, dependency structure, actor allocation, resource strategy, decision policy and risk response.

Textual difference alone does not establish strategic difference.

Define:

\[
p\sim_K q
\]

only when equivalence of their relevant strategic behaviour is established on the declared context and observation basis. The equivalence relation must be reflexive, symmetric and transitive on the admitted equivalence domain.

When equivalence is unresolved, candidates are not silently merged or counted as distinct with certainty. Record `DISTINCTNESS_OPEN`.

The count of distinct strategies is the number of established equivalence classes, not the number of candidate IDs or descriptions.

A practical signature is a typed tuple of:
- intended outcome and goal coverage;
- primary mechanism;
- action sequence and dependency topology;
- actor and responsibility allocation;
- resource strategy and timing;
- decision and feedback policy;
- risk response and contingency policy;
- relevant operating assumptions.

A provider may return `SAME`, `DISTINCT`, `OPEN` or `CONFLICT` for a candidate pair. `SAME` claims must form a consistent equivalence relation. If A is equivalent to B and B to C, but A is declared distinct from C on the same basis, the distinctness ledger is `CONFLICT`; it cannot form classes by arbitrary clustering. A complete pairwise relation is not mandatory when a sound typed signature proof establishes a result, but every shortcut and its coverage basis must be recorded.

### 4.8 Strategy distinctness provider contract

A strategy-signature provider returns:
- candidate IDs and versions;
- the signature schema and provider version;
- typed signature dimensions and their interpretation;
- the frozen comparison basis;
- source evidence and coverage limitations;
- pairwise `SAME`, `DISTINCT`, `OPEN` or `CONFLICT` judgments;
- a witness for every claimed load-bearing difference or equivalence.

`DISTINCT` requires at least one evidenced difference in a result-relevant strategic dimension. Wording, formatting, ordering of prose or an unexplained label is insufficient.

`SAME` requires evidence that all declared result-relevant signature dimensions are equivalent for the declared contexts. `SAME` claims must be consistent with an equivalence relation. `OPEN` means the provider cannot establish either relation. `CONFLICT` means the admitted evidence is contradictory or the pairwise relation violates the required consistency conditions.

For \(n\) candidates, the complete unordered pair inventory contains \(n(n-1)/2\) pairs. With 20 candidates this is 190 pairs. A smaller comparison inventory is accepted only with a sound signature-coverage certificate that accounts for the omitted pairs.

The exact distinct-class count is certified only when the equivalence relation is complete or a stronger typed signature proof covers the omitted comparisons. Otherwise the count is OPEN and the initial target of 20 is not certified.

### 4.9 Criterion-comparison provider contract

A criterion provider returns a typed comparison receipt containing:
- criterion ID and version;
- left and right candidate IDs;
- comparison-frame identity;
- value domains, units and polarity;
- source value records and evidence references;
- comparator identity and version;
- result: `BETTER`, `EQUIVALENT`, `WORSE`, `INCOMPARABLE`, `OPEN`, `CONFLICT` or justified `NOT_APPLICABLE`;
- explanation of the relation and any limitations.

The comparator is specific to the criterion's declared domain. Numeric comparison, interval comparison, ordinal comparison and qualitative relation comparison are not interchangeable implementations.

A comparator result from a different frame, unit, criterion version or evidence basis is stale unless a validated conversion or migration explicitly admits it.

### 4.10 Synthesis compatibility provider contract

A synthesis certificate identifies:
- the new candidate and all parent candidate IDs;
- the exact selected component IDs and source locations;
- component interface and role mappings;
- pairwise compatibility routes and their evidence;
- the full-joint interaction route and its evidence;
- actor-goal effects and conflict disposition;
- dependency and sequencing validation;
- resource feasibility by resource and time;
- hard-constraint and invariant results;
- unresolved interactions and reopening conditions.

Its aggregate disposition is:
- `PASS` only when every required pairwise and joint check passes;
- `FAIL` when a confirmed hard incompatibility is established;
- `OPEN` when a required interface, interaction, resource or authority check is missing or unresolved;
- `CONFLICT` when admitted evidence contradicts itself.

The certificate is not a substitute for reassessing the synthesized candidate's whole goal fit and comparison vector. It licenses the composition to enter fresh candidate assessment, not automatic frontier admission.

### 4.11 Checkpoint persistence provider contract

The checkpoint provider accepts a complete checkpoint record and returns an actual persistence receipt containing:
- checkpoint ID and content hash;
- stored representation and schema version;
- storage provider and version;
- evidence basis and creation identity;
- retrieval locator or stable reference;
- write result and any limitations.

A checkpoint is durable only when the host supplies and independently validates the persistence receipt. A Python object retained in process memory is not a durable checkpoint.

On resume, the host verifies content identity, schema compatibility, evidence and capability versions, current frame, prior receipts and pending obligations. A mismatch reopens affected claims and cannot be silently repaired by trusting a summary.

## 5. Mathematical model

### 5.1 Goal-relative plan fit

For candidate \(p\) and goal \(g\), define a typed fit judgment:

\[
Fit(p,g)\in\{PASS,FAIL,OPEN,CONFLICT,NOT\_APPLICABLE\}
\]

The judgment describes whether the candidate's declared strategy is supported as a means of contributing to the goal. It is not evidence that the goal has already been achieved.

The goal bundle also defines which goals are governing, mandatory, stakeholder, affected-party or contextual. These roles require authority or evidence; they are not inferred from actor identity.

A candidate can be rejected for a confirmed violation of a mandatory governing goal or constraint. A conflict among actor goals remains a conflict unless an authorized priority or reconciliation rule resolves it.

### 5.2 Candidate generation and the initial population

Let \(\Gamma=\{\gamma_1,\ldots,\gamma_m\}\) be the admitted candidate generators and let \(B_G\) be the generation budget.

\[
Gen(\Pi,\Gamma,B_G)\rightarrow(P_0,W_G)
\]

where \(P_0\) is the generated candidate set and \(W_G\) records generator identity, versions, search domain, assumptions, attempts, failures, exclusions and coverage limitations.

The default target is:

\[
N_0=20
\]

The initial target is 20 established distinct strategy classes, not 20 differently worded records.

If fewer than 20 distinct strategies can be established within the declared budget, Plan reports the actual count, the unresolved distinctions and the search boundary. It does not pad the population.

If more than 20 materially distinct candidates are generated, the host-declared sampling or admission rule records which enter the initial comparison and which remain in the archive. Sampling is not a claim that excluded candidates are inferior.

A finite generator population is complete only relative to its declared grammar or search domain. It is not exhaustive over all possible strategies.

### 5.3 Candidate admissibility

For each candidate, define hard gates:

\[
H(p)=\{h_1(p),\ldots,h_n(p)\}
\]

Each gate has a typed result `PASS`, `FAIL`, `OPEN` or `CONFLICT`, supported by evidence.

Aggregate admissibility is:

\[
Adm(p\mid\Pi)=
\begin{cases}
REJECTED,&\exists h\in H(p):h=FAIL\\
CONFLICT,&\text{material contradictory evidence prevents a stable gate result}\\
OPEN,&\text{no confirmed failure and at least one material gate is OPEN}\\
ADMISSIBLE,&\forall h\in H(p):h=PASS
\end{cases}
\]

A confirmed hard failure cannot be compensated for by superior preference values. Unknown is not PASS. Unknown is also not a confirmed FAIL.

Applicable gates include goal fit, hard constraints, protected invariants, authority, type validity, structural coherence and resource ceilings.

### 5.4 Candidate assessment on a common basis

For each admissible candidate \(p\), define its assessment vector:

\[
V_K(p)=(v_1(p),v_2(p),\ldots,v_d(p))
\]

Each \(v_j(p)\) is evaluated using the same criterion definition, units, context, evidence rule and polarity for every candidate in the comparison frame.

Assessment is not complete merely because every coordinate has a value. Its evidence must also be current and adequate for the claim.

The common assessment basis prevents one candidate from receiving favourable assumptions or a weaker evidence standard without an explicit and justified frame change.

If \(O\) is empty, the model has no objective coordinate on which to establish strict preference. The empty vector cannot create a unique winner. Plan can still apply hard admissibility gates and return the admissible portfolio, but a selection requires an explicitly authorized decision rule or additional criteria.

### 5.5 Directional dominance

For candidates \(p,q\) admitted on the same frame, define weak coordinate-wise preference:

\[
p\succeq_K q
\iff
\forall j\in O,\;v_j(p)\succeq_j v_j(q)
\]

where every comparison is valid and evidenced.

Define strict Pareto dominance:

\[
p\succ_K q
\iff
p\succeq_K q
\land
\exists j\in O:\;v_j(p)\succ_j v_j(q)
\]

The relation is evaluated directionally. A known disadvantage on one coordinate disproves that direction of dominance. Missing evidence can leave the reverse direction OPEN.

For each ordered pair, return one of:

- `DOMINATES`: every coordinate comparison is established and at least one is strictly better;
- `DOMINATED_BY`: the reverse relation is established;
- `EQUAL_ON_DECLARED_CRITERIA`: every coordinate is equivalent on the declared basis;
- `INCOMPARABLE`: the known values establish a trade-off or partial-order incomparability in both directions;
- `OPEN`: missing, stale or insufficient evidence could change the relation;
- `CONFLICT`: contradictory evidence or incompatible frames prevent a stable comparison.

A comparison on different frames is not a dominance result.

The pairwise comparison is directional. For a proposed direction \(p\succeq_K q\):
- a known worse or known incomparable coordinate disproves that direction;
- a missing, stale or conflicting coordinate leaves the direction OPEN or CONFLICT unless another known coordinate already disproves it;
- all coordinates must be established as weakly preferred or equivalent to confirm weak dominance;
- at least one coordinate must be established as strictly preferred to confirm strict dominance.

This permits a known trade-off to establish incomparability even when other coordinates remain OPEN, while preventing an unknown coordinate from being treated as favourable.

### 5.6 Confirmed and possible frontiers

Let:

\[
A_K=\{p:Adm(p\mid\Pi)=ADMISSIBLE\}
\]

The confirmed nondominated frontier on a fully resolved finite comparison set is:

\[
F_K=\{p\in A_K:\nexists q\in A_K,\;q\succ_K p\}
\]

When some comparisons are OPEN, distinguish:

- **Possible frontier:** admissible candidates not yet confirmed dominated.
- **Certified relative frontier:** admissible candidates for which all relevant pair comparisons are resolved and no admitted candidate dominates them.
- **Open comparison set:** candidate pairs whose dominance relationship remains unresolved.
- **Candidate admission set:** candidates whose own hard-gate status remains OPEN or CONFLICT.

Do not describe the possible frontier as a certified Pareto frontier. Do not discard an OPEN candidate merely because it is absent from the certified frontier.

The frontier is relative to the declared candidate population and frame. Global maximality requires independent evidence that the admissible successor space and its coverage are adequately established.

### 5.7 Portfolio and diversity preservation

The portfolio is not automatically a ranked list.

A portfolio can preserve:
- all certified nondominated candidates;
- admissible candidates with unresolved comparisons;
- candidates that are not currently selectable but contain a uniquely valuable component for synthesis;
- distinct strategic families where a declared coverage requirement makes that diversity material.

Diversity is not a compensating quality score. A weak candidate does not become admissible because it is unusual. A dominated candidate can remain in the archive as a synthesis source without remaining on the selection frontier.

If a smaller representative portfolio is required, its coverage objective, selection rule and omissions are declared. No representative subset is presented as the complete frontier unless it is complete.

### 5.8 Synthesis and recombination

Let \(C(p)\) be the typed component set of candidate \(p\). A synthesis proposal selects components from one or more parent candidates and defines an integration map:

\[
s=Compose(\{p_1,\ldots,p_k\},M)
\]

where \(M\) specifies component selection, interface mapping, sequence, responsibility and conflict resolution.

Synthesis requires:

1. stable parent identities and current source assessments;
2. a traceable source for every inherited component;
3. typed component interfaces;
4. pairwise compatibility evidence where applicable;
5. a full-joint interaction assessment where higher-order interaction can matter;
6. resource and dependency feasibility for the combined whole;
7. goal-fit and constraint checks for every affected goal;
8. preservation of all protected invariants;
9. explicit handling of conflicts and OPEN interfaces.

Pairwise compatibility does not prove whole-composition compatibility. Individually feasible components can exceed a combined resource ceiling. A combined sequence can introduce a cycle or deadlock absent from each parent. A component can change meaning when placed in a different role.

Every synthesized plan receives a new ID and lineage record. Parent evaluations are not inherited as proof. The synthesized whole is a new candidate and is reassessed from the beginning on the current frame.

Synthesis can be rejected, remain OPEN or produce a candidate. It is never assumed to improve the parents merely because it contains their strongest components.

A component interface record includes its role, inputs, outputs, preconditions, postconditions, actor, resource profile, time window and provenance. A composition is admissible only when all applicable pairwise interfaces and the full joint interaction pass. Pairwise PASS does not imply joint PASS.

For a resource \(r\) with capacity \(cap(r,t)\) at time \(t\), a composition must satisfy:

\[
\sum_{c\in S} use(c,r,t)\leq cap(r,t)
\quad\text{for every applicable }(r,t).
\]

Unknown use or capacity leaves feasibility OPEN. Shared or non-additive resources require an explicitly declared allocation model rather than simple summation.

### 5.9 Adaptive search and next-operation selection

At each state, Plan identifies material unresolved questions and candidate branches.

A next operation is admissible only when:
- it is relevant to a live goal-relative obligation;
- an available capability or evidence route can address it;
- its authority and evidence basis are admitted;
- its possible result can affect admissibility, the frontier, synthesis compatibility, the final plan or a declared residual;
- its cost fits the remaining budget or is explicitly escalated.

Where a finite candidate set, deterministic prediction model and trustworthy observation oracle are available, a minimax discriminator can reduce the worst-case surviving set:

\[
q^*\in\arg\min_{q\in Q}\max_y |P_{q,y}|
\]

This rule applies only under its stated assumptions. Unequal costs, uncertain outcomes, incomplete candidate spaces or unavailable oracles require a different declared decision basis. Expected information gain requires an admitted probability model; Plan does not invent one.

Failed tests and negative evidence remain in the search record. A failure can change the next generator, tool or discriminator. Repeating an unchanged operation on an unchanged basis does not count as new search coverage.

### 5.10 Progressive downselection

The default reporting schedule is:

\[
N=(20,10,5,3,1)
\]

These are target population sizes for successive review checkpoints, not compulsory elimination quotas.

At each checkpoint:
1. update candidate admissions and pairwise comparisons;
2. archive every candidate and every reason for its disposition;
3. remove a candidate from the active selection frontier only on an admissible reason;
4. identify components from eliminated candidates that remain eligible for synthesis;
5. create and fully reassess any synthesized successors;
6. retain incomparable candidates;
7. record whether the target population size was reached.

If 11 candidates remain admissible and incomparable at a checkpoint targeting 10, all 11 remain. The quota is reported as unmet. Plan may request a discriminator, broaden or revise the search on an authorized basis, or preserve the larger portfolio.

If only four distinct candidates are available at a checkpoint targeting five, Plan does not invent a fifth.

A single candidate is selected only when:
- it is admissible;
- every material hard gate is resolved;
- the comparison basis is current;
- every relevant competing candidate is rejected, dominated or otherwise removed by a declared authorized rule;
- no unresolved comparison could change the recommendation;
- the final-plan completeness requirements pass.

If multiple candidates remain equal or incomparable, preserve them. An explicit user decision can select among them, but the result is labelled as an authorized choice rather than a mathematically unique winner.

### 5.11 Final actionable plan

A final plan contains, where applicable:

- selected strategy or surviving portfolio;
- governing goals and actor-goal mapping;
- scope and intended outcomes;
- assumptions and evidence basis;
- ordered work packages;
- dependency graph and critical prerequisites;
- accountable actors and required approvals;
- resource requirements and allocation;
- milestones and decision gates;
- observable acceptance criteria;
- risks, failure modes and contingencies;
- rollback, recovery or alternative routes;
- communication and coordination requirements;
- unresolved decisions and OPEN obligations;
- completion witnesses and independent verification requirements;
- reopening conditions and change triggers.

Let the work-package dependency graph be \(D_W=(V_W,E_W)\). Ordinary sequential execution requires a directed acyclic graph. A cycle is admissible only when it is explicitly modelled as a bounded iterative process or a justified fixed-point procedure with entry conditions, transition semantics, stopping criteria, failure handling and verification.

Project Manager may identify the actionable work frontier from the declared inventory. Its output does not establish that the inventory is complete or authorize task execution.

### 5.12 Stopping and relative closure

A Plan invocation can stop with:

- `PLAN_SELECTED_RELATIVE`: one plan is justified on the current declared basis;
- `PORTFOLIO_PRESERVED_RELATIVE`: multiple admissible candidates remain and no unique selection is justified;
- `OPEN`: a material discriminator, gate, evidence item or dependency remains live;
- `BLOCKED`: required authority, capability or input is unavailable;
- `CONFLICT`: admitted evidence or requirements materially conflict;
- `BUDGET`: the declared search budget is exhausted before closure;
- `GENERATOR_EXHAUSTED_RELATIVE`: the declared generator domain is exhausted, without a global impossibility claim;
- `NO_ADMISSIBLE_CANDIDATE_RELATIVE`: no candidate in the declared set passes admissibility, without a claim that no possible strategy exists.

A finite search, empty frontier or exhausted budget never proves global optimality by itself.

### 5.13 State transitions and immutable history

The Plan state is updated through typed transitions such as:
- `GOAL_ADMITTED`;
- `FRAME_FROZEN`;
- `CANDIDATE_GENERATED`;
- `DISTINCTNESS_ASSESSED`;
- `GATE_ASSESSED`;
- `CRITERION_ASSESSED`;
- `DOMINANCE_ESTABLISHED`;
- `SYNTHESIS_PROPOSED`;
- `SYNTHESIS_REJECTED`;
- `SYNTHESIS_ADMITTED`;
- `FRONTIER_UPDATED`;
- `ROUND_CLOSED_RELATIVE`;
- `CHECKPOINT_CREATED`;
- `CHECKPOINT_RESUMED`;
- `BASIS_CHANGED`;
- `ASSESSMENT_STALE`;
- `PLAN_SELECTED`;
- `PORTFOLIO_RETURNED`.

Each transition records its sequence, operation, prior and resulting state identities, comparison basis, source, actual receipt references, affected obligations, disposition and reason.

The candidate archive, negative evidence, conflicts, rejected synthesis attempts and prior frontiers are append-preserving. A later correction marks a record stale or superseded; it does not erase the history that explains the earlier decision.

### 5.14 Checkpoint and re-entry model

A checkpoint contains:
- planning problem ID and frozen frame/version;
- goal and requirement identities;
- evidence snapshot/version;
- candidate IDs, versions and content hashes;
- distinctness and pairwise comparison records;
- active, possible, certified and unresolved frontiers;
- synthesis lineage and outstanding compatibility checks;
- generator identities, versions and continuation positions;
- pending obligations and actual specialist receipts;
- capability registry/version;
- remaining budgets;
- transition-log identity and checkpoint provenance.

For a material delta \(\Delta\), let \(Changed(\Delta)\) identify the changed input objects. Given an admitted dependency map \(D\), the affected claims are the transitive dependency cone:

\[
Affected(\Delta)=Closure_D(Changed(\Delta)).
\]

Only those claims are reopened when the dependency map is adequate. If the map is incomplete or its semantic coverage is unknown, Plan conservatively reopens every claim that could depend on the changed frame or input. Old results remain preserved but cannot support a current-basis claim.

Resume requires checkpoint integrity, matching or explicitly migrated basis identities, current capability declarations and preservation of all prior receipts. A missing or mismatched checkpoint is OPEN, not an invitation to reconstruct success from a summary.

### 5.15 Capability fit and execution-route assignment

A plan is not operationally grounded until its material work units are matched to actual capabilities and execution routes.

Let W(p) be the typed work units in candidate p and R be the available execution routes. A route is a concrete invocation path, not merely a platform name. Examples include ChatGPT reasoning, ChatGPT-hosted Python, a GitHub connector operation, direct local PowerShell/Python, a GitHub-hosted Actions runner, a GitHub self-hosted Actions runner, an ICC host callback and a Personal-Tools module invoked in an admitted host.

For work unit w and route r, define:

\[
Fit(r,w\mid\mathcal{B}_{cap},A_t)\in
\{PASS,FAIL,OPEN,CONFLICT,STALE\}
\]

where the judgment uses the versioned capability claims in the knowledge base and the current availability/authority snapshot A_t.

A PASS requires all applicable claims to be VERIFIED_RELATIVE, current positive evidence matching the exact operation, workload, environment and evidence basis, a current AVAILABLE route, explicit permission, and witnessed preconditions. The qualifying positive evidence classes are direct observation, controlled test or representative-workload test. A synthetic test only covers its declared synthetic workload; official documentation, inference, historical reports, stale evidence or an untested hardware estimate cannot independently establish PASS. An UNAVAILABLE route or explicit permission denial is FAIL for current execution without rewriting the general capability claim. Unknown availability or unresolved preconditions remain OPEN.

A work unit can require a composed route. For example, ChatGPT can perform semantic interpretation, a Personal-Tools module can supply a specialized deterministic judgment, ICC can coordinate exposed callbacks, a local computer can process local files, and GitHub can preserve source history. These are different roles in one route composition, not competing claims that one system performs every stage.

Route evaluation records:
- operation and required output/evidence;
- system and exact route;
- capability claim IDs and evidence quality;
- current availability and permission;
- data location and transfer requirements;
- software and environment compatibility;
- security/trust boundary;
- CPU, memory, storage, context, network, time and quota needs;
- financial and non-financial cost;
- reliability, observability and recovery;
- coordination overhead and user burden;
- fallback route and the consequences of failure.

A candidate may assign different stages to different systems. Plan evaluates the complete route and its interfaces, not only isolated component suitability. No universal ranking among ChatGPT, the local computer, GitHub, ICC or Personal-Tools is assumed.

### 5.16 Autonomous missing-information audit

Plan constructs a set N of material information needs from the admitted goal, requirements, constraints, candidate space, capability assignments and verification obligations.

For each need n, Plan records:
- the missing fact or evidence;
- why it matters and which decisions it can change;
- sources and records already checked;
- available retrieval or safe test routes;
- the responsible capability and next action;
- a typed disposition and closure witness.

The dispositions are:

\[
Status(n)\in\{
KNOWN\_CURRENT,KNOWN\_HISTORICAL,RETRIEVABLE,TESTABLE,
USER\_DECISION\_REQUIRED,AUTHORIZATION\_REQUIRED,
INACCESSIBLE,CONFLICT,NOT\_NEEDED,OPEN
\}.
\]

The host exposes retrieval and test callbacks for sources it can actually access. Plan invokes declared retrieval routes first, then declared safe-test routes. It records each attempted route and returned receipt. A route that is declared but not exposed remains RETRIEVABLE or TESTABLE; Plan does not pretend it ran. Historical evidence triggers a currentness check, and unknown freshness remains OPEN. The audit distinguishes blocking from non-blocking gaps.

Plan checks the current conversation and admitted facts, this knowledge base, prior receipts, relevant repository and Library files, connected applications, public sources where freshness matters, and authorized live probes or tests. It does not ask the user to repeat information already available through those routes.

A question is directed to the user only when the unresolved item is a genuine personal preference or priority, an authorized decision, a private fact unavailable through connected sources, or explicit permission for an external action. If a retrieval or test route remains available but has not run, Plan preserves the pending action rather than asking the user to do the system's work. An unknown that does not materially affect the current decision remains recorded but does not block unrelated work.

The audit runs at intake, after goal/requirements recovery, before capability-sensitive candidate generation, after material discoveries, before synthesis where interfaces or resources matter, and before final route assignment. It repeats when evidence, environment, authority or the comparison frame changes.

The audit is complete relative to a frozen decision frame when each material need is known, assigned a retrieval/test action, escalated for a user decision or authorization, or explicitly retained as a non-blocking OPEN item. An unanswered question is not silently treated as resolved.

### 5.17 Capability knowledge updates

When a test, failure, installation, version change, connector change, permission change or actual workload produces material capability evidence, Plan creates or updates the relevant knowledge-base claim rather than appending a new report.

An update must preserve:
- the exact system and execution route;
- version and environment;
- actual operation and workload class;
- evidence class and result;
- negative evidence and limitations;
- source receipt and commit provenance;
- the conditions under which the claim becomes stale.

Synthetic mechanism tests remain distinct from representative workload evidence. Conflicting observations remain CONFLICT until their differing scope or basis is resolved. A changed claim reopens only the Plan assessments that depend on it, using the admitted dependency map. The native update operation returns a PENDING_HOST_PERSISTENCE snapshot; the host must commit the updated knowledge source and return the exact commit before the snapshot is admitted as persisted planning evidence.

The knowledge base is a shared information resource, not a new tool or mandatory runtime import. Plan consumes it directly; ICC receives only the capabilities and bindings that its host actually admits.

## 6. Mathematical justification

### 6.1 Product-order dominance

Assume each criterion ordering \(\succeq_j\) is a partial order on its declared domain. The product relation \(\succeq_K\), defined coordinate-wise, is also a partial order:

- reflexivity follows from reflexivity of every \(\succeq_j\);
- antisymmetry follows because equality in both directions on every coordinate implies equality of the product tuple;
- transitivity follows coordinate-wise from transitivity of every \(\succeq_j\).

Strict dominance, defined as weak product preference plus at least one strict coordinate, is irreflexive and transitive.

This supports Pareto-frontier reasoning without a scalar aggregate. It does not prove that the supplied criteria are complete, correctly interpreted or authorized.

### 6.2 Sound elimination proposition

If \(p\) and \(q\) are admissible on the same frozen frame and \(p\succ_K q\) is established with valid evidence for every coordinate, then \(q\) is not a nondominated selection candidate on that frame.

This licenses removal of \(q\) from the active selection frontier. It does not license deletion of \(q\) from the archive or loss of its components, provenance, negative evidence or synthesis contribution.

### 6.3 Unknown-preservation proposition

If at least one material hard gate or comparison coordinate is OPEN and no independent evidence establishes a decisive failure, the candidate cannot be classified as ADMISSIBLE or REJECTED solely from that unknown.

This follows from the distinction between failure of a proposition and absence of a witness for it. The result remains OPEN until a discriminator or authority resolves it.

### 6.4 Synthesis is not monotonic

Two parent candidates can each satisfy a resource limit \(b\):

\[
r(p_1)\leq b,\qquad r(p_2)\leq b
\]

while their combined resource requirement violates it:

\[
r(Compose(p_1,p_2))>b
\]

Therefore, individual parent admissibility does not imply synthesis admissibility.

Likewise, pairwise interface compatibility does not imply higher-order compatibility. A three-component composition can violate a global exclusivity, sequencing, authority or resource constraint even when every pair passes its local test.

Consequently, synthesis requires whole-candidate reassessment and, where material, independent higher-order interaction analysis.

### 6.5 No unique winner theorem

If two admissible candidates are incomparable on the complete declared objective basis and no authorized tie-break or preference rule resolves the trade-off, neither candidate dominates the other.

A unique winner cannot be derived from Pareto dominance alone.

Any selection between them requires:
- additional evidence that resolves a material comparison;
- an authorized preference or priority rule;
- a declared decision by the authorized actor; or
- a justified change in the decision frame.

The selected result must identify which of these licensed the choice.

### 6.6 Finite candidate count does not imply generation completeness

A population of 20 distinct strategies establishes only that 20 strategy classes were admitted on the declared distinctness basis. It does not establish that all admissible strategies were generated.

A generator-coverage claim requires a typed search domain, generator identity and version, coverage relation, exclusions, unsearched regions and independent coverage evidence.

### 6.7 Basis-relative re-entry

Let \(K_t\) be the current comparison basis and \(e\) a new admitted evidence item or material delta. If \(e\) changes a criterion, gate, candidate interpretation, resource limit, authority or dependency that supports an assessment, the affected assessment is stale relative to \(K_{t+1}\).

Only affected claims need reopening when an admitted dependency map identifies their support cone. A change in the governing goal or global comparison frame can reopen all dependent assessments.

### 6.8 Termination limits

A finite budget guarantees a bound on attempted work, not a proof of semantic convergence.

A stronger termination theorem requires:
- a well-founded measure over the relevant state;
- proof that every productive transition strictly decreases that measure;
- explicit treatment of nonproductive steps, callbacks, fairness, evidence-basis changes and re-entry.

The current ICC call bound is a resource safeguard. It is not such a convergence proof.

### 6.9 Distinctness consistency

A pairwise `SAME` relation can define equivalence classes only if it is reflexive, symmetric and transitive on the admitted candidate domain. Candidate IDs supply reflexivity. Pair records are stored as unordered pairs, supplying symmetry. Transitivity is challenged over every admitted triple or established by a stronger provider certificate.

A contradictory triple invalidates the affected equivalence partition. An incomplete pair relation leaves the exact distinct-class count OPEN unless a complete typed signature proof covers the missing comparisons.

### 6.10 Interval and ordinal comparison

For maximizing intervals \(x=[l_x,u_x]\), \(y=[l_y,u_y]\):
- \(l_x>u_y\) establishes robust strict preference;
- \(l_x=u_y\) establishes robust weak preference but not strict preference;
- \(u_x<l_y\) establishes robust strict inferiority;
- overlapping intervals do not establish a robust order.

For ordinal criteria, an admitted order relation determines comparison. A missing category or a category outside the declared order is OPEN. Qualitative comparison requires a domain-specific relation with evidence; no default total order is supplied.

### 6.11 Composition resource feasibility

If resource use is additive and capacity is declared per resource and time interval, the aggregate constraint in §5.8 is necessary and sufficient for that resource coordinate. This does not prove that the resource model captures every shared bottleneck, concurrency effect, dependency or actor limitation. Non-additive resources require a separate model.

## 7. Algorithms and complexity

### 7.1 Candidate admission

Validate typed IDs, frame identity, evidence records, hard-gate dispositions and candidate structure. Aggregate gate states without converting OPEN or CONFLICT into PASS.

For \(n\) candidates and \(h\) gates per candidate, the basic admission pass is \(O(nh)\), excluding provider and evidence-validation cost.

### 7.2 Distinctness review

A pairwise distinctness pass over \(n\) candidates requires up to:

\[
\frac{n(n-1)}{2}
\]

pair assessments. Each assessment may be semantic and provider-dependent. Exact signatures can cheaply detect obvious duplicates but cannot establish semantic equivalence by themselves.

For 20 candidates, there are 190 unordered pairs. The actual semantic workload depends on the distinctness provider and any safe signature-based pruning.

### 7.3 Frontier computation

For \(n\) admitted candidates and \(d\) criteria, a direct pairwise frontier algorithm takes \(O(n^2d)\) criterion comparisons and \(O(n^2)\) pair-state storage if all pair results are retained.

The first implementation can use this transparent finite algorithm. Optimization is deferred until profiling demonstrates a need and an independent oracle preserves the same relation semantics.

### 7.4 Synthesis search

If candidate \(p_i\) has \(c_i\) eligible components, unrestricted combination search can grow combinatorially. Plan therefore requires:
- explicit component-selection domains;
- compatibility checks before expensive composition;
- a declared synthesis budget;
- pruning only on evidenced incompatibility or licensed dominance;
- whole-candidate reassessment;
- retained rejected and unresolved synthesis records.

No polynomial bound is claimed for unrestricted semantic synthesis.

### 7.5 Work-package graph

For \(v\) work packages and \(e\) dependency edges, ordinary cycle detection and topological ordering can be performed in \(O(v+e)\) time and \(O(v+e)\) space. Semantic validity of the dependencies remains an evidence and authority responsibility.

### 7.6 Tool-call and human-attention budgets

Track separately:
- specialist invocations;
- ICC calls per controller invocation;
- candidate-generation attempts;
- pairwise distinctness reviews;
- synthesis attempts;
- evidence-acquisition operations;
- human decisions and approvals;
- elapsed time and resource consumption where available.

A budget cap does not convert unreviewed candidates into reviewed candidates.

### 7.7 ICC batching

The current ICC native default is 10 direct calls per invocation. A planning operation requiring more calls is divided into bounded sub-runs. Plan's host checkpoint retains the actual receipts and remaining obligation inventory across invocations.

For example, 20 independent candidate-review obligations can be discharged by a first 12-call invocation returning `BUDGET` with eight remaining, followed by a second invocation over those eight obligations. The aggregate host ledger can then verify all 20 actual receipts. The second ICC result alone does not certify the first batch; the host verifies the combined receipt inventory.

### 7.8 Complexity boundaries

The \(O(n^2d)\) frontier bound excludes semantic generation, evidence authentication, provider latency, higher-order interaction discovery and synthesis search. These may dominate the total cost. No total runtime bound is claimed without declared provider and generator cost bounds.

## 8. Execution architecture

### 8.1 Logical workflow

Before the numbered workflow, load the Capability Knowledge Base at an exact commit/version and run the Missing Information Audit against the admitted goal, current context and available sources. Record a current availability snapshot for every route that could materially affect the plan. Repeat the audit when a material discovery or basis change creates new information needs.

1. Admit and type the goal bundle.
2. Recover requirements, constraints, invariants, preferences and authority.
3. Freeze the comparison frame, capability-knowledge snapshot and evidence basis.
4. Establish that the declared candidate-generation and information-need inventories have evidence-backed coverage; unresolved inventory coverage remains OPEN.
5. Obtain current route availability and permission evidence for the candidate execution routes.
6. Generate the initial candidate population.
7. Establish candidate identities and distinctness classes.
8. Evaluate common hard gates and common criteria.
9. Select specialist examinations from material candidate questions.
10. Examine cross-candidate and higher-order interactions where needed.
11. Construct the confirmed and possible frontiers.
12. Synthesize compatible candidate components.
13. Reassess every synthesized candidate.
14. Apply progressive downselection checkpoints.
15. Expand the selected plan or surviving portfolio into work packages.
16. Independently verify the final claims and residual inventory.
17. Return the result, receipts and re-entry conditions.

This is a logical dependency model, not a requirement to execute every tool in a fixed order. A valid input can come directly from the user or another admissible provider. A necessary prerequisite is recorded with its reason and accepted evidence alternatives.

### 8.2 ICC coordination and bounded continuation

ICC owns execution state and actual receipts for the operations it coordinates. Plan owns the candidate archive, comparison state, synthesis lineage and planning semantics. The host owns durable persistence and external action authority.

The current ICC native default is 10 direct calls per invocation. A 20-candidate process can exceed that budget before specialist analysis and synthesis are complete.

Plan therefore uses bounded sub-runs:
- divide admitted operations into explicit batches;
- preserve a stable problem and evidence basis across each batch;
- record one actual receipt per discharged obligation;
- checkpoint the candidate and obligation inventory;
- resume only with the prior receipts and current basis;
- reopen affected obligations when the basis changes;
- report every unreviewed candidate and remaining obligation.

A batch boundary is not a completion boundary. A call budget does not establish that the remaining work is unnecessary.

Plan does not import ICC or bypass its admission and receipt model.

### 8.3 Failure and continuation

A missing tool, failed invocation, invalid receipt, stale basis or exhausted budget produces an explicit residual. The next operation is selected from the remaining live obligations. A failed operation is not recorded as a successful assessment.

### 8.4 Read-only planning boundary

The Plan workflow is read-only with respect to external systems unless a separate, explicit execution authority is supplied to a downstream executor. Plan itself does not perform the proposed work.

### 8.5 ICC batch continuation

An ICC batch is complete only relative to its own declared obligations and receipts. Plan maintains the larger planning obligation inventory across batches. A `BUDGET` result preserves completed receipts and leaves the remainder OPEN. A later batch receives only the remaining obligations, while the host retains the earlier receipts for aggregate verification.

Repeated identical operations on an unchanged basis are not new evidence. A material basis change can license re-entry, but the invalidated claims and reasons are recorded.

## 9. Composition, dependencies and responsibility boundaries

### 9.1 Optional collaborators

- Goal may supply one or more typed goal objects.
- Show Me The Math may formalize or challenge the goal, comparison relation, synthesis contract or termination claim.
- Requirements may supply attributed requirements and preferences.
- Architect may evaluate Plan's own architecture or a candidate's organization.
- Multi-Object may evaluate multi-actor, cross-component and higher-order interactions.
- Raise the Ceiling may evaluate finite numerical strict improvements where its comparison contract applies.
- Solve may evaluate candidates against verified effect receipts.
- Root Cause may examine an evidenced failure.
- Integrity may audit support coverage.
- Question may identify worthwhile unresolved discriminators.
- Verify may check final obligation and residual witnesses.
- Project Manager may identify the actionable work frontier.
- ICC may coordinate admitted operations and continuation.

No collaborator becomes mandatory merely because it is listed. The input contract determines whether its contribution is necessary.

### 9.2 Goal Assessment Bundle

A standard Goal Assessment Bundle is a composed handoff, not a new tool and not an internal import.

It contains:
- one independently admitted Goal result per goal object, retaining each actor and goal identity;
- the actual Show Me The Math assessment when that profile is invoked;
- typed requirements and preferences where available;
- goal identity, constraints, invariants, scope, authority and reopening information;
- evidence basis and unresolved obligations.

Goal remains independently callable. Show Me The Math remains independently callable. ICC or another host may coordinate their composition and preserve their actual outputs.

### 9.3 Multi-goal and multi-actor composition

Each goal retains its identity and actor. Multi-Object can examine relations among the goals, actors and strategy components. A joint objective or priority ordering requires explicit authority and a declared mathematical meaning.

Plan preserves conflicts and asymmetric relationships. It does not assume that one actor's preference is a constraint on another actor unless the authority and scope establish that status.

### 9.4 Tool boundary

Plan is not a controller, general-purpose evaluator, project scheduler or executor. It owns the strategy and plan domain. ICC owns coordination; Project Manager owns the observer-only work frontier; Verify owns the bounded witness conjunction. Their outputs are inputs to Plan's final handoff, not replacements for Plan's semantic judgment.

### 9.5 Capability Knowledge Base boundary

The [Capability Knowledge Base](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Documentation/Capability%20Knowledge%20Base.md) is the authoritative maintained source for cross-system strengths, weaknesses, execution-route conditions and capability evidence. Plan consults it as an admitted information source and records its exact version/commit. It does not copy the full system profiles into Plan or redefine tool-specific contracts. Current availability is probed separately. The Knowledge Web remains a repository navigation and relationship map.

The Capability Knowledge Base is not an executable registry and does not grant authority. The host supplies the current callable capability inventory and actual provider bindings to ICC. ICC remains repertoire-independent and does not acquire a hard-coded dependency on this document.

### 9.6 Missing-information responsibility

Plan owns identifying the material facts and evidence needed for a sound strategy, checking available sources and safe tests before asking the user, and preserving unresolved items with their next action. The host supplies access to current conversation context, Library/files, repository connectors, public search, live probes and any authorized tests. A missing host route is recorded as INACCESSIBLE or OPEN; Plan does not pretend to have queried a source it cannot access.

Question may evaluate the value of a supplied unresolved question; Search may retrieve from a declared corpus; other providers may supply their own evidence. None is a mandatory named sequence. Plan retains responsibility for the completeness of its own missing-information audit.

### 9.7 Runtime dependencies

The proposed module has no mandatory imports from Goal, Show Me The Math, Architect, Multi-Object, Raise the Ceiling, Solve, Project Manager, Verify or ICC.

Provider adapters are host-supplied. Any later shared Core primitive requires a separate admission decision and demonstrated common semantic ownership.

## 10. Implementation correspondence

The bounded standard-library implementation candidate and its focused test suite were created and executed in the working artifact workspace. The original files are integrated at [Tools/plan.py](../../Tools/plan.py) and [Tests/test_plan.py](../../Tests/test_plan.py). The candidate imports no other Personal-Tools module, controller, connector or runtime. The host supplies all semantic and external-system operations.

### 10.1 Implemented native contracts

| Specification responsibility | Native realization | Boundary |
|---|---|---|
| Capability snapshot validation | `validate_capability_snapshot` | Validates identity, references and persistence status; does not authenticate the source commit. |
| Current availability validation | `validate_availability_snapshot` | Validates host-supplied route states and evidence references; does not probe a live system. |
| Route fit | `assess_route_fit` | Requires a VERIFIED_RELATIVE claim, matching positive evidence, current availability, permission and witnessed preconditions. |
| Missing-information audit | `audit_missing_information` | Invokes only host-supplied retrieval/test callbacks; records pending routes and escalates only after available routes are exhausted. |
| Capability update proposal | `apply_capability_update` | Preserves prior evidence, detects contradictory evidence and marks declared dependents stale; returns PENDING_HOST_PERSISTENCE. |
| Persistence confirmation | `confirm_capability_persistence` | Binds a host-confirmed commit to a pending snapshot; does not perform the commit. |
| Candidate admission | `assess_candidate` | Aggregates supplied hard-gate evidence; does not recover goals or authenticate gate evidence. |
| Candidate comparison | `compare_candidates` | Exact rational MAX/MIN coordinates; preserves OPEN, CONFLICT, STALE, equality and incomparability. |
| Frontier | `evaluate_frontier` | Computes possible and certified relative frontiers over the supplied candidate population. |
| Strategy distinctness | `audit_distinctness` | Checks supplied pairwise SAME/DISTINCT judgments for completeness and transitivity; does not generate semantic judgments. |
| Synthesis certificate | `validate_synthesis_certificate` | Requires complete pairwise, joint, resource and hard-gate status/evidence; does not generate or execute synthesis. |
| Work-package graph | `validate_work_graph` | Topological order, missing dependencies and strongly connected cycle components. |
| Final plan completeness | `validate_final_plan` | Checks required fields, unresolved obligations and work-package graph; does not verify real-world outcomes. |
| Combined planning assessment | `run_plan` | Combines host-admitted candidates, route assignments, availability, information audit and final-plan checks; performs no external mutation. |

### 10.2 Host-owned responsibilities

The host must supply and preserve:
- the admitted goal bundle, requirements, constraints, invariants and authority basis;
- semantic candidate generation and evidence for the declared candidate-generation coverage;
- the complete material information-need inventory and its coverage evidence;
- current route inventory, availability, permissions, resource and security evidence;
- retrieval and safe-test callbacks, with actual receipts;
- goal-fit, actor authority, strategy-signature and semantic distinctness judgments;
- interval, ordinal, qualitative and set-valued comparison providers;
- higher-order synthesis and whole-composition feasibility evidence;
- durable candidate archive, checkpoint/re-entry state and Capability Knowledge Base persistence;
- independent outcome verification and actual completion evidence.

A callback result is a returned receipt, not automatic proof that its semantic content is true. The host retains responsibility for source authentication and authorization.

### 10.3 Deliberately unimplemented or OPEN

The first implementation does not yet provide:
- autonomous natural-language goal recovery or candidate generation;
- a universal semantic strategy-signature or equivalence oracle;
- interval, ordinal, qualitative, probabilistic or set-valued objective comparison;
- full synthesis generation or resource-capacity optimization;
- persistent archive/checkpoint serialization or cross-invocation ICC continuation;
- live repository, Library, web, desktop or runner retrieval;
- automatic Capability Knowledge Base commits;
- a portable release or fresh-conversation discovery guarantee.

These are explicit OPEN obligations, not implied capabilities. The native module does not require GitHub Actions, a particular desktop runner, Work Mode, Codex or external network access.

## 11. Verification and evidence

### 11.1 Baseline

The Personal-Tools v1.20 portable runtime was retrieved from the user's Library. Its 53 Python files matched the embedded Git blob manifest exactly. The complete native test suite passed 274 tests on CPython 3.13.5. This establishes the examined baseline, not Plan qualification.

### 11.2 Finite mathematical checks

A separate reference-oracle exercise executed 50 bounded checks: 34 finite model-property/counterexample checks and 16 provider-contract checks:

- strict dominance is irreflexive;
- strict dominance is transitive on the tested finite grid;
- opposite strict dominance is impossible;
- unknown coordinates do not certify dominance;
- known trade-offs do not establish dominance in either direction;
- hard-constraint failure is not compensated by objective gain;
- unknown hard gates remain OPEN;
- conflicting gate evidence remains CONFLICT;
- a three-way trade-off preserves all candidates;
- a confirmed dominated candidate leaves the active frontier;
- unresolved comparisons remain visible;
- native Raise the Ceiling agrees with the finite Pareto oracle;
- pairwise compatibility does not establish higher-order compatibility;
- combined resource use can invalidate individually feasible components;
- candidate counts use established equivalence classes, not labels;
- an over-quota incomparable population is preserved;
- an unresolved comparison blocks a unique-winner claim;
- a basis change invalidates prior-basis evaluation;
- actor-goal identities remain separate;
- unguarded work-dependency cycles are rejected;
- an acyclic work graph is accepted;
- the proposed round targets are strictly descending.

All 50 checks passed. A further four native Goal checks confirmed that one invocation with two distinct admitted GoalObjects returns `OPEN / PLURAL_GOVERNING_GOALS`, while independent single-goal invocations each return `CLOSED_RELATIVE` and preserve their separate identities. These are finite reference tests and bounded native observations, not a proof of semantic provider correctness, complete generator coverage or unrestricted mathematical validity.

### 11.3 Native tool examinations

The preceding design investigation executed Goal, Requirements, Show Me The Math, Architect, Multi-Object, Raise the Ceiling, Project Manager, Verify and ICC against declared design inputs.

The results were deliberately qualified:
- Goal recovery was closed relative to its one supplied candidate, not exhaustive discovery.
- Requirements were recovered relative to the ten declared coordinates.
- Architect's declared ownership and dependency checks passed on their supplied inventory; authority and inventory completeness remained OPEN.
- Show Me The Math found no unresolved load-bearing symbols or definition-graph errors in the declared mathematical package. It left initialization, execution, persistence, an embedded realizer and implementation-equivalence evidence OPEN.
- Architect's second challenge pass examined 21 declared model responsibilities. The declared dependency graph had no cycles. The 14-unit specification hierarchy was reviewed in full on its declared basis, while total inventory completeness remained OPEN. The semantic architecture assessment remained OPEN.
- A third Show Me The Math pass found no unresolved symbols or definition-graph errors across 25 declared mathematical objects. Initialization, execution, persistence, the embedded realizer and implementation-equivalence evidence remained OPEN, as expected before implementation.
- A third Architect pass assigned one declared owner to each of 18 semantic responsibility units and found no cycles in the final declared dependency graph. Semantic provider adequacy, external authority and host persistence remained OPEN.
- The Architect route-cost comparison kept both the fixed tournament and adaptive Pareto routes OPEN because no comparable empirical costs were supplied.
- Multi-Object examined six objects through 15 pairwise routes and one independent full-joint route. The actor-goal and planner interaction retained one `OPEN_REDUCIBILITY` residual.
- Raise the Ceiling returned the expected finite numerical frontier `B`, `C`, `D` for the reference example and kept global maximality OPEN.
- Project Manager initially identified four independent mathematical tasks. After their completion and the adversarial checks, its updated frontier identified canonical Plan specification development and provider semantic qualification as ready. Native implementation remains dependent on the canonical specification.
- ICC completed seven initial model-examination operations and a later six-operation final review. Verify returned `PASS_RELATIVE` for the declared execution obligations, while a separate model-qualification check correctly remained OPEN.
- A direct ICC continuation test processed 20 candidate-review obligations in two invocations: 12 calls followed by eight calls. The first returned `BUDGET`, the second `COMPLETE_RELATIVE`, and the host aggregate contained 20/20 actual receipts. No GitHub Actions were used.

### 11.4 Completed bounded verification

The initial native Plan implementation has 47 focused tests. On CPython 3.13.5, the working-copy full Personal-Tools v1.20 suite plus the new Plan tests passed 321 tests with zero failures or errors (274 baseline tests plus 47 Plan tests).

The Plan tests cover:
- capability snapshot identity, evidence references and persisted/unpersisted state;
- exact workload, environment and evidence-basis route matching;
- distinction between synthetic and representative workload evidence;
- documentation-only, inferred, stale, negative and contradictory capability evidence;
- current availability, permission and precondition gates;
- retrieval-before-test ordering and test-before-user escalation;
- historical, unknown-freshness, conflicting, inaccessible and non-blocking information needs;
- evidence-preserving capability updates, dependent staleness and host commit confirmation;
- hard-gate aggregation and exact-rational MAX/MIN comparisons;
- equality, dominance, incomparability, OPEN, CONFLICT and stale-frame handling;
- all 512 subsets of a two-dimensional 3×3 candidate grid against an independent frontier oracle;
- pairwise strategy-distinctness completeness and transitivity;
- pairwise, joint, resource and hard-gate synthesis-certificate requirements;
- work-package topological order, missing dependencies and actual strongly connected cycle components;
- final-plan completeness and integrated single-plan/portfolio outcomes.

These are controlled, bounded tests on declared inputs. They do not establish semantic candidate generation, source authenticity, real desktop/runner availability, end-to-end retrieval, persistent updates, unrestricted optimization or successful execution of a real-world plan.

### 11.5 Claim boundary

Plan now has a canonical specification and a bounded standard-library native implementation. The 47 focused tests and 321-test combined suite establish the tested deterministic contracts on CPython 3.13.5. The exact-rational frontier agrees with its independent finite oracle on the tested grid.

Full semantic qualification remains OPEN. In particular, the host must still provide and qualify semantic candidate generation, goal-fit judgments, live route availability, retrieval/test adapters, durable checkpoints, Capability Knowledge Base persistence and independent outcome verification. The recovered source is integrated and v1.22 independently verified through Library retrieval. Fresh-conversation discovery remains a separate obligation.


The current result is a first integrated mathematical model candidate. It is not a completed Plan specification, a native implementation, a proof of unrestricted optimality, a complete search algorithm or a certified execution system.

## 12. Limitations, alternatives and open questions

### 12.1 Current limitations

- The native comparison implementation supports exact rational MAX/MIN criteria only; other domains remain host/provider responsibilities and OPEN.
- Strategy signatures require semantic providers; exact text or structural similarity is insufficient.
- Goal relationships and actor authority require admitted evidence.
- Some objectives have no defensible common ordering.
- Candidate generation may be incomplete even when 20 distinct strategies are found.
- Synthesis can create interactions that are not visible in parent candidates.
- The optimal search policy depends on evidence, costs and the declared decision context.
- The current ICC call limit requires explicit batching and host checkpointing.
- External resource, schedule and outcome evidence may be unavailable at planning time.

### 12.2 Competing architectures

The initial architecture comparison considered:
- fixed tournament funnel;
- Pareto portfolio;
- adaptive evidence-driven search tree;
- decompose-and-compose strategy generation;
- evolutionary population;
- hierarchical strategic-to-operational planning;
- fixed universal tool chain.

The preferred candidate is an **adaptive Pareto portfolio with lineage-preserving synthesis and hierarchical actionable-plan construction**.

The fixed tournament is retained only as a reporting and checkpoint convention. Decomposition and evolutionary recombination are optional generation or synthesis methods. A fixed universal tool chain is rejected because it duplicates controller responsibility and forces irrelevant operations.

### 12.3 Open mathematical questions

1. What minimum semantic signature is sufficient to establish strategy distinctness without overclaiming equivalence?
2. How are ordinal, interval, qualitative and set-valued criteria compared in one common contract?
3. When does a synthesis compatibility certificate adequately cover higher-order interactions?
4. What evidence is sufficient to establish whole-plan feasibility under uncertain resources?
5. Which candidate components remain valuable after their parent plan is dominated?
6. What rule preserves strategic diversity without allowing diversity to override admissibility?
7. What stopping condition is adequate for adaptive search when generator coverage is partial?
8. What ranking rule can a host use when tool cost and expected decision impact are only partially known?
9. What checkpoint schema is sufficient for exact ICC re-entry across multiple bounded runs?
10. What is the smallest final-plan schema that remains actionable across different goal types?
11. What evidence and persistence contract keeps the Capability Knowledge Base current without turning it into an append-only report archive?
12. How can the host expose current availability and safe probes without making Plan dependent on one specific connector or desktop interface?
13. What minimum source-retrieval coverage is enough before Plan escalates a missing detail to the user?

### 12.4 Next qualification and development work

The next development cycle must:
- qualify semantic candidate generation, goal-fit and candidate-coverage evidence;
- formalize the strategy-signature and equivalence-provider contract;
- extend comparison to intervals, ordinal and qualitative domains without inventing common scales;
- integrate full synthesis generation, higher-order interaction and resource-capacity assessment;
- define the complete state-transition, archive serialization and exact re-entry model;
- implement host adapters for current availability, retrieval, safe tests and authenticated evidence;
- implement authorized Capability Knowledge Base persistence and commit confirmation;
- integrate ICC batching/checkpoints through host callbacks without creating a mandatory ICC dependency;
- test representative real workloads and current desktop/runner routes;
- obtain independent Architect, Show Me The Math and adversarial semantic qualification;
- qualify the portable distribution and fresh-conversation discovery only after the source contracts pass.

## 13. Sources and provenance

The following Personal-Tools specifications were examined as the current responsibility and mathematical basis. The source basis for this model is Personal-Tools main at commit `e7d60f43dcb43d69bfdaf25b36a4887a1791d747`, with the portable v1.20 runtime used for native invocation and baseline tests.

- [Goal Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Goal%20Specification.md)
- [Show Me The Math Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md)
- [Architect Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Architect%20Specification.md)
- [Multi-Object Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Multi-Object%20Specification.md)
- [Raise the Ceiling Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md)
- [Requirements Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Requirements%20Specification.md)
- [Solve Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Solve%20Specification.md)
- [Project Manager Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Project%20Manager%20Specification.md)
- [Verify Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Specifications/Verify%20Specification.md)
- [ICC Specification](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/ICC/ICC%20Specification.md)
- [Tool Documentation Standard](https://github.com/thytabakman-jpg/Personal-Tools/blob/e7d60f43dcb43d69bfdaf25b36a4887a1791d747/Documentation/Tool%20Documentation%20Standard.md)
- [Capability Knowledge Base](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Documentation/Capability%20Knowledge%20Base.md)

This document is a newly developed mathematical model. Its equations and synthesis are not presented as quotations or previously adopted contracts from those sources.

## Bounded continuity refinement — Pinned route-assignment audit

`audit_route_assignments(work, routes, knowledge, availability, *, expected_commit, expected_availability_basis=None)` evaluates each unique declared route using validated persisted knowledge and availability. A mismatched expected commit or supplied availability basis yields STALE, with every route unresolved and none eligible. Otherwise only PASS fits are eligible; unresolved alternatives are retained and selection_status distinguishes ELIGIBLE_ROUTES, OPEN and NO_ELIGIBLE_ROUTE. Snapshot validation rejects evidence IDs assigned to a different claim owner. These are admitted assessments, not authorization, actual dispatch or automatic retrieval.

Native regression evidence: [continuity resource tests](../../Tests/test_continuity_resource.py) and [individual ICC refinement tests](../../Tests/test_continuity_icc.py). The combined scoped suite returned 437/437 in ordinary Python. This extension preserves the existing standalone interfaces. Full semantic, host integration and fresh-conversation qualification remain OPEN; source integration does not imply runtime refresh.


## Indexed comparisons and optional collaboration

`audit_distinctness` indexes candidate positions; `evaluate_frontier` indexes candidate identity and comparison incidence without changing its output contract. Validated dependency cycles use Core's iterative SCC operation. Full Plan analysis can use the optional Core 4/4 collaboration profile; ordinary Plan functions remain independent. See [shared refinement](../Tool%20Collaboration%20and%20Optimization%20v1.md).

## Pedagogy whole-tool refinement (v1.5)

The optional `review_work_readiness` projection makes the difference between graph validity, evidence-relative prerequisite readiness and actual operational actionability explicit. It accepts a current reported completion only after all declared predecessors are accepted in topological order. Stale evidence, unresolved external dependencies, cycles and inconsistent reported completion remain separately visible. The opening adds a practical task-oriented route map and a transfer exercise. See [native focused tests](../../Tests/test_plan_pedagogy.py). Existing strategy assessment and adaptive phase semantics remain unchanged. No new execution gate is introduced. Native Pedagogy review of the source anchors establishes selected orientation coverage, not actual learner transfer or semantic completeness.


## Source-grounded continuity and resource reuse

`run_plan_grounded` evaluates each candidate against the recovered outcomes, constraints and material state/resource/preference claims. Use `Gate("outcome:" + claim_id, ...)` for intended outcome coverage (not achievement), `Gate("constraint:" + claim_id, ...)` for constraint compliance and `Gate("context:" + claim_id, ...)` for the reasoned disposition of context. A PASS or FAIL requires the admitted source basis among evidence IDs and a nonempty rationale. A contextual PASS also requires a typed `Gate.disposition`: STATE (`PRESERVE`, `REUSE_COMPLETED`, `REVALIDATE`, `SUPERSEDE`, `IRRELEVANT`), RESOURCE (`REUSE`, `ALTERNATIVE`, `REPLACE`, `IRRELEVANT`), PREFERENCE (`HONOUR`, `TRADE_OFF`, `IRRELEVANT`). Missing or unsupported dispositions are OPEN. A REPLACE decision needs evidence of why the known resource cannot meet the job; the host is responsible for validating that rationale. For state, explain preservation, completion reuse or necessary rework; for resources, explain reuse, verified incompatibility, alternatives or justified replacement; for preferences, explain their treatment and trade-offs including user burden. Context is not automatically a hard preference or an outcome obligation. A host may use ordinary candidate comparison to distinguish materially different routes.

The grounded entry point also evaluates unassigned existing capability routes for each declared operation and returns `existing_route_options`. Where a blocked work unit has a current eligible existing alternative, the result is OPEN with `next_action=REPLAN`, rather than an instruction to create a replacement resource or ask the user to execute the blocked step. A suggested route is not dispatched or silently inserted into a selected final plan. The route must still be reviewed against scope, authorization, privacy, current state and the whole plan. Existing standalone Plan operations and the adaptive phase loop remain independently callable. The host owns semantic completeness, actual outcome evidence and dispatch; this is a bounded structural repair, not proof that every host recovers context.

## Strategic competence: state-relative route selection

`Tools.plan.select_strategy(candidates, criteria, basis=..., slate_evidence=...)` extends the existing Plan frontier rather than adding a tool family. Represent direct reasoning, a single procedure, a composition and alternative methods as current-basis PlanCandidates when materially plausible. Each needs coverage, authority, protection, inputs and not_exhausted gates. Compare evidenced effects, effort and other relevant criteria without universal weights. A StrategySlate binds the host's review to the current basis, exact reviewed PlanCandidate records, evidence IDs and unresolved candidate IDs. Compare the reviewed and evaluated candidate maps for equality (independent of order), require the unresolved set to be empty and require a singleton certified frontier equal to the possible frontier. A bare string, even a nonblank one, remains OPEN; unresolved gates, incomparable or tied routes or a changed review basis prevent unique selection. The typed receipt verifies structural correspondence, not the truth of the host's evidence or the completeness of discovery. The host supplies the candidate slate and evidence, including omitted material alternatives; the helper does not discover semantic fitness or verify task completion. Re-evaluate after an actual result changes the evidence basis. Existing owner outcome checks govern stopping, and requested full ICC retains its existing collaboration profile.

Recovered design lineage: [Take-5 math-first selection](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/ARCHITECTURE_DECISION_036_MATH_FIRST_TOOL_SELECTION.md). Tests: `Tests/test_plan.py::StrategicSelectionTests`.
