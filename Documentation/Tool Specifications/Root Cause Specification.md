# Root Cause Specification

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
