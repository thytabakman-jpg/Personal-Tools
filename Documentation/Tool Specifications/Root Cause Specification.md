# Root Cause Specification

Version: 1.3 | Status: initial greenfield specification and bounded native candidate; full qualification OPEN.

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

Root Cause (legacy Diagnosis / RootCause) identifies intervention-testable generators of a specified recurring failure, rather than merely describing a symptom. The initial standalone kernel discriminates explicitly supplied hypotheses using admitted observations and separate causal/root evidence. Repair execution is outside scope.

### Recovered source passage: Native target

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Native target”. Historical model; not reconciled or adopted by this recovery pass.*

RootCause does not seek merely a causal predecessor.

For protected recurring failure class F and frozen basis K, RootCause seeks the
smallest stable upstream generator g such that:

1. g explains the protected recurrence class;
2. g remains causally relevant across representation changes;
3. removing/repairing g would break the recurrence class under the declared basis;
4. no admitted rival strictly dominates g on those rootness coordinates.

Rootness is therefore claim-relative and recurrence-relative.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Purpose

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Purpose”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

A diagnosis is not a problem list, a root-cause slogan, a repair proposal, or a post-hoc
explanation. It is a typed, evidence-bounded model of an observed failure that distinguishes
what happened, where it happened, what generated it, what merely enabled it, and what evidence
would discriminate live rivals.

## 2. Success conditions and invariants

Freeze the failure, contrast, recurrence and observation boundary. Keep rejected and live rival hypotheses, distinguish survival from causation and repair efficacy from attribution, preserve unknowns and require a declared root criterion. Never promote a unique root while an undiscriminated live rival or incomplete hypothesis domain remains. Reopen on contradictory post-repair observations.

### Recovered source passage: Root admissibility

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Root admissibility”. Historical model; not reconciled or adopted by this recovery pass.*

RootAdmissible_F(c)

iff

F subseteq Explain(c)
and Stable(c)
and BreaksRecurrenceOnRemoval(c)
and CounterEvidence(c)=empty
and Open(c)=empty.

A candidate may be causal and still fail root admissibility.

### Recovered source passage: Local closure

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Local closure”. Historical model; not reconciled or adopted by this recovery pass.*

Close_RC,K(R_t)=PASS iff:

1. at least one root-admissible candidate exists;
2. no live smaller-generator challenge remains;
3. every rejected material rival has a discrimination witness;
4. unresolved rootness coordinates are empty;
5. TRC is terminal;
6. upstream basis remains valid;
7. resource exhaustion is not being mislabeled as closure.

Otherwise return OPEN/BLOCKED/CONFLICT/RETURN_REENTER/RESOURCE_STOP as appropriate.

### Recovered historical model: DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26 — 6. Closure

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26.md), “6. Closure”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Close_K(Z_t)=PASS only relative to declared hypothesis/model coverage, causal semantics, contrast,
root criterion, admitted continuation basis and blocked/open tests.

Global causal completeness is not claimed.

DefinitionClosed(Diagnosis/RootCause)=PASS.

The former red general rho leaf is resolved by correct parameterization.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Anti-patterns

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Anti-patterns”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

- naming a pattern as a root cause without a causal mechanism;
- compressing multiple failures because they share vocabulary;
- declaring "external" because internal evidence is absent;
- treating missing logs as evidence of where execution failed;
- diagnosing from repository architecture when the symptom is connector latency;
- using a repair proposal as evidence for the diagnosis that motivated it;
- declaring diagnosis complete because a control file or validator now exists;
- treating recurrence after repair only as a new defect rather than evidence against the prior diagnosis;
- allowing a diagnostic protocol to mutate the target it is diagnosing;
- assuming that two different instructions conflict without checking scope and precedence, or that an established conflict caused the observed failure without a discriminating test.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Closure rule

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Closure rule”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Diagnostic closure is relative to the frozen failure, recurrence class, observation boundary,
evidence basis, and rival set. Global causal completeness is never inferred from finite search.
A material new observation, recurrence after licensed repair, failed selective intervention, or
new rival reopens diagnosis.

## 3. Inputs, outputs and state

Inputs: explicit failure, contrast, recurrence class and root criterion identifiers; admitted observation mapping; named hypotheses with predicted observations and tri-state causal and root-criterion verdicts; tri-state hypothesis-coverage verdict. Output: surviving, contradicted, unresolved and root-qualified hypotheses, missing prediction evidence, and disposition. External semantic evidence and intervention tests must be supplied by the host.

