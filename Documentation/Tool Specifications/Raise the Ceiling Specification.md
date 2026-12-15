# Raise the Ceiling Specification

## Practical orientation

**Question:** Is there a strictly better successor without sacrificing protected properties?

**Example:** One candidate improves clarity while preserving accuracy; another improves clarity but loses accuracy. The second cannot compensate for an explicitly protected failure.

**Native starting points:** `Tools.raise_the_ceiling.run_raise_the_ceiling`, `Tools.raise_the_ceiling.strict_dominates`.

**Inputs:** Comparison basis, baseline vector, candidates, protections and continuation admission where applicable.

**Interpretation boundary:** GAIN is relative to admitted candidates. NO_GAIN_IN_SUPPLIED_SET is not global maximality.

**Transfer exercise:** If two successors each improve a different objective, can either dominate the other?

**Related tools:** Pedagogy supplies educational objectives; Repair evaluates actual candidate changes. These are optional routes, not required invocations.


Version: 1.12 | Status: initial greenfield specification and bounded native candidate; full qualification OPEN.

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

Raise the Ceiling (RTC; legacy Strengthen), same-job strict improvement.

### 1.2 Purpose and problem

Find genuine improvements without replacing the governing job or sacrificing protected behaviour.

### 1.3 Governing goal and goal type

A frozen baseline and successor candidates; identify admissible strict improvements and nondominated candidates on declared gain dimensions and protection basis; success is a justified relative frontier, including unresolved candidates. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

The user's improvement request determines the frame; preserve the object's job unless an authorized goal change is separately identified.

### 1.5 Roles and responsibilities

Own strict-improvement and frontier evaluation; host supplies candidate generation, evidence and objective semantics (§9).

### 1.6 Scope and applicability

Initial independent operation is finite and exact-rational with declared maximized coordinates; other orderings remain research candidates.

### 1.7 Non-goals and ownership boundaries

Not arbitrary expansion, a global maximizer, goal redefinition or an outer controller.

### Contract detail and recovered foundations

Raise the Ceiling (RTC; legacy nucleus Strengthen) seeks strict improvements for the same job while preserving protected behaviour. It is not an arbitrary expansion of content or an outer controller. The initial independent operation evaluates supplied finite successor candidates.

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — Purpose

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “Purpose”. Historical candidate; not adopted or reconciled.*

License a stronger result-maximality claim only when search coverage is independently
connected to the admissible successor space.

### Recovered candidate: RTC_FAILURE_RESELECTION_CONTRACT — Purpose

*Source: [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md), section “Purpose”. Historical candidate; not adopted or reconciled.*

Convert a failed or OPEN ceiling candidate into typed information capable of changing the next search operation.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Goal

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Goal”. Historical candidate; not adopted or reconciled.*

Search upward over a branch-aware frontier of admissible results while using both
successful and failed challenges to update the search policy.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

Strict gain and evidenced protection for every admitted successor; preserve incomparable and unresolved alternatives.

### 2.2 Completion and reopening criteria

Reopen when candidate domain, frame, protections or evidence change; empty finite frontier does not prove global maximality.

### 2.3 Constraints

Same-job frame, declared objective semantics and all protected obligations.

### 2.4 Invariants

Preserve protected behaviour, incomparable outcomes and unknown protection verdicts.

### 2.5 Optimization objectives

Strict improvement and nondominance on the declared dimensions; no unlicensed aggregation.

### 2.6 Authority and gates

Admission requires evidence of protection; evaluation does not authorize transformation.

### Contract detail and recovered requirements

Freeze the job/frame, gain dimensions and protections. Admit a successor only with a strict improvement and evidence for every protected obligation. Preserve incomparable improvements and unresolved candidates. Absence of a demonstrated improvement is not global maximality. Both success and failure can change the future search frontier.

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — Failure rules

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “Failure rules”. Historical candidate; not adopted or reconciled.*

A certificate fails or remains OPEN when:
- the successor space is not adequately typed;
- generator completeness is asserted rather than grounded;
- unexplored material regions remain;
- the coverage relation depends on an unresolved selector;
- independent challenge exposes an omitted generator family or representation;
- evidence or frame changes invalidate completeness.

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — Interaction with RTC

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “Interaction with RTC”. Historical candidate; not adopted or reconciled.*

CoverageCertificate is optional. Ordinary RTC does not need one.
Without one, terminal no-raise language remains basis-relative.
A valid certificate can strengthen closure language only over its exact declared space.

### Recovered candidate: RTC_FAILURE_RESELECTION_CONTRACT — Rules

*Source: [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md), section “Rules”. Historical candidate; not adopted or reconciled.*

1. Candidate rejection is not ceiling exhaustion.
2. Generator failure is not search-space exhaustion.
3. A generator/package rejected on basis b is not retried until b materially changes.
4. A material FailureSignature forces frontier/job recomputation before another ceiling candidate is generated.
5. Reselection asks which demonstrated capability can change the blocking coordinate.
6. External blockers produce an exact dependency and reopen condition.
7. Terminal closure is always relative to declared frame, evidence, detector, generator/capability basis, and search bounds.
8. Global ceiling language is prohibited unless the admissible successor space and coverage grounds independently license it.
9. Challenge-only use remains valid; it need not activate the full adaptive RTC loop.
10. Tool credit remains role-sensitive: generator, challenger, router, acquirer, orchestrator.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Material continuation predicate

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Material continuation predicate”. Historical candidate; not adopted or reconciled.*

