# Root Cause Specification

Version: 1 | Status: initial greenfield specification and bounded native candidate; full qualification OPEN.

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

## 2. Success conditions and invariants

Freeze the failure, contrast, recurrence and observation boundary. Keep rejected and live rival hypotheses, distinguish survival from causation and repair efficacy from attribution, preserve unknowns and require a declared root criterion. Never promote a unique root while an undiscriminated live rival or incomplete hypothesis domain remains. Reopen on contradictory post-repair observations.

## 3. Inputs, outputs and state

Inputs: explicit failure, contrast, recurrence class and root criterion identifiers; admitted observation mapping; named hypotheses with predicted observations and tri-state causal and root-criterion verdicts; tri-state hypothesis-coverage verdict. Output: surviving, contradicted, unresolved and root-qualified hypotheses, missing prediction evidence, and disposition. External semantic evidence and intervention tests must be supplied by the host.

## 4. Mathematical foundations

Let K denote the diagnostic frame and H a finite declared rival set. E is a mapping from evidence coordinates to observed values. Each h has a partial prediction map p_h; causal and root-criterion evidence are separate three-valued verdicts. Prediction equality is exact for the supplied values; probabilistic and causal models require richer contracts.

## 5. Mathematical model

Surv_K(E)={h in H: no observed coordinate with a declared prediction contradicts E}. Caus_K is a subset supported by causal evidence; Root_{rho,K}=rho_K(Caus_K). The bounded implementation qualifies a surviving hypothesis only if every observed coordinate has a prediction, and both causal and root verdicts are true. A unique-root disposition requires one qualified survivor, no other survivor and supplied coverage true. Multiple qualified survivors yield PLURAL; missing evidence yields OPEN. A fully rejected complete finite rival set yields NO_SUPPORTED_ROOT_IN_FRAME, not a universal negative.

## 6. Mathematical justification

Contradiction elimination is sound relative to correct deterministic predictions and evidence. A missing prediction does not falsify a hypothesis. Observational agreement alone does not establish causal attribution; verdicts from intervention/counterfactual evidence and an explicit root criterion are independent inputs. The implementation cannot certify those inputs' truth. Post-repair disconfirmation changes the evidence frame and requires recomputation.

## 7. Algorithms and complexity

Freeze frame and evidence, compare each hypothesis against each admitted observation, separate mismatches and missing predictions, then classify causal and root-criterion evidence. For n hypotheses and m observations, expected O(nm) mapping lookups/equality comparisons and O(nm) worst-case output evidence storage. Hypothesis generation and causal inference costs are separate.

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

## 13. Sources and provenance

Legacy [Diagnosis/Root Cause CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/root-cause_CTIR_001_2026-09-26.json) (blob e5e5f2adc5e6c54f9b83f78f131d266abca56744) defines survival, causation and root selection separately, explicit contrast and model uncertainty. The finite deterministic evidence gate is a new specialization. Source retirement and full research recovery remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).
