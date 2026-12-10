# Repair Specification

## Practical orientation

**Question:** Which proposed change demonstrably repairs a defect without losing protections?

**Example:** Fixing a missing term while removing a required qualification is a regression if the qualification is protected. An exact patch must apply to the admitted base.

**Native starting points:** `Tools.repair.run_repair`, `Tools.repair.make_text_patch`, `Tools.repair.rehydrate_text_patch`, `Tools.repair.compare_generators`.

**Inputs:** Baseline, candidate texts or generators, executed predicates and explicit protections.

**Interpretation boundary:** VERIFIED_GAIN_IN_FRAME concerns the supplied checks. A generated patch is not deployment.

**Transfer exercise:** If a candidate passes one check but another remains unknown, what can you actually claim?

**Related tools:** Architect localizes structural responsibility; Verify tests outcome evidence; Currentness binds revisions. These are optional routes, not required invocations.


Version: 1.5 | Status: bounded executable bootstrap; broader recovery, semantic synthesis and qualification OPEN.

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
A tool for identifying and correcting defects relative to an object's purpose and protected obligations, with independent verification of repairs.

### 1.2 Purpose and problem
A document or other representation can contain structural, semantic, mathematical, evidentiary and functional defects even after consolidation.

### 1.3 Governing goal and goal type
For bearer X (admitted target), target T (corrected protected behaviour), interpretation I (declared governing contract and evidence), and satisfaction relation Sigma, produce a verified repair or accurately scoped unresolved disposition. Standing function is distinct from an invocation or capability-development goal.

### 1.4 User and task goal alignment
Freeze the actual purpose and requested scope before finding defects; do not optimize a surrogate target.

### 1.5 Roles and responsibilities
Own defect localization, repair-candidate evaluation, protection accounting and verification routing. Evidence suppliers and mutation authority remain separate.

### 1.6 Scope and applicability
Initially documents and formal reasoning objects with declared obligations, evidence and representations; later domains need typed contracts.

### 1.7 Non-goals and ownership boundaries
No fabricated defect, causality, evidence, tool execution or global correctness from bounded tests. Consolidation owns redundancy and synthesis; Repair owns defect correction, not arbitrary rewriting.

## 2. Success and governing conditions

### 2.1 Success criteria
A proposed change resolves a verified defect on its declared basis and preserves every applicable protected requirement.

### 2.2 Completion and reopening criteria
Verify applicable defect obligations and dependent effects; keep unresolved defects explicit. Changed basis or failed regression reopens the affected scope.

### 2.3 Constraints
Preserve meaning, distinct evidence, qualifications, logical relationships, ownership and scope except where correction is justified and authorized.

### 2.4 Invariants and protected capabilities
Keep defect evidence, candidate mapping, validation and unresolved status distinguishable. A successful tool call is not semantic repair proof.

### 2.5 Optimization objectives
Prefer minimal sufficient repairs with demonstrable benefit; compare rival repairs without arbitrary tradeoffs.

### 2.6 Authority and gates
Admit candidate edits only with applicable evidence and authorized mutation. Blocked independent checks do not license dependent repair claims.

## 3. Inputs, outputs and state

Input: frozen object and identity, governing requirements, protected observations, evidence, scope, admissible transformations, dependencies and authorization. Output: localized defect set, competing explanations where relevant, proposed and accepted repairs, verification witnesses, regressions, OPEN/BLOCKED reasons and reopen conditions. State retains negative evidence and tested candidates.

## 4. Mathematical foundations

Let X be the target representation and R the declared requirements. For each r∈R define an evidence-relative tri-state evaluation E_K(X,r) in {PASS, FAIL, OPEN}. A defect is a supported FAIL, not absence of evidence alone. Distinguish semantic defects, invalid inference, scope and attribution failures, mathematical type/domain/prerequisite errors, structural/ownership defects and broken functional relationships. Diagnosis and causal attribution differ from observed repair efficacy.

## 5. Mathematical model

Let A_K(X) be admissible candidate transformations f. A protected repair candidate Y=f(X) must pass admission and evidence requirements. For selected defect set D, require verified resolution for the claimed d∈D and preservation of every protected requirement not authorized for change. Compare the before/after protected observations under their declared equivalence. Accept strict verified gain without material regression; keep unknown effects OPEN. Defect and regression evaluation are claim-relative, not global truth predicates. A proposed minimality test compares admissible proper reductions of a repair; incompletely explored alternatives preclude global minimality claims.