A new cycle is licensed only when the verified delta can change at least one of:
- admissible result frontier;
- reachable successor family;
- capability/generator eligibility;
- evidence basis;
- dependency/spine;
- protection state;
- authority route;
- OPEN classification;
- closure status.

Cycle budget is only a resource cap.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — ClosureBasis

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “ClosureBasis”. Historical candidate; not adopted or reconciled.*

A relative-closure report must name:
- frozen frame
- evidence snapshot
- capability registry/version
- project-local capability discovery status
- transfer/external discovery status
- attempted packages
- invalidated packages and bases
- live unexplored packages
- detector/search bounds
- OPEN coordinates
- branch/frontier state

Allowed closure:
NO_ADMISSIBLE_RAISE_FOUND_RELATIVE_TO_BASIS.

Global ceiling language requires independent grounds over the admissible successor space
and is not inferred from finite search.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Test mode

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Test mode”. Historical candidate; not adopted or reconciled.*

Read-only unless separate authority explicitly permits target mutation.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 2A. Candidate-spine validation gate

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “2A. Candidate-spine validation gate”. Predecessor model or evidence; not synthesized or adopted.*

A spine is not validated merely because it is useful, familiar, or already supports
strong results. Before a spine is treated as the preservation constraint for a
ceiling pass, identify it as a candidate load-bearing dependency structure and test it.

The candidate-spine gate is:

1. identify the project goal and the exact result or research job the spine is meant
   to preserve;
2. extract the smallest currently supported load-bearing dependency structure;
3. run destructive tests by removing, replacing, or weakening candidate nodes and
   links;
4. compare materially plausible alternative spines when the evidence permits more
   than one;
5. distinguish invariant research jobs from current notation, implementation,
   historical path dependence, and convenient presentation order;
6. mark the surviving spine PROVISIONAL unless the evidence supports a stronger
   status;
7. allow later ceiling work to reopen and revise the spine when a stronger result,
   counterexample, hidden selector, or dependency discovery changes what is
   load-bearing.

A spine need not be a linear chain. The 2026-09-21 G0 spine-growth run showed that a
candidate linear picture can resolve into a branching dependency graph with upstream
architecture, semantic, and provenance controls plus distinct downstream
characterization and construction side architectures.

Operationally:

\[
\text{goal}
\rightarrow
\text{candidate spine}
\rightarrow
\text{challenge}
\rightarrow
\text{provisional validation}
\rightarrow
\text{ceiling raise}
\rightarrow
\text{retest spine}
\]

This gate remains subordinate to the canonical priority control. A spine discovery
does not create a priority tier, and a ceiling opportunity does not outrank a
higher-leverage admissible move selected by the controlling priority relation.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 3. Non-counting rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “3. Non-counting rule”. Predecessor model or evidence; not synthesized or adopted.*

A move does not count as ceiling raising merely because it adds:

- another named audit;
- another application;
- another domain example;
- another source;
- another distinction;
- another notation system;
- another formalism with no stronger consequence;
- another validation case that does not change the supported claim class.

Such additions can still be useful evidence or protocol inputs. They do not by
themselves raise the theoretical ceiling.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 11. Stop and reopen rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “11. Stop and reopen rule”. Predecessor model or evidence; not synthesized or adopted.*

Stop a local ceiling-raising branch when:

- no admissible stronger successor survives hostile testing;
- the next stronger claim requires unresolved evidence or a blocked dependency;
- candidate successors become incomparable and current controls cannot discriminate;
- the next move leaves the stable spine and becomes a new-program candidate.

Reopen when new evidence, a new representation, a stronger proof method, a resolved
continuation basis, or a validation result makes a stronger spine-preserving successor
admissible.

### Definition closure versus search maximality

*Recovery provenance: [transfer-004](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-004). Source qualifications retained; no implementation certification follows.*

The existing basis-relative closure and independent CoverageCertificate requirements in §2 and §6 subsume the recovered ordinary search-closure and maximality distinction. Lack of a proof of global result maximality does not by itself establish missing mathematics in the RTC definition. The historical source records DefinitionClosed(RTC)=PASS on its own basis; this is a historical disposition, not certification of the greenfield specification, implementation, global maximality or open generator-adequacy questions.

## 3. Inputs, outputs and state

Inputs: non-empty frame identifier, baseline objective vector, explicit protection identifiers, and finite named candidates with frame, objective vector and protection verdicts (True/False/None). Coordinates are maximized; exact rational values are admitted. Output: accepted nondominated candidate IDs, all admissible strict gains, rejected candidates with reasons, unresolved candidates, and a basis-relative status. Evidence generation and semantic interpretation are host responsibilities.

### Recovered source passage: State

*Source: [RTC_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/RTC_FULL_MATH_001_2026-09-26.md), original section “State”. Historical model; not reconciled or adopted by this recovery pass.*

RTCState
=
<ResultFrontier,SearchCoverage,ProtectionState,EvidenceBasis,OPEN,Frame>.

### Recovered source passage: Transition records

*Source: [RTC_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/RTC_FULL_MATH_001_2026-09-26.md), original section “Transition records”. Historical model; not reconciled or adopted by this recovery pass.*

SuccessSignature records accepted successor, gain coordinate, protection status, frontier/search deltas,
capability consequences and continuation basis.

FailureSignature records failed candidate/generator, failure type, evidence basis, search-state delta and reselection consequences.

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — Required fields

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “Required fields”. Historical candidate; not adopted or reconciled.*