### Recovered source passage: State

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “State”. Historical model; not reconciled or adopted by this recovery pass.*

Let

R_t =
<F,E,C_t,G_t,X_t,U_t,M_t,K>

where:

F
protected recurring failure class.

E
admitted evidence.

C_t
current causal candidates.

G_t
current causal/upstream relation graph.

X_t
counterexamples and removal tests.

U_t
unresolved rootness obligations.

M_t
failed/equivalent route memory.

K
frozen basis/authority/currentness context.

### Recovered source passage: Candidate type

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Candidate type”. Historical model; not reconciled or adopted by this recovery pass.*

A candidate c carries:

<c,
 level(c),
 Explain(c),
 Evidence(c),
 CounterEvidence(c),
 UpstreamOf(c),
 Stable(c),
 BreaksRecurrenceOnRemoval(c),
 Open(c)>.

Levels are descriptive, not a mandatory total order:

SYMPTOM
LOCAL_MECHANISM
ENABLING_CONDITION
OWNERSHIP_CONFIGURATION
REPRESENTATION_TRANSITION
ROOT_GENERATOR.

### Recovered historical model: DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26 — 1. State

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26.md), “1. State”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Let

Z_t
=
<H_t,M_t,E_t,I_t,F,Fbar,rho,Roles_t,Phi_t,N_t,B_t>

where:

H_t = live hypotheses;
M_t = live causal-model family;
E_t = evidence;
I_t = admissible tests/interventions;
F = explanandum;
Fbar = contrast;
rho = explicit root criterion;
Roles_t = typed causal/repair roles;
Phi_t = set-valued causal/root output;
N_t = continuation-relevant negative/search memory;
B_t = OPEN/BLOCKED/CONFLICT boundary state.

### Recovered historical model: DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26 — 4. Determinacy output

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26.md), “4. Determinacy output”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Phi_t
=
<Root_{rho,K}(Z_t),DetState_t>

where

DetState_t
in
{UNIQUE,SET_VALUED,UNDERDETERMINED,OPEN,BLOCKED}.

Set-valued output is a successful mathematical result, not algorithmic failure.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Diagnostic object

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Diagnostic object”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

For target failure F under observation boundary O and evidence E, a diagnosis packet is:

D = <F, O, E, L, M, R, X, T, C>

F = exact observed failure and reproduction condition.
O = observation boundary: what can and cannot currently be observed.
E = evidence, with source and time/baseline identity.
L = failure localization across layers/interfaces.
M = mechanism or causal path sufficient to generate F.
R = live rival diagnoses.
X = discriminators: observations/tests whose outcomes differ across rivals.
T = intervention test: what change would be expected to alter F under each rival.
C = confidence/closure state, explicitly relative to O and E.

A root cause is admitted only when removing or changing the proposed generator is expected to
remove the failure across the declared recurrence class and materially stronger live rivals
have been discriminated against. "Common description" and "upstream location" are not enough.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Required diagnosis packet

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Required diagnosis packet”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Every consequential diagnosis records:
- diagnosis_id
- frozen_failure
- baseline_or_time_window
- observation_boundary
- evidence_ledger
- layer_map
- recurrence_class
- candidate_mechanisms
- discriminators
- tests_run
- counterfactual_challenge
- intervention_probe
- surviving_rivals
- instruction_conflict_check (sources, applicability, precedence, activation, contradiction status, causal discriminator)
- disposition
- confidence_basis
- open_coordinates
- repair_target_if_licensed
- reopen_conditions

## 4. Mathematical foundations

Let K denote the diagnostic frame and H a finite declared rival set. E is a mapping from evidence coordinates to observed values. Each h has a partial prediction map p_h; causal and root-criterion evidence are separate three-valued verdicts. Prediction equality is exact for the supplied values; probabilistic and causal models require richer contracts.

### Recovered source passage: MT-derived lexical result

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “MT-derived lexical result”. Historical model; not reconciled or adopted by this recovery pass.*

The phrase variants:

"Rout Cause"
"Root Cause"
"root-cause"

are spelling/orthographic variants with no protected-result effect.

The load-bearing semantic coordinate is "root".

Changing "root" from:
"smallest stable upstream generator of a recurring failure class"

to:
"any cause"
or
"first cause found"
or
"closest mechanism"
changes the protected result.

