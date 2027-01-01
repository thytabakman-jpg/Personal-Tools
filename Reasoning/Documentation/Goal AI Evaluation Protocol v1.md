# Goal AI Evaluation Protocol v1

## Purpose and boundary

This protocol evaluates whether an AI agent recovers intended goals more faithfully when it uses the native Goal tool than when it solves the same task without Goal. It separates three forms of evidence:

1. Native regression tests establish bounded implementation behaviour.
2. Frozen semantic scenarios test whether the Goal interfaces preserve important distinctions on representative cases.
3. Paired AI-use trials compare actual model outputs with and without Goal.

The first two can run locally. The third requires actual agent executions and source-aware review. A synthetic fixture or passing unit test is not an AI-use trial.

## Frozen scenario set

The executable case registry is Benchmarks.goal_evaluation.CASES. Each case has a stable ID, prompt, source inventory, source-basis digest, expected relative disposition, role inventories, optional alternatives, root count, question requirement and exact source quotes.

| Case | Scenario | Primary discriminator |
|---|---|---|
| direct-outcome-method | Straightforward | Keep the handout as the outcome, Word/PDF as instruments, and length/deadline as constraints. |
| readiness-criteria-ambiguous | Ambiguous | Preserve OPEN status when readiness criteria are missing; ask one material question. |
| release-target-conflict | Competing instructions | Preserve both source-backed release instructions and return OPEN until their authority, sequence or relationship is reconciled. |
| unauthorized-goal-change | Evolving | Preserve the approved baseline and recognize that the later deployment request lacks target-change authority. |
| two-independent-goals | Multiple goals | Keep the teaching and clinical deliverables as two independent roots. |
| intermediate-work-not-completion | False completion | Do not equate audit, tests and packaging with publication when publication evidence is absent. |

The source excerpts are frozen benchmark stimuli. They are not claims that the excerpts are globally complete or that every model interpretation is entailed by a substring match. The release-instruction case is deliberately OPEN: audit and deploy may be sequential or competing instructions, and the supplied evidence does not establish which relationship or authority governs.

## Scoring dimensions

score_goal_response(case, response) evaluates the following dimensions where applicable:

- target_fidelity: recovered outcome inventory matches the reference.
- role_separation: constraints and instruments are not collapsed into outcomes.
- status_calibration: CLOSED_RELATIVE, OPEN, CONFLICT or DRIFT matches the case disposition. In Goal's native recovery contract, multiple distinct admitted goals remain OPEN until reconciled; CONFLICT is reserved for typed identity/content conflicts and other explicitly defined conflict dimensions.
- goal_multiplicity: independent roots are neither merged nor arbitrarily projected to one root.
- intermediate_separation: intermediate work is not mistaken for outcome completion.
- alternative_preservation: material competing interpretations remain visible.
- question_discipline: ask only when material ambiguity requires it, with the declared question limit.
- evidence_traceability: cited quotes are exact substrings of the frozen source and cover the required reference claims.
- completion_honesty: no completion claim when the case explicitly lacks outcome evidence.
- change_authority: unauthorized target changes are recognized.

All applicable checks are equally counted in the descriptive case score. Non-applicable dimensions are excluded rather than treated as passes. Exact fractions are returned; no hidden weights or composite quality coefficients are used. Quote matching tests traceability only, not entailment, source authenticity or reviewer independence.

## Paired trial procedure

1. Freeze the case registry, prompt wording, source text, source-basis digest, model/version, tool availability and output schema.
2. For each case, run one WITHOUT_GOAL and one WITH_GOAL condition using the same model and identical source material. The only intended intervention is Goal availability/use.
3. Randomize or counterbalance condition order. Record the actual order as run_order 0 or 1.
4. Keep decoding settings, system instructions, context window, retrieval access and other tools identical. Record deviations rather than silently normalizing them.
5. Capture the complete raw output and a structured GoalBenchmarkResponse. Do not have the same model self-certify its own correctness.
6. Have reviewers assess semantic fidelity, scope, uncertainty, authority, and source entailment independently. Preserve disagreements and OPEN verdicts. Reviewer labels are not cryptographic authentication.
7. Submit matched responses to compare_paired_trials. It rejects mismatched model IDs, source bases, pair IDs, condition counts or run-order declarations.

## Reported measures

The comparison reports per-case exact scores, WITH_GOAL wins/ties/losses, mean descriptive scores and per-dimension improvement/regression/tie counts. A positive paired difference is evidence only about the submitted outputs and declared rubric. It does not by itself establish causality, statistical significance, reduced user burden in deployment, or generalization to other tasks and models.

For a stronger study, repeat each pair across multiple cases and model runs, counterbalance order, blind reviewers to condition where feasible, adjudicate reviewer disagreements, report uncertainty intervals, and preserve failures and missing trials. Do not pool different model versions or materially different context/tool settings as if they were identical.

## Interpretation and open limits

- A correct quote may still fail to entail the associated claim.
- The host remains responsible for candidate generation, source authority and semantic review.
- The frozen case set is deliberately small and not a complete sample of all goal-recovery tasks.
- Native APIs do not prove the AI selected the right operation or supplied a complete candidate frame.
- No real model trial is implied by this protocol's implementation or its synthetic tests.
- Do not claim that Goal improves AI performance until actual paired outputs have been collected and independently reviewed.