- certificate_id
- target_result_ref
- frozen_frame_ref
- claimed_successor_space
- generator_completeness_relation
- generator_or_capability_basis
- exploration_coverage
- evidence_basis
- excluded_regions
- OPEN_regions
- challenger
- verification_result
- assumptions
- invalidation_conditions
- reopen_conditions

### Recovered candidate: RTC_FAILURE_RESELECTION_CONTRACT — FailureSignature

*Source: [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md), section “FailureSignature”. Historical candidate; not adopted or reconciled.*

Required fields:
- failed_candidate_ref
- challenged_coordinate
- failure_type
- blocking_basis
- generator_or_package_ref
- generator_invalidation_condition
- newly_required_job
- affected_successor_space
- next_route
- reopen_condition
- evidence_basis

failure_type:
- STRICT_GAIN_FAIL
- PRESERVATION_FAIL
- ADMISSIBILITY_FAIL
- EVIDENCE_BLOCK
- EXTERNAL_DEPENDENCY
- REPRESENTATION_OR_TYPING_FAILURE
- DUPLICATE_OR_REFORMULATION
- GENERATOR_EXHAUSTED_RELATIVE_TO_BASIS
- OPEN

next_route:
- RESELECT_INTERNAL_CAPABILITY
- ACQUIRE_EXTERNAL_EVIDENCE
- REENTER_SEMANTIC_PREFLIGHT
- ESCALATE_HF001
- PRESERVE_OPEN
- RELATIVE_CLOSURE

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — State

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “State”. Historical candidate; not adopted or reconciled.*

RTCState =
<ResultFrontier, SearchCoverage, ProtectionState, EvidenceBasis, OPEN, Frame>

ResultFrontier:
set of current non-dominated accepted local successor states. A singular result is the
one-member special case.

SearchCoverage:
- capability_registry_version
- project_local_search_status
- transfer_external_search_status
- eligible_non_dominated_generator_packages
- attempted_generator_packages
- invalidated_generator_packages
- invalidation_conditions
- changed_basis_reactivations
- live_unexplored_packages
- search_bounds

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — SuccessSignature

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “SuccessSignature”. Historical candidate; not adopted or reconciled.*

Required:
- accepted_candidate_ref
- parent_branch_ref
- generator_or_package_ref
- challenger_ref
- gain_coordinate
- strict_gain_grounds
- preservation_result
- evidence_basis
- new_or_changed_OPEN
- candidate_protection_effects
- frontier_delta
- search_state_delta
- continuation_effect
- attribution_roles

Rule:
Success does not automatically protect every new property and does not privilege reuse
of the successful generator.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — FailureSignature

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “FailureSignature”. Historical candidate; not adopted or reconciled.*

Use RTC_FAILURE_RESELECTION_CONTRACT.md.
Changed-basis retry is permitted only when the recorded invalidation basis materially
changes.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 12. Required output for a ceiling pass

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “12. Required output for a ceiling pass”. Predecessor model or evidence; not synthesized or adopted.*

A ceiling pass reports:

1. current strongest result;
2. current limiting assumptions or blockers;
3. strongest admissible successor candidate;
4. why it is strictly stronger on the same spine;
5. test performed;
6. result;
7. surviving next ceiling frontier.

The pass does not count as successful merely because new material was produced.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 19. RTC v2 current adaptive state model

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “19. RTC v2 current adaptive state model”. Predecessor model or evidence; not synthesized or adopted.*

The current RTC state is:

RTCState = <ResultFrontier, SearchCoverage, ProtectionState, EvidenceBasis, OPEN, Frame>.

Two typed transition records control iteration.

SuccessSignature records:
- accepted successor;
- gain coordinate;
- protected-result status;
- frontier delta;
- search-state delta;
- capability/generator consequences;
- newly opened jobs;
- continuation or stop basis.

FailureSignature is defined by [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md).

The core adaptive loop is:

FREEZE
-> TYPE
-> LOCALIZE
-> DISCOVER/SELECT
-> GENERATE
-> CHALLENGE
-> survivor: SuccessSignature -> FREEZE SUCCESSOR -> UPDATE RESULT/SEARCH STATE
   -> RECOMPUTE -> RESELECT
-> reject/open: FailureSignature -> UPDATE SEARCH STATE -> RECOMPUTE -> RESELECT
-> external: HANDOFF + REOPEN CONDITION
-> no live route: BASIS-RELATIVE CLOSURE.

A successful generator is not automatically reused. A failed generator is not
automatically abandoned globally. In both cases the changed state controls reselection.

## 4. Mathematical foundations

Let K be a frozen frame, x the baseline, q: X -> Q^d a vector of comparable gain measures, P the finite protected-obligation set, and v(y,p) in {true,false,unknown} the supplied evidence verdict. Higher objective values are preferable. This candidate uses Pareto order; it does not assume every historical improvement objective is reducible to this order.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 4. Ceiling-raising dimensions

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “4. Ceiling-raising dimensions”. Predecessor model or evidence; not synthesized or adopted.*

A move is a ceiling candidate when it strengthens at least one of the following
without weakening a protected earlier result unless that earlier result is explicitly
superseded:

1. theorem strength;
2. characterization strength;
3. reduction strength;
4. minimality strength;
5. assumption reduction;
6. scope/generalization across a wider declared class;
7. explanatory unification;
8. discriminating power between rival architectures;
9. preservation guarantees;
10. validation strength for the same central claim.

These dimensions are not assigned unsupported cardinal weights.