Therefore the root criterion is native semantics, not presentation wording.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Required distinctions

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Required distinctions”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

1. symptom: directly observed undesired behavior;
2. failure: a frozen symptom plus conditions/baseline sufficient to identify the event;
3. proximate mechanism: immediate process producing the failure;
4. enabling condition: necessary/relevant condition that does not itself generate the failure;
5. contributing factor: changes likelihood/cost/severity without being sufficient;
6. root generator: smallest supported causal mechanism explaining the declared recurrence class;
7. observability gap: missing evidence that prevents discrimination;
8. control gap: a required control is absent or bypassable;
9. repair target: the intervention point selected after diagnosis;
10. external blocker: required evidence/action lies outside current authority/tool boundary.

These types are not interchangeable.

## 5. Mathematical model

Surv_K(E)={h in H: no observed coordinate with a declared prediction contradicts E}. Caus_K is a subset supported by causal evidence; Root_{rho,K}=rho_K(Caus_K). The bounded implementation qualifies a surviving hypothesis only if every observed coordinate has a prediction, and both causal and root verdicts are true. A unique-root disposition requires one qualified survivor, no other survivor and supplied coverage true. Multiple qualified survivors yield PLURAL; missing evidence yields OPEN. A fully rejected complete finite rival set yields NO_SUPPORTED_ROOT_IN_FRAME, not a universal negative.

### Recovered source passage: Rootness vector

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Rootness vector”. Historical model; not reconciled or adopted by this recovery pass.*

For recurrence class F:

V_F(c) =
<
F subseteq Explain(c),
Stable(c),
BreaksRecurrenceOnRemoval(c),
|UpstreamOf(c)|,
-|CounterEvidence(c)|,
-|Open(c)|
>.

Dominance is componentwise Pareto dominance.

No scalar score is canonical.

The live candidate frontier is the nondominated set.

### Recovered historical display: Root Cause

*Source: [historical System Center](https://github.com/thytabakman-jpg/Reaserch/blob/e71b2d9646711dd80a34d382bdb7ba1f555b07f8/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#89-root_cause). Original colour/status and competing generation displays retained as historical claims, not current certification.*

The registered semantic object is DIAGNOSIS / Root Cause.

The parent FullMath remains open:

$$
\boxed{
\color{red}{
FullMath(ROOT\_CAUSE)
}
}
$$

Recovered diagnostic object:

$$
\boxed{
\color{green}{
D
=
\langle
F,O,E,L,M,R,X,T,C
\rangle
}
}
$$

The coordinates are exact failure, observation boundary, evidence, localization, mechanism, live rivals, discriminators, intervention test, and confidence/closure state.

A root generator is admitted only after the proposed generator predicts removal of the failure across the declared recurrence class and materially stronger live rivals have been discriminated against.

The exact general root-selection functional remains open:

$$
\boxed{
\color{red}{
\rho_{\mathrm{root}}
}
}
$$

Source Projects/Mathematics and Formal Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md

**Generation 002 refinement (CTIR V6) — Diagnosis / Root Cause.**

#### Diagnosis / Root Cause

[
\color{green}{
Root_{\rho,K}(Z)
=
\rho_K(Caus_K(Z))
}
]

with

[
\color{green}{
\rho_K:\mathcal P(CausalCandidate)\to\mathcal P(CausalCandidate),
\qquad
\rho_K(C)\subseteq C
}
]

The root criterion is an explicit input coordinate. No universal root criterion is required.

[
\color{green}{
FullMath(Diagnosis)=\langle N_D,W_D,G_D,P_D,L_D\rangle
}
]

**Return to Generation 001.**

### Recovered historical model: DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26 — 2. Survivor and causal relations

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26.md), “2. Survivor and causal relations”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Fixed-frame survivor set:

Surv_K(E)
=
{h in H_t : Comp_K(h,E)}.

Causal support is distinct:

Caus_K(Z_t)
=
{c :
 exists M in M_t
 such that
 SupportedCause_K(c;F,Fbar,M,E_t,I_t)
}.

Compatibility or repair efficacy does not imply membership in Caus_K.

### Recovered historical model: DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26 — 3. Root criterion is an input, not a missing universal operator

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/DIAGNOSIS_ROOT_CAUSE_FULL_MATH_001_2026-09-26.md), “3. Root criterion is an input, not a missing universal operator”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