<a id="task-relative-unsafe-merge-repair"></a>

### Conditional repair of an unsafe identification

For a represented compression q on admitted X and a frozen protected equivalence ~_H, distinguish a coverage gap (no admitted meaning), ambiguity (admitted meanings split across protected classes) and an unsafe merge (q identifies two protected-distinct inputs). Only the last is directly a compression defect; do not infer the others from it. For the unsafe-merge case, the [shared task-relative mathematics](https://github.com/thytabakman-jpg/Reaserch/blob/677400157c45d4699b2654f2bda3c01720b4deab/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/TASK_RELATIVE_SEMANTIC_DETERMINACY_AND_COMPRESSION_SAFETY.md#6-safe-repair-and-restriction-boundary) gives E′ = ker(q) ∩ ~_H: the coarsest safe equivalence refinement of ker(q) among unrestricted equivalences, idempotent under the same frozen job. It need not be realized by permitted categories, features, vocabulary or budgets. For a finite admitted feature family, each formerly unsafe pair must be separated by at least one selected feature; the resulting hitting-set condition is a feasibility test for that setup, not a universal optimal repair algorithm. Retain incomparable feasible alternatives or OPEN when the restricted representation cannot be qualified. Verify endpoint safety and all other protected obligations after repair. [Consolidate's application](Consolidate%20Specification.md#task-relative-compression-safety) owns compression evaluation; the shared source owns the general mathematical proof. Native discovery, restricted optimization and application semantics remain OPEN.

## 6. Mathematical justification

A verified local correction does not prove global consistency: downstream obligations can fail despite local success. Distinguish missing witness from falsity, necessary from sufficient conditions, and changed wording from a changed proposition. A preserved proof structure does not validate premises. If a required protected predicate is unknown on either state, no claim of verified preservation follows merely from equality of status tags. Derive stronger sufficient conditions and challenge them with counterexamples during research.

## 7. Algorithms and complexity

Freeze scope, decompose claims, identify load-bearing terms, detect equivocation and type errors, inspect quantifiers, modality, domains, referents, assumptions, inference, source support, temporal and historical status. Localize supported defects, compare alternatives and test consequences. Reevaluate affected obligations after each accepted repair. Exact structural checks may be computable; semantic judgments require a declared provider or independently justified decision procedure. Complexity depends on obligations, candidate generation and dependency closure.

**Exact delta candidate.** For text with admitted edits, write the source as unchanged runs alternating with old text spans. Copy each unchanged run exactly, replacing only the selected spans. Each edit starts at a zero-based Unicode code-point offset and declares the exact old and new text; either one may be empty, but not both equal. Separate neighbouring edits by at least one unchanged code point, or express a touching group as one edit. With exact UTF-8 snapshot digests and exact old-span checks, the candidate can be reconstructed from the admitted base. Swapping the old and new spans at their target offsets reconstructs the base, because the unchanged runs occur in the same order. Exact rehydration says nothing about a protected claim's semantics, authority, or independence of its evidence. Sorting the edits is O(m log m); copying and hashing are linear in the admitted text and edit material.

<a id="recovered-constrained-repair-production"></a>

### Recovered constrained repair production

When repairing an accepted baseline rather than creating a new artifact, retain the distinction between baseline, supported defect set, representation-sensitive dependency closure, preservation ledger, delta specification, constrained patch, non-regression assessment, independent quality assurance and validation. These are evidence obligations, not a compulsory sequence of named tools. Reopen impacted obligations when the actual change exposes an additional dependency. The existing exact-text delta operation supports only the bounded patch/reconstruction portion; semantic preservation, dependency coverage and independent validation require separate evidence.

Recovery provenance: [transfer-025](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-025); historical candidate map, not evidence that the full pipeline is implemented.

## 8. Execution architecture

Candidate cycle: admit and freeze; preflight; gather evidence; select applicable analyses; propose repair; verify candidate independently; implement authorized change; verify published result and reopen on regression. Preserve the predecessor Repair protocol's prerequisite and blocker distinctions without importing its configured controller or pretending host analysis is native execution. Stop only relative to declared coverage and protected obligations.

## 9. Composition, dependencies and responsibility boundaries

Goal clarifies target; Architect examines structure; Show Me The Math exposes formal obligations; PD may supply logical audit when separately developed; Root Cause supplies causal discrimination when relevant; Raise the Ceiling compares improvement candidates; Consolidate removes redundant representations when required. No mandatory runtime imports or fixed tool chain are admitted yet. Core ownership requires demonstrated commonality.

### Collective ownership and optional composition

Own correction of an evidenced defect relative to protected behaviour; evaluating a local repair candidate is part of that job. A defect, cause, candidate or predicate may be supplied by the user, host or any admissible provider. Do not equate local correction with global improvement, causal identification, architectural redesign or redundancy synthesis. No named tool is a required preparatory stage. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

Standard-library Python 3.10+; [Tools/repair.py](../../Tools/repair.py) exposes `run_repair(original, candidates, requirements, protections=())`. The host supplies immutable text, named replacement candidates, deterministic predicate functions returning True, False or None, and protected predicate IDs. Evaluate every declared predicate on each state; exceptions become BLOCKED. Defects are baseline FAILs. A candidate is a verified gain in the declared predicate frame only if it resolves at least one baseline FAIL, no baseline PASS becomes FAIL, every protected predicate passes before and after, and no required result is OPEN or BLOCKED. Retain all such candidates, including partial repairs with remaining nonprotected defects; return the evidence and do not mutate the source. Predicate correctness, independence, complete obligation discovery, semantic generation and global minimality remain OPEN. Evaluation cost is the sum of predicate costs across the baseline and supplied candidates.

`make_text_patch` records the exact before/after SHA-256 text digests and sorted `TextEdit` records, without embedding the complete candidate. `rehydrate_text_patch` requires the complete supplied base to match, checks the source spans and candidate digest, then returns the candidate and inverse patch. Stale base or malformed, overlapping or ambiguous edits do not produce a candidate. This is the bounded delta/production portion of repair, not a replacement for separately establishing defects, revisiting affected dependencies and running non-regression checks. Submit a reconstructed candidate to the existing predicate evaluator or another appropriate verification contract; publication and mutation remain separate.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Repair/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_unknown_and_exception` | OPEN — Unknown and failing predicates are handled; trusted predicate validity remains open. |
| Repair/I02 | [§5](#5-mathematical-model) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_gain_and_regression` | OPEN — Correction and regression are distinguished; broader semantic defect identification remains open. |
| Repair/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_partial_gain_and_prior_protection_failure` | OPEN — Partial improvement cannot erase failed prior protection; host evidence handoff remains open. |
| Repair/I04 | [§11](#11-verification-and-evidence) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_every_two_predicate_before_after_and_protection_case` | OPEN — Finite predicate oracle; comprehensive real-world defect coverage remains open. |
| Repair/T01 | [§7](#7-algorithms-and-complexity) | `Tools/repair.py`: `make_text_patch, rehydrate_text_patch` | `Tests/test_repair.py`: `test_stale_and_wrong_snapshots_and_spans_are_rejected` | OPEN — Snapshot-bound edit admission is tested; arbitrary transformation generation remains open. |
| Repair/T02 | [§5](#5-mathematical-model) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_exact_patch_still_requires_nonregression` | OPEN — Exact text edit does not license semantic regression; semantic preservation remains open. |
| Repair/T03 | [§2](#2-success-and-governing-conditions) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_gain_and_regression`, `test_no_defect_and_invalid_protection` | OPEN — Bounded gain and no-defect rejection tested; acceptance across domain-specific effects remains open. |
| Repair/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/repair.py`: `make_text_patch, rehydrate_text_patch` | `Tests/test_repair.py`: `test_unicode_insert_delete_and_inverse` | OPEN — Exact inverse patch witnessed; external execution authority and semantic reversibility remain open. |
| Repair/V01 | [§3](#3-inputs-outputs-and-state) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_unknown_and_exception` | OPEN — Missing predicate results do not certify repair; independent evidence-provider qualification remains open. |
| Repair/V02 | [§11](#11-verification-and-evidence) | `Tools/repair.py`: `make_text_patch, rehydrate_text_patch` | `Tests/test_repair.py`: `test_round_trips_match_descending_splice_reference` | OPEN — Independent splice reference checks exact round trips; semantic falsification coverage remains open. |
| Repair/V03 | [§2](#2-success-and-governing-conditions) | `Tools/repair.py`: `run_repair` | `Tests/test_repair.py`: `test_partial_gain_and_prior_protection_failure` | OPEN — Partial gain distinguished from acceptance; complete defect inventory remains open. |
| Repair/V04 | [§5](#5-mathematical-model) | `Tools/repair.py`: `rehydrate_text_patch` | `Tests/test_repair.py`: `test_stale_and_wrong_snapshots_and_spans_are_rejected` | OPEN — Stale snapshot rejected; conflicting semantic witnesses still require review. |
| Repair/F-quotient | [§5](#task-relative-unsafe-merge-repair) | OPEN — restricted repair candidate not implemented | OPEN — domain and feasible-feature witnesses | OPEN — unrestricted theorem conditional; native and domain qualification remain open. |

## 11. Verification and evidence

**Bounded execution receipt (CPython 3.13.5).** Four focused tests and cross-tool execution passed: the intentionally damaged reference inventory is restored, a candidate losing protected rows is rejected, and results feed the ceiling and integrity evaluations. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt. Patch tests cover Unicode, insertion/deletion, stale snapshots and malformed target evidence; an independent right-to-left splice reference checks the forward result and inverse round trip.

Four focused tests in [Tests/test_repair.py](../../Tests/test_repair.py) passed on the exact bounded implementation in ordinary Python: gain versus regression, unknown/exception, no defect and invalid protection, partial gain and prior protection failure. Full qualification is OPEN. Test distinct claims versus equivocation; invalid mathematical prerequisites; unsupported assertion; missing evidence versus contradiction; a fix with downstream regression; contradictory evidence; incomplete verification; authorized scope; preservation of provenance; an idempotent no-defect case. Evaluate realistic documents and independent witnesses before qualification.

### Predicate-frame acceptance theorem and finite qualification

When every declared requirement has a determinate Boolean verdict on both states, let P_X and P_Y be the sets of requirements passing before and after, and H the protected IDs. The native gain gate is equivalent to P_X being a proper subset of P_Y and H being a subset of P_X. The strict subset requires a resolved prior defect and excludes every regression; H then also remains a subset of P_Y. Unknown or blocked verdicts cannot license gain. Compared the actual candidate evaluator against this independent set-inclusion oracle for two predicates, four execution states per coordinate (true, false, unknown, exception), both before and after, and all protected subsets: 4^4 × 2^2 = 1,024 cases, all agreed. This does not certify predicate selection or their semantic truth.

## 12. Limitations, alternatives and open questions

OPEN: complete recovery and synthesis of predecessor research, formal semantic defect classification, proof and provider interfaces, candidate generation, independence of verification, coverage and termination, and supported performance. Existing predecessor protocols are evidence, not an assertion that every required operation is currently formalized.

## 13. Sources and provenance

- [Repair Prompt](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/Repair%20Prompt.md): stages S01–S08, semantic preflight, tool admission, per-defect repair and independent verification.
- [Compile Prompt](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/Compile%20Prompt.md): bounded decomposition, comparison, dependency and preservation capabilities relevant to some repair tasks.
- [Consolidate Specification](Consolidate%20Specification.md), [documentation standard](../Tool%20Documentation%20Standard.md).


### Protection inventory admission

The protection inventory is an explicit iterable of nonblank requirement-ID strings. Scalar text and bytes, noniterable inputs and invalid members are rejected as INVALID_PROTECTIONS before predicate evaluation; valid but unknown IDs remain UNKNOWN_PROTECTION. Empty valid collections are permitted. `test_protection_ids_reject_scalar_bytes_and_invalid_members` exercises malformed inputs, including empty bytes that previously could silently mean no protections. This does not certify the adequacy of host-supplied requirements.


## Bounded load-bearing terminology audit

See [Tool continuity and terminology](../Tool%20Continuity.md). `audit_load_bearing_terms` inventories declared lexical spans and identifies host-annotated sense shifts within an inference chain. It is read-only, preserves evidence identities and does not certify semantic load-bearing status or equivocation without contextual review.