## 5. Mathematical model

Define y ≻ x iff q_i(y) >= q_i(x) for every i and q_j(y) > q_j(x) for some j. Admissible strict successors S_K(x) = {y: frame(y)=K, y≻x, and every p in P has v(y,p)=true}. Frontier_K(x)=ND(S_K(x)), where ND retains candidates not strictly dominated by any other admissible candidate. Missing relevant evidence produces OPEN, not a pass. The legacy RTC state additionally includes result frontier, search coverage, protection state, evidence basis, OPEN and frame. Its full adaptive recurrence freezes, localizes, generates, challenges, updates, recomputes and reselects after material change.

<a id="cross-tool-functionality-transfer"></a>

### Cross-tool functionality transfer as a candidate generator

For a target tool T, let F_T be the functionality demonstrated by other tools or iterations, admitted on an explicit evidence basis. The historical Raise the Roof generator proposes C(T) = {f(T) : f ∈ F_T, TypeCompatible(f,T), PreserveCandidateJob(f,T)}. Candidate job compatibility is only a generation-stage filter. Apply the same §5 admissibility, protected-obligation and strict-gain checks to C(T), retaining the nondominated passing successors. Do not infer a scalar gain or proven preservation merely from the generator's eligibility. This specializes candidate generation, not the governing RTC job or a new mandatory tool. Historically classified as a K2 configured tool or K3 meta package (lineage unresolved), tool/capability-level STRENGTHEN with a cross-tool functionality transfer generator. Generator discovery, licensing and native implementation remain OPEN.