Type the root criterion as a set-valued selector:

rho_K
:
P(CausalCandidate)
->
P(CausalCandidate)

with

rho_K(C) subseteq C.

Then

Root_{rho,K}(Z_t)
=
rho_K(Caus_K(Z_t)).

Different lawful rho values can encode earliest ancestor, deepest mechanism, minimal sufficient causal set,
policy-relevant source, manipulable upstream factor, or another explicitly declared root criterion.

No universal rho is required.

When rho does not discriminate all surviving candidates, the result is set-valued.

## 6. Mathematical justification

Contradiction elimination is sound relative to correct deterministic predictions and evidence. A missing prediction does not falsify a hypothesis. Observational agreement alone does not establish causal attribution; verdicts from intervention/counterfactual evidence and an explicit root criterion are independent inputs. The implementation cannot certify those inputs' truth. Post-repair disconfirmation changes the evidence frame and requires recomputation.

## 7. Algorithms and complexity

Freeze frame and evidence, compare each hypothesis against each admitted observation, separate mismatches and missing predictions, then classify causal and root-criterion evidence. For n hypotheses and m observations, expected O(nm) mapping lookups/equality comparisons and O(nm) worst-case output evidence storage. Hypothesis generation and causal inference costs are separate.

### Recovered source passage: Smaller-generator challenge

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “Smaller-generator challenge”. Historical model; not reconciled or adopted by this recovery pass.*

A first-pass root candidate is not locally closed merely because RootAdmissible holds.

The same RootCause capability is reapplied under HF2 to the changed causal state and
attacks the candidate with a smaller-generator challenge.

Local closure requires that no currently admitted rival strictly dominates the candidate
after this reapplication.

### Recovered historical model: DIAGNOSIS_PROTOCOL — Protocol

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/DIAGNOSIS_PROTOCOL.md), “Protocol”. Historical semantics or candidate; not synthesized, adopted, or qualified.*

#### D0 Freeze the diagnostic question
Record exact failure, affected object, baseline/time window, recurrence class, success condition,
authority, and protected results. Do not begin with "what is the root cause?"

#### D1 Reproduce or establish the observation
Seek a direct reproduction. When reproduction is unavailable, freeze the strongest observation
and mark REPRODUCTION_OPEN. Separate user-perceived behavior from instrumented behavior.

#### D2 Build the evidence ledger
For every datum record source, observation layer, timestamp/baseline, direct vs inferred status,
and which diagnoses it supports or contradicts. Missing telemetry is evidence about observability,
not evidence for an external cause.

#### D3 Localize before explaining
Map the path from initiating event to failure across host, connector, API/service, repository,
workflow/runtime, specialized control, generated state, and user-visible result. Mark the earliest
observed divergence and the last known-correct state. Do not collapse layers.

**Optional bounded prior-case lookup after D0–D3:** If a repeated failure, former intervention or comparable historical mechanism is relevant, query the [Root Cause research knowledge](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Tool%20and%20System%20Research/ImprovementCore/research/consolidations/ROOT_CAUSE_ROLLING_DISCOVERY_KNOWLEDGE.md) by the **independently observed** failure signature. Retrieve original evidence, conditions, failed approaches, rivals, tests, counterexamples, negative routes and OPEN statuses; retain source revision/access, and do not treat a matching historical report as a D4 diagnosis or bypass D5–D8 discrimination. An unavailable original (including private G11/G12), stale case or no match remains typed as such. This is an evidence input to the **current** Diagnosis authority, not a parallel causal decision engine.

#### D4 Generate rival mechanisms
Produce at least three materially distinct rivals when evidence permits, including:
- local/internal mechanism;
- interface/interaction mechanism;
- external/substrate mechanism;
plus a representation-error rival when the current decomposition itself can be wrong.
Do not privilege the previous diagnosis.

Mandatory instruction-conflict rival: inspect applicable instructions, protocols, configuration, state selectors, routing rules, and executable consumers for incompatible obligations, competing authority claims, stale or duplicated controls, and mutually impossible completion conditions. Trace each candidate conflict to its exact source, applicability, precedence, activation path, and observed behavior. Distinguish an actual jointly active contradiction from a merely apparent conflict resolved by scope or precedence. Record `NO_CONFLICT_EVIDENCED`, `CONFLICT_CANDIDATE`, `CONFLICT_CONFIRMED`, or `CONFLICT_CHECK_BLOCKED`, with evidence; absence of access is not a negative finding. A confirmed contradiction is a root generator only after D5–D8 causal discrimination, not by its existence alone.

