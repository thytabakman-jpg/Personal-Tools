# Raise the Ceiling Specification

Version: 1.2 | Status: initial greenfield specification and bounded native candidate; full qualification OPEN.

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

Raise the Ceiling (RTC; legacy nucleus Strengthen) seeks strict improvements for the same job while preserving protected behaviour. It is not an arbitrary expansion of content or an outer controller. The initial independent operation evaluates supplied finite successor candidates.

## 2. Success conditions and invariants

Freeze the job/frame, gain dimensions and protections. Admit a successor only with a strict improvement and evidence for every protected obligation. Preserve incomparable improvements and unresolved candidates. Absence of a demonstrated improvement is not global maximality. Both success and failure can change the future search frontier.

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

## 4. Mathematical foundations

Let K be a frozen frame, x the baseline, q: X -> Q^d a vector of comparable gain measures, P the finite protected-obligation set, and v(y,p) in {true,false,unknown} the supplied evidence verdict. Higher objective values are preferable. This candidate uses Pareto order; it does not assume every historical improvement objective is reducible to this order.

## 5. Mathematical model

Define y ≻ x iff q_i(y) >= q_i(x) for every i and q_j(y) > q_j(x) for some j. Admissible strict successors S_K(x) = {y: frame(y)=K, y≻x, and every p in P has v(y,p)=true}. Frontier_K(x)=ND(S_K(x)), where ND retains candidates not strictly dominated by any other admissible candidate. Missing relevant evidence produces OPEN, not a pass. The legacy RTC state additionally includes result frontier, search coverage, protection state, evidence basis, OPEN and frame. Its full adaptive recurrence freezes, localizes, generates, challenges, updates, recomputes and reselects after material change.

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

## 6. Mathematical justification

Pareto strict dominance is irreflexive and transitive on equal-dimensional vectors. Removing dominated candidates from a finite set retains all maximal elements, including distinct candidates with equal objective vectors. A protection failure excludes a candidate regardless of gain. These are conditional results over the admitted finite frame; the semantic validity and completeness of measures and evidence require independent witnesses.

## 7. Algorithms and complexity

Validate inputs and normalize exact rational vectors; classify each supplied candidate by frame, gain and protection verdict; compare admitted candidates pairwise to retain the nondominated frontier. For n candidates, d dimensions and p protections, bounded work is O(n(d+p)+n²d) excluding rational arithmetic bit complexity. No unbounded generation is attempted.

## 8. Execution architecture

One synchronous independent invocation over a frozen candidate set. A caller can supply a new baseline and new candidates for another invocation; adaptive generator selection, success/failure signatures, re-entry and independently certified coverage remain OPEN. No legacy wrappers, controller or automatic workflow is introduced.

## 9. Composition and dependencies

No local module dependency. Python standard library only. Candidate generation, evidence licensing, same-job semantics and objective design remain host inputs; no combined tools are invoked.

## 10. Implementation correspondence

[raise_the_ceiling.py](../../Tools/raise_the_ceiling.py) implements strict_dominates and run_raise_the_ceiling. The code maps the finite successor and nondominated-frontier equations to exact comparisons and per-candidate dispositions. It does not validate the truth of a supplied preservation verdict or discover the objective vector.

## 11. Verification and evidence

[test_raise_the_ceiling.py](../../Tests/test_raise_the_ceiling.py) supplies tests for strict gains, incomparable frontier members, protection failure, missing evidence and frame drift. Tests are supplied; execution and real-task qualification are not yet recorded. Independent oracle, adaptive recurrence and historical protected-behaviour equivalence remain OPEN.

## 12. Alternatives and open questions

Investigate alternative gain orders (including task-specific strict improvement relations), evidence-bearing preservation contracts, search coverage, generator selection and fixed-point termination. Finite candidate absence cannot establish global maximality. Legacy configured recurrence is not imported into this independent candidate.

## 13. Sources and provenance

Legacy [RTC CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/rtc-raise-ceiling_CTIR_001_2026-09-26.json) (blob 45a991c86a1c7f9beecd022f35c233bf00f0993c) defines the protected same-job strict-successor frontier and adaptive search. The exact rational Pareto specialization is a new bounded implementation decision. Source retirement and full historical evidence reconciliation remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).