Recovery provenance: [Raise the Roof correction](https://github.com/thytabakman-jpg/Reaserch/blob/de66da7b1603b43a90fb3007a7082d40351e6506/Tool%20Research%20Transfer%20v1.md#batch-005-roof-functionality). The historical formulation and its exact source are retained there.

### Recovered source passage: Native successor relation

*Source: [RTC_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/RTC_FULL_MATH_001_2026-09-26.md), original section “Native successor relation”. Historical model; not reconciled or adopted by this recovery pass.*

For state x and job/basis K, let Gen_K(x) be currently admitted candidate generators.

Admissible strict successors:

Succ_K(x)
=
{x' :
 exists g in Gen_K(x),
 x'=g(x),
 Adm_K(x,x')=PASS,
 Preserve_K(x,x')=PASS,
 StrictGain_K(x,x')=PASS}.

Return the nondominated frontier:

Frontier_K(x)
=
ND_{succ_K}(Succ_K(x)).

No total scalar order is assumed.

### Recovered historical display: Raise the Ceiling

*Source: [historical System Center](https://github.com/thytabakman-jpg/Reaserch/blob/e71b2d9646711dd80a34d382bdb7ba1f555b07f8/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#815-rtc_raise_ceiling). Original colour/status and competing generation displays retained as historical claims, not current certification.*

$$
\color{green}{
RTCState
=
\langle
ResultFrontier,
SearchCoverage,
ProtectionState,
EvidenceBasis,
OPEN,
Frame
\rangle
}
$$

$$
\color{green}{
FREEZE
\rightarrow
TYPE
\rightarrow
LOCALIZE
\rightarrow
DISCOVER/SELECT
\rightarrow
GENERATE
\rightarrow
CHALLENGE
\rightarrow
UPDATE
\rightarrow
RECOMPUTE
\rightarrow
RESELECT
}
$$

**Generation 002 refinement (CTIR V6) — RTC.**

#### RTC

[
\color{green}{
Succ_K(x)
=
\{x':
Adm_K(x,x')\land Preserve_K(x,x')\land StrictGain_K(x,x')\}
}
]

[
\color{green}{
Frontier_K(x)
=
ND_{\succ_K}(Succ_K(x))
}
]

[
\color{green}{
FullMath(RTC)=\langle N_R,W_R,G_R,P_R,L_R\rangle
}
]

**Return to Generation 001.**

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — Semantics

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “Semantics”. Historical candidate; not adopted or reconciled.*

SEARCH_COMPLETE_RELATIVE_TO_BASIS means no live unexplored route is demonstrated under
the declared search basis.

RESULT_MAXIMAL_OVER_SPACE means no admissible stronger successor exists in the declared
successor space.

The second cannot be inferred from the first without a valid CoverageCertificate.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 6. Strength relation

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “6. Strength relation”. Predecessor model or evidence; not synthesized or adopted.*

A candidate result (R') is a strict ceiling raise over (R) only when the project
can state why (R') is stronger on the same research spine.

Permitted grounds include:

- (R') entails (R) under the same or weaker assumptions and adds a new consequence;
- (R') preserves the same consequence under strictly weaker assumptions;
- (R') extends the result to a wider explicitly typed class without changing the
  central object;
- (R') converts a one-way result into a necessary-and-sufficient characterization;
- (R') replaces an existence claim with a constructive method;
- (R') replaces a representation claim with a behavior-preserving equivalence,
  separation, reduction, or minimality result;
- (R') supplies a stronger validation status for the same central claim.

When two results strengthen different incomparable dimensions, preserve both as
admissible ceiling branches rather than inventing a total ordering.

### Finite comparison with declared admission

A comparison basis can name six distinct coordinates: contract, evidence, jobs, population, allowed continuations, and protected observations. Equality of a structured basis requires every coordinate to match. Matching declared identifiers does not establish the truth or adequacy of the underlying evidence or the equivalence of separately named bases.

Being generated is not being admissible. With explicit admission, a generated row proceeds to objective and protection checks only if it matches the basis and has a positive continuation verdict. A negative verdict rejects the row; missing or indeterminate admission leaves it open. The strict Pareto frontier is taken over those rows that also preserve the protections and strictly improve the baseline. Generated rows can describe search effort but cannot gain or dominate merely by appearing in the input. A finite frontier does not certify global maximality.

<a id="reconciled-continuation-basis-provenance"></a>

### Continuation-basis recovery provenance

The finite comparison above reconciles the historical six-coordinate basis B=(K,E,J,L,H,P), with semantic contract, environment/evidence, jobs, population, admitted continuations/interventions and protected observations. Index equivalence, specialization, maximality and genericity by this basis; a matching identifier is not semantic proof. For a candidate c, H_adm(c,K,E) is the licensed subset of H_gen(c,K,E), the generated/reachable continuation family. Behavioral equivalence concerns the admitted family; search-power comparison can examine the generated family separately. The bounded explicit admission gate realizes only declared verdict and identifier checks.

Recovery provenance: [transfer-034](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-034), [transfer-035](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-035); [existing bounded implementation and tests](https://github.com/thytabakman-jpg/Personal-Tools/commit/395f33517a6e5e364340628bf651d7f9a559d82e). No historical maximality or specialization claim is promoted.

## 6. Mathematical justification

Pareto strict dominance is irreflexive and transitive on equal-dimensional vectors. Removing dominated candidates from a finite set retains all maximal elements, including distinct candidates with equal objective vectors. A protection failure excludes a candidate regardless of gain. These are conditional results over the admitted finite frame; the semantic validity and completeness of measures and evidence require independent witnesses.

### Recovered candidate: RTC_COVERAGE_CERTIFICATE_CONTRACT — By-products

*Source: [RTC_COVERAGE_CERTIFICATE_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_COVERAGE_CERTIFICATE_CONTRACT.md), section “By-products”. Historical candidate; not adopted or reconciled.*

- The certificate separates a search-control claim from a theorem-like maximality claim.
- New generators or representations naturally invalidate old maximality certificates.

### Recovered candidate: RTC_FAILURE_RESELECTION_CONTRACT — By-products

*Source: [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md), section “By-products”. Historical candidate; not adopted or reconciled.*

- Failure records become reusable search-control objects rather than prose-only diagnostics.
- Invalidated-generator conditions provide a general anti-loop mechanism.
- Relative closure is reopenable without contradiction when its basis changes.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — By-products

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “By-products”. Historical candidate; not adopted or reconciled.*

- Result frontier and search coverage are distinct state spaces.
- Success needs a typed record just as failure does, but the schemas are asymmetric.
- Search coverage makes relative closure auditable.
- Branch-aware search avoids silently discarding incomparable improvements.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 18. Search completeness, result maximality, and coverage certificates

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “18. Search completeness, result maximality, and coverage certificates”. Predecessor model or evidence; not synthesized or adopted.*

RTC v2 treats these as different claims.

SEARCH COMPLETENESS requires evidence that every admitted route within a declared frame, evidence basis, detector, capability registry, generator package set and search bound has been covered or validly excluded. Merely finding no demonstrated live route is weaker: label that outcome basis-relative closure, not search completeness.

RESULT MAXIMALITY is stronger: no admissible stronger successor exists in the relevant
successor space.

Search completeness under a bounded generator basis does not entail result maximality in the full admissible successor space.

Ordinary RTC terminal output therefore reports basis-relative closure. Stronger
maximality language requires an independently justified CoverageCertificate.

A CoverageCertificate records:
- the successor space or typed class over which maximality is claimed;
- the generator-completeness relation connecting available generators to that space;
- the exploration coverage actually established;
- assumptions and evidence supporting completeness;
- unresolved or excluded regions;
- challenger and verification basis;
- invalidation and reopen conditions.

No CoverageCertificate is manufactured merely because all currently known generators
failed or because a cycle budget ended.

## 7. Algorithms and complexity

Validate inputs and normalize exact rational vectors; classify each supplied candidate by frame, gain and protection verdict; compute the exact nondominated frontier by the dimension-specific algorithms below. For n candidates, d dimensions and p protections, bounded work is O(n(d+p)+n²d) excluding rational arithmetic bit complexity. No unbounded generation is attempted.

<a id="explanatory-gain-through-compression"></a>

### Explanatory gain through functional compression

A recovered research-method candidate alternates explanatory improvement and compression without requiring growth in the presented document. State how predecessors contribute to the actual research questions rather than listing names; independently challenge the proposed lineage for false descent; use the smallest supported set of function-specific carriers for the reader-facing result; then test whether the questions themselves provide a stronger explanatory structure. Distinguish theoretical knowledge retained in its authoritative knowledge system from prose added to the published artifact. Consolidate supplies preservation accounting; RTC compares evidenced explanatory gains on the frozen job, not word count. The historical case motivates the candidate but establishes neither universal improvement nor autonomous native generation. Qualification remains OPEN.

Recovery provenance: [TM15](https://github.com/thytabakman-jpg/Reaserch/blob/de66da7b1603b43a90fb3007a7082d40351e6506/Tool%20Research%20Transfer%20v1.md#batch-005-roof-compression).

### Recovered candidate: RTC_FAILURE_RESELECTION_CONTRACT — Adaptive RTC loop

*Source: [RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md), section “Adaptive RTC loop”. Historical candidate; not adopted or reconciled.*

FREEZE -> TYPE -> LOCALIZE -> SELECT GENERATOR -> GENERATE -> CHALLENGE
Survivor -> ACCEPT -> RECOMPUTE -> continue
Reject/OPEN -> FAILURE SIGNATURE -> UPDATE SEARCH STATE -> RECOMPUTE -> RESELECT
External -> HANDOFF + REOPEN CONDITION
No live route -> RELATIVE CLOSURE

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Search policy

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Search policy”. Historical candidate; not adopted or reconciled.*

Do not impose a total ordering without an independently grounded selector.
Preserve non-dominated generator packages.
A previous success is evidence about a generator, not automatic priority.
A previous failure is evidence about a generator only under its recorded basis.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 5. Recursive ceiling rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “5. Recursive ceiling rule”. Predecessor model or evidence; not synthesized or adopted.*

For a currently supported maximal result (R_n) within the declared comparison basis on the active spine (or each incomparable maximal branch where no unique strongest result is established):

1. identify exactly what (R_n) establishes;
2. identify its assumptions, indices, scope, and unresolved coordinates;
3. generate admissible stronger successors (R_{n+1});
4. reject successors that merely add content without strengthening the spine;
5. test each surviving successor for information loss, hidden selectors, scope drift,
   unsupported generalization, and loss of prior demonstrated behavior;
6. promote only a successor that is genuinely stronger under an explicit comparison
   relation;
7. treat the promoted result as the next baseline and repeat.

No result is treated as the final ceiling merely because it is publishable, novel,
or stronger than the immediately preceding result.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 16. Failure-to-reselection control

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “16. Failure-to-reselection control”. Predecessor model or evidence; not synthesized or adopted.*

A failed or OPEN ceiling candidate is not terminal merely because it does not survive.
When its failure can change the reachable successor space, generator choice, evidence
requirement, dependency location, or closure status, emit the candidate contract in:

[RTC_FAILURE_RESELECTION_CONTRACT.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_FAILURE_RESELECTION_CONTRACT.md)

The required transition is:

candidate failure
-> typed FailureSignature
-> search-state update
-> frontier/job recomputation
-> state-relative capability reselection
-> materially different generator or changed-basis retry
-> new candidate/challenge.

A generator or package invalidated on a recorded basis is not retried until that basis
materially changes.

The following remain distinct:
- candidate rejection;
- generator exhaustion relative to a basis;
- external/evidence block;
- no live demonstrated route under the current basis;
- relative closure;
- global ceiling.

Finite failure of salient candidates never licenses global-ceiling language by itself.

Challenge-only use remains valid. The adaptive loop is required only when the selected
job is ceiling raising and a failure changes or can change subsequent search.

Terminal reporting uses basis-relative closure unless stronger coverage is independently
established.

## 8. Execution architecture

One synchronous independent invocation over a frozen candidate set. A caller can supply a new baseline and new candidates for another invocation; adaptive generator selection, success/failure signatures, re-entry and independently certified coverage remain OPEN. No legacy wrappers, controller or automatic workflow is introduced.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Meta/self-application boundary

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Meta/self-application boundary”. Historical candidate; not adopted or reconciled.*

RTC may self-apply during bounded architecture testing. Once the live blocker becomes
comparative empirical performance, self-application terminates and routes to validation.
Further internal redesign without a new material defect does not count as a ceiling
raise.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 17. Success-to-reentry control

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “17. Success-to-reentry control”. Predecessor model or evidence; not synthesized or adopted.*

A verified ceiling successor is not merely an endpoint. When a surviving successor
materially changes the strongest result, live frontier, admissible successor space,
dependency structure, or useful capability set, freeze that verified successor as the
new object and rerun the ceiling operation.

The success transition is:

verified successor R_n+1
-> freeze R_n+1 as the new baseline
-> recompute spine and live frontier
-> rediscover useful jobs
-> reselect the state-relative capability/generator package
-> generate and challenge a strictly stronger same-spine successor
-> repeat while material delta survives.

This is complementary to section 16. Failure changes the search policy through a
FailureSignature. Success changes the object being searched.

A successful successor does not license repetition of the same generator by inertia.
The new state must justify the generator/package again. Capability selection is
recomputed because a successful raise can expose a different next job.

A new success cycle requires a material delta such as:
- stronger supported proposition;
- weaker assumptions for a preserved result;
- wider typed scope;
- new constructive consequence;
- changed dependency/frontier location;
- changed admissible successor space;
- changed useful capability package.

Rewording, duplicate representation, or content accumulation does not open another
cycle.

The bidirectional adaptive loop is therefore:

FREEZE
-> TYPE
-> LOCALIZE
-> DISCOVER JOBS
-> SELECT/COMPOSE CAPABILITIES
-> GENERATE
-> CHALLENGE
-> survivor: ACCEPT -> FREEZE SUCCESSOR -> RECOMPUTE -> RESELECT -> CONTINUE
-> reject/open: FAILURE SIGNATURE -> UPDATE SEARCH STATE -> RECOMPUTE -> RESELECT
-> external: HANDOFF + REOPEN CONDITION
-> no live route: BASIS-RELATIVE CLOSURE.

Terminal verification must distinguish:
- no material delta under the declared detector/capability/evidence basis;
- cycle-budget exhaustion;
- external/evidence block;
- incomparable live branches;
- global ceiling.

Only the first four are ordinary local stopping states. None by itself certifies a
global ceiling.

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

No local module dependency. Python standard library only. Candidate generation, evidence licensing, same-job semantics and objective design remain host inputs; no combined tools are invoked.

### Collective ownership and optional composition

Own general comparison of admissible strict successors on the declared gain and protection basis. Target-specific diagnosis, objective semantics and preservation evidence may be supplied by any admissible provider; Architect retains architecture-specific judgment, Repair retains defect correction, and Consolidate retains synthesis. No mandatory use of Raise the Ceiling by other tools or mandatory use of them by Raise the Ceiling. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

[raise_the_ceiling.py](../../Tools/raise_the_ceiling.py) implements strict_dominates and run_raise_the_ceiling. The code maps the finite successor and nondominated-frontier equations to exact comparisons and per-candidate dispositions. It does not validate the truth of a supplied preservation verdict or discover the objective vector. `ComparisonBasis` activates the explicit continuation gate; an opaque string frame can opt in with `continuation_admission` and otherwise retains the earlier bounded path. The gate accepts a candidate-ID mapping of True, False or None, evaluated after the basis match and before scoring. `generated_candidates` enumerates supplied row IDs; `licensed_continuations` contains those with a positive same-basis verdict (None when the gate was not applied), independently from strict gain or protected behaviour. These are supplied verdicts, not runtime certification of a generator or its authority.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Raise the Ceiling/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_each_basis_coordinate_matters`, `test_structured_basis_cannot_silently_skip_gate` | OPEN — Basis identity and continuation admission are checked; host gain/protection evidence authenticity remains open. |
| Raise the Ceiling/I02 | [§5](#5-mathematical-model) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_frontier_and_protection` | OPEN — Finite Pareto filtering and protection gate are checked; objective validity is host supplied. |
| Raise the Ceiling/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_generation_license_and_valid_improvements_are_separate` | OPEN — Generation, license and strict improvement are distinguished; provider completeness remains open. |
| Raise the Ceiling/I04 | [§11](#11-verification-and-evidence) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_all_subsets_of_nine_grid_points` | OPEN — Finite grid exhaustive oracle; candidate search coverage beyond supplied set remains open. |
| Raise the Ceiling/F01 | [§4](#4-mathematical-foundations) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_protection_ids_are_not_character_sequences` | OPEN — Typed protection inventory checked; reconcile full comparison-domain assumptions. |
| Raise the Ceiling/F02 | [§5](#5-mathematical-model) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_all_dimensions_and_tied_ids_preserve_input_order` | OPEN — Finite nondominated vector semantics tested; broader comparison relations remain open. |
| Raise the Ceiling/F03 | [§6](#6-mathematical-justification) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_skyline_matches_enumeration_of_sorted_admitted_points` | OPEN — Independent enumeration checks skyline; formal proof scope and unsupported comparison models remain open. |
| Raise the Ceiling/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/raise_the_ceiling.py`: `run_raise_the_ceiling, ComparisonBasis` | `Tests/test_raise_the_ceiling.py`: `test_exact_and_no_gain` | OPEN — Exact no-gain case tested; global maximality and continuation coverage remain open. |

## 11. Verification and evidence

**Bounded execution receipt (CPython 3.13.5).** Both existing frontier tests passed. The cross-tool test uses a verified repair check and before/after coverage counts to identify a strict same-frame gain. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt.

[test_raise_the_ceiling.py](../../Tests/test_raise_the_ceiling.py) supplies tests for strict gains, incomparable frontier members, protection failure, missing evidence and frame drift. The scoped tests distinguish all six kinds of basis drift, denied and missing admission, preservation failure and absence of strict gain. A finite skyline oracle compares admitted Pareto frontiers across combinations of continuation verdicts. Adaptive recurrence, full adequate evidence and historical protected-behaviour equivalence remain OPEN.

### Recovered candidate: RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23 — Required validation before promotion

*Source: [RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md](https://github.com/thytabakman-jpg/Reaserch/blob/a8f0c83e0036eebbaeef01c2b79010a86160f629/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/RTC_ADAPTIVE_FRONTIER_SEARCH_V2_CANDIDATE_2026-09-23.md), section “Required validation before promotion”. Historical candidate; not adopted or reconciled.*

1 v2 vs bidirectional-v1 vs IC-017-only ablation.
2 unlike research, formal, backend, and artifact holdouts.
3 frozen-packet stability.
4 branch-explosion complexity/adversarial fixture.
5 A16 regression.
6 verify unique incremental behavior beyond plain ImprovementCore.

### Independent finite frontier qualification

For three or more dimensions, sort the M distinct admitted vectors in descending lexicographic order and retain a vector only if no previously retained vector dominates it. Later distinct vectors cannot dominate earlier vectors: at their first unequal coordinate the later vector is smaller. Every discarded earlier vector has a retained dominator, and strict dominance is transitive. Thus a candidate is dominated by an earlier vector iff it is dominated by an earlier retained vector; induction proves that the retained list is exactly the maximal set. All tied candidate identities are recovered in original input order. With F final distinct maximal vectors, the comparison bound is O(d M F) plus O(d M log M) sorting, excluding rational bit complexity. Worst-case quadratic dependence remains; output and evidence gates are unchanged. The Desktop backlog experiment on the preceding source tested 1,200 independent finite exact-rational frames and 24 paired median timing configurations against the production frontier and a pairwise oracle; all agreed, and this candidate was faster in every measured configuration. This is scoped performance evidence, not a universal speed guarantee. [Desktop receipt](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47694800405) (private host; access may be restricted).

For a finite admitted two-dimensional set, partition by first objective x. At each x retain candidates having the greatest second objective y at that x only if y strictly exceeds the second objectives of all larger x levels; ties at the same maximal vector retain every candidate identity. This skyline characterization follows directly from strict Pareto dominance. Tested the actual finite-frontier implementation over all 2^9 = 512 subsets of the integer grid {0,1,2}² against this separate oracle, with baseline (0,0); all agreed. Combined with the earlier continuation and protection tests, this remains a bounded comparison result; generator coverage, semantic gain and global maximality are OPEN.

### Exact frontier acceleration and recursive verification

After same-frame, protection and strict-gain admission, normalize each objective vector once to exact rational values. Let N be the admitted candidate count and M the number of distinct vectors. Equal vectors cannot strictly dominate each other; retain every tied candidate ID and its original order. One-dimensional maximality is the largest coordinate. In two dimensions, sort distinct vectors lexicographically descending. A vector (x,y) is maximal exactly when y strictly exceeds the greatest y of every preceding vector (with the first vector admitted). Proof: an earlier vector has x' >= x, and if y' >= y, distinctness supplies at least one strict inequality; a later distinct vector cannot dominate the current one because its x is smaller or its equal x has a smaller y. Thus the sorted sweep preserves the entire strict Pareto frontier. The two-dimensional frontier computation uses O(M log M + N) vector-level work; the one-dimensional case O(N + M); higher-dimensional fallback compares distinct normalized vectors in O(M²d + N) for d coordinates, ignoring rational bit complexity and input admission. No scalar weighting or candidate deletion is introduced. Bare text, mappings and nonblank-ID violations are rejected as protection collections rather than silently interpreted as characters or invalid identifiers.

Native Show Me The Math recovered the old antichain dominance-call count n²+n on n=1..8; the count follows because all n candidates pass the baseline and no one of the n admitted candidates dominates any of the n tested candidates. The new sorted frontier avoids those n² repeated comparisons and normalization. The old and new outputs were exactly equal on a 500-candidate two-dimensional antichain. Three runs per implementation in CPython 3.13.5 gave median 0.812317 s versus 0.003868 s (approximately 210x for this workload, not a general timing guarantee). An independent pairwise oracle matched 400 seeded finite cases across 1, 2, 3 and 5 dimensions including exact fractions and tied candidate identities. The existing complete 512-subset two-dimensional oracle also passed. The full scoped 74-test suite passed. Candidate generation, semantic preservation evidence and global maximality remain OPEN.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

Finite candidate evaluation only; generator, search coverage and global maximality qualification remain OPEN.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Investigate alternative gain orders (including task-specific strict improvement relations), evidence-bearing preservation contracts, search coverage, generator selection and fixed-point termination. Finite candidate absence cannot establish global maximality. Legacy configured recurrence is not imported into this independent candidate.

### Recovered predecessor material: CEILING_RAISING_PROTOCOL — 20. Current-version and supersession rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/CEILING_RAISING_PROTOCOL.md), “20. Current-version and supersession rule”. Predecessor model or evidence; not synthesized or adopted.*

Sections 16-19 define the current adaptive RTC v2 behavior and supersede any earlier
reading of this protocol under which Raise-the-Ceiling:
- merely generated and challenged one candidate;
- repeated the same generator after success by inertia;
- treated candidate failure as ceiling evidence without a typed search-state update;
- treated finite search exhaustion as result maximality;
- treated cycle-budget exhaustion as convergence.

Historical fixtures and IC versions may preserve older RTC behavior for comparison.
Current toolkit activation must resolve RTC through this protocol and the current
PracticalCore capability registry rather than reconstructing old behavior from a
historical IC file.

<a id="recovered-basis-relative-marginal-yield"></a>

### Recovered basis relative marginal yield

For repeated observation or search passes, distinguish MATERIAL_STRUCTURAL_GAIN, MEANINGFUL_REFINEMENT and NO_NEW_MATERIAL_GAIN on the frozen result-sensitive basis. Repetition without new material coordinates across materially varied orders or representations may provide basis-relative evidence of saturation; remaining proof, validation and comparison obligations do not disappear. This is a candidate coverage signal rather than proof of maximality or a universal stopping rule. It refines the existing separation of result frontier and search coverage. Matched variation and a declared marginal-gain comparison are required; no automatic threshold is admitted.

Historical research provenance: [capability 3](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-3). The source excerpts preserve the original distinctions and exact source locations. These are bounded research refinements, not claims of implementation or complete qualification.

## 13. Sources and provenance

Legacy [RTC CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/rtc-raise-ceiling_CTIR_001_2026-09-26.json) (blob 45a991c86a1c7f9beecd022f35c233bf00f0993c) defines the protected same-job strict-successor frontier and adaptive search. The exact rational Pareto specialization is a new bounded implementation decision. Source retirement and full historical evidence reconciliation remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).

## Optional application: improve an instructional experience

Explore opportunities across narrative framing, contrastive examples, faithful diagrams, interaction and the return to the original problem, not only aesthetic polish. Compare a static alternative and an interactive alternative when the interaction can reveal a new distinction, test a prediction or support transfer. Preserve the approved identity and explicit protections. Use the existing comparison basis, admissible outcome vectors and Pareto review; do not invent a single learning score or assume more movement or detail is an improvement. Record learner outcomes as OPEN when only design judgments exist. Pedagogy's learning-journey and visual-distinction audits may supply bounded evidence.