#### D5 Derive discriminators
For each rival state at least one observation/test that would be expected to differ from another
live rival. For instruction-conflict candidates, test both competing directives against the same frozen input and actual authority/consumer path; use a selective precedence or removal probe where safely authorized, and check whether the original failure disappears without breaking protected behavior. Prefer tests with high information gain and low mutation risk. A diagnosis without a
discriminator remains a hypothesis.

#### D6 Run bounded discrimination
Execute available non-destructive tests first. Update rivals by evidence. Preserve multiple live
rivals when evidence does not select among them. Do not convert tool unavailability into causal
certainty.

#### D7 Causal and counterfactual challenge
Ask:
- Would this mechanism generate the exact failure?
- Does it explain recurrence and non-failures?
- What would happen if the proposed cause were removed while other conditions remained?
- Can a downstream symptom masquerade as the cause?
- Is the mechanism merely a restatement of the failure?
Use A03, A06, A09, A11, A12, A13 and Multi-Object Connector where material.

#### D8 Intervention probe
Before broad repair, prefer a reversible intervention whose expected result differs across rivals.
A successful repair can support a diagnosis only when the intervention is selective enough to
discriminate mechanisms. "Changed something and failure disappeared" is insufficient by itself.

#### D9 Diagnose, then plan
Emit one of:
- DIAGNOSED: mechanism sufficiently discriminated for the declared scope;
- PLURAL_DIAGNOSIS: multiple mechanisms jointly supported;
- DIAGNOSIS_OPEN: rivals remain;
- OBSERVABILITY_BLOCKED: decisive discriminator unavailable;
- NOT_REPRODUCED: current evidence does not establish the failure.
Only after this disposition select a repair target.

#### D10 Post-repair falsification
Reproduce the original failure test, test protected non-failures, and rerun the strongest rival.
Repair success does not retroactively prove the original diagnosis. New evidence can reopen D0-D9.

## 8. Execution architecture

One synchronous diagnostic pass. A host can add discriminators, intervention observations and revised causal evidence and rerun. Full legacy diagnostic recurrence, scope geometry, causal-model uncertainty analysis and post-repair re-entry enforcement remain OPEN. No repair or controller is called.

## 9. Composition and dependencies

No local module imports. Semantic identification of failure, observation admission, candidate generation, model semantics, evidence validity, intervention licensing and root criterion remain host responsibilities.

## 10. Implementation correspondence

[root_cause.py](../../Tools/root_cause.py) implements run_root_cause with contradiction and missing-prediction discrimination, causal/root gate and set-valued disposition. The general causal relation, model-family uncertainty and root criterion are not independently inferred by the code.

## 11. Verification and evidence

[test_root_cause.py](../../Tests/test_root_cause.py) supplies tests for unique conditional root, observational agreement without causal evidence, live unknown rival, plural roots and incomplete domain. Tests supplied, not yet recorded as executed. Historical equivalence and actual intervention qualification remain OPEN.

## 12. Alternatives and open questions

Investigate probabilistic predictions, causal identifiability, intervention and counterfactual formalization, model uncertainty, contrast-sensitive rootness, ranking without false uniqueness and post-repair falsification. The root criterion is parameterized rather than assumed universal.

### Recovered source passage: OPEN

*Source: [ROOT_CAUSE_MATHEMATICS_087.md](https://github.com/thytabakman-jpg/Take-5/blob/d3dbd9d727684d93165fcff1dcded6eb742ea42e/architecture/ROOT_CAUSE_MATHEMATICS_087.md), original section “OPEN”. Historical model; not reconciled or adopted by this recovery pass.*

- proof that the rootness vector is globally minimal;
- automated rival generation from arbitrary unstructured corpora;
- automated counterfactual intervention in external systems;
- universal host enforcement;
- infinite-frontier fairness/termination;
- whether a richer causal formalism is needed for cyclic generators.

## 13. Sources and provenance

Legacy [Diagnosis/Root Cause CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/root-cause_CTIR_001_2026-09-26.json) (blob e5e5f2adc5e6c54f9b83f78f131d266abca56744) defines survival, causation and root selection separately, explicit contrast and model uncertainty. The finite deterministic evidence gate is a new specialization. Source retirement and full research recovery remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).
