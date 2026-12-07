# Prose Specification

Version: 1.2 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Evaluate reader-facing prose against explicit frozen constraints without silent rewriting. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Text, forbidden substrings, ordered anchors and attributed statuses for meaning, earned claim strength and no inflation; pass, fail or open with violations.

Forbidden substrings and ordered anchors are explicit collections of nonempty strings, not scalar strings or bytes. An attributed semantic-evidence row identifies a known string gate, a string PASS/FAIL/OPEN status, and a nonblank source. Reject malformed inventories and unhashable/nontext gate or status fields with ValueError before returning a disposition; do not reinterpret a whole phrase as character-level constraints. This is an input-admission rule, not semantic authentication. [Qualified implementation](https://github.com/thytabakman-jpg/Personal-Tools/commit/15673fde9bab50de619eec75b261dfa6be53e9e7) passed 243 valid-frame equivalence cases, six malformed-input cases and the 258-test regression suite ([receipt](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47707955948)).

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Check forbidden casefolded substrings and sequential exact anchor occurrences. Any lexical violation or FAIL gate fails. Otherwise PASS for each semantic gate with no OPEN gives relative acceptance; missing or unresolved gates remain OPEN.


### 5.1 Communication model (proposed extension; native realization OPEN)

Keep Prose's governing job as assessment of concrete reader-facing text against a frozen contract. Generation, rewriting, factual adjudication and inferred author preferences are outside its authority. The following is an admitted research direction, not a claim that the present native function realizes it.

Freeze a contract C = (M, I, A, K, V, G, H): intended semantic commitments M, pragmatic intentions I (including speech act and intended implications), audience A, audience-context assumptions K, versioned authorial profile V, communication goal G, and hard constraints H. Explicitly distinguish required, optional and prohibited commitments; preserve qualifications, modality, scope, attribution and uncertainty. Encode text T = E(M,I,A,K,V,G); a reader or declared assessment provider reconstructs (M_hat,I_hat) = D(T,K). E and D are conceptual mappings, not executable or deterministic claims about human minds. Unknown audience or intent remains OPEN.

For a finite declared set of required items R with positive weights w_r fixed before comparing candidates, let x_r(T) in {0,1,?} denote missing/incorrect, correctly recovered, or unassessed, respectively. W = sum(w_r). Define coverage bounds when W > 0:

- lower(T) = sum(w_r for x_r = 1)/W
- upper(T) = sum(w_r for x_r in {1,?})/W
- loss interval = [1 - upper(T), 1 - lower(T)].

An empty inventory is not perfect coverage: report NOT_APPLICABLE only if explicitly justified, otherwise OPEN. Separately inventory unsupported additions, contradicted commitments, pragmatic distortions and strengthened claims; a high coverage result cannot cancel these. Evaluate intent using a separately declared inventory, not the semantic count as proxy. Weights express declared importance, not empirical reader probabilities. All load-bearing commitments and three existing semantic gates remain hard protections. A semantic witness must identify the candidate, contract, assessor, affected item/span, disposition, rationale and source; retain contrary and missing evidence. Host-supplied evidence is not independently authenticated by arithmetic.

### 5.2 Communication comparison

For candidates satisfying H and every mandatory evidence gate, compare a common-frame objective vector (semantic coverage, pragmatic coverage, goal completion, audience fit, voice fidelity, negative processing effort). The last four require declared operational measures or evidence-based ordinal relations; do not fabricate normalized numbers or equate lexical length with cognitive effort. Pareto dominance: T1 dominates T2 iff T1 is at least as good on each comparable objective and strictly better on at least one. Require the same contract, criteria, measurement scales and admitted evidence for both. For interval-valued coverage a conservative sufficient comparison is lower(T1) >= upper(T2); otherwise retain uncertainty unless same-evidence coupling establishes a valid relation. A missing, disputed or incommensurable dimension prevents an unqualified dominance claim. Return DOMINATES, DOMINATED, EQUIVALENT_ON_DECLARED_CRITERIA, TRADE_OFF or OPEN with witnesses; do not silently select between trade-offs. A failed hard gate is ineligible; an unresolved hard gate is OPEN. No universal scalar utility or fixed dimension weights are licensed.

Relevance Theory motivates maximizing useful cognitive effects while reducing processing effort, but explicitly supplies no absolute measure of either. Gricean pragmatics motivates relevance, adequacy, clarity, evidence and context-dependent implicature; these can conflict. Construction-integration motivates checking whether a reader can reconstruct the intended connected meaning. These are theoretical motivations, not empirical validation of the proposed finite model.

### 5.3 Authorial and historical profiles

Separate general assessment from author-specific rules. A profile is a versioned set of declared requirements, preferences, context-specific exceptions and provenance; never infer an author's intent from surface statistics alone. A provisional personal profile may express affirmative-first ordering, plain but precise language, coherent logical progression, terminological consistency, Canadian spelling and context-appropriate question placement. Keep explicit instructions separate from observed stylistic tendencies; do not treat conversational speech disfluency as a written-style requirement. Do not force affirmative wording when negation carries meaning; never apply manuscript conventions to every genre. Personal samples and private conversation content remain outside public tool documentation unless separately authorized.

Historical recovery inventory: affirmative-first (with load-bearing negation exceptions), first-mention person dates, numeric-year date conventions, ordered anchors, question termination, Jewish lexical forms, reader load, plain language, named profiles and retained evidence. Preserve each historical contract and exception rather than equating approximate regular expressions with semantic certification. The current runtime realizes only its existing declared lexical and semantic checks. The predecessor is evidence, not permission to copy or substitute all rules without verification.

### 5.4 Focused implementation and verification boundary

First recover protected profile functionality through an independent optional contract adapter while keeping assess(text, forbidden=..., ordered=..., semantic_evidence=...) compatible. Then implement exact coverage intervals and conservative finite-vector comparisons using supplied evidence; no mandatory controller, external model, GPU or new shared Core abstraction. Test all-observed, all-unknown, empty inventory, invalid weights, duplicate identities, contradictory evidence, failed protection despite high coverage, incomparable objectives, ties, strict dominance, trade-offs, and unknown dimensions. Compare authentic author-approved examples within genre against paired reader paraphrases, intention recognition and effort observations before claiming empirical voice or cognitive-load validity. Readability measures are diagnostics only. Larger corpus feature extraction may use ordinary Python or separately authorized local computation; human/semantic review remains necessary.

Research sources: [Gricean pragmatics](https://plato.stanford.edu/entries/pragmatics/); [Wilson and Sperber (2004), Relevance Theory](https://www.dan.sperber.fr/?p=93); [Kintsch (2005), comprehension and construction-integration](https://doi.org/10.1080/0163853X.2005.9651676). Historical policy and constraints: [Take-5 Prose](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py) and [profile definitions](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose_profiles.py). Source recovery, implementation and empirical validation remain OPEN.


## 6. Mathematical justification
Substring and ordered occurrence tests establish only the supplied literal constraints. Semantic satisfaction comes from admitted evidence, not lexical tests.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
No rewriting, fact checking, semantic extraction, historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/prose.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Prose/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_open`, `test_pass` | OPEN — Declared semantic witness gates and missing evidence are distinguished; evidence authenticity and independent reader assessment remain open. |
| Prose/I02 | [§5](#5-mathematical-model) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_forbidden`, `test_order` | OPEN — Forbidden strings and ordered anchors are checked; semantic meaning and reader-load judgments remain supplied. |
| Prose/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_open` | OPEN — Unprovided meaning, claim-strength and inflation gates remain open; explicit provider handoff and retained attribution need review. |
| Prose/I04 | [§11](#11-verification-and-evidence) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_order`, `test_forbidden`, `test_open` | OPEN — Finite negative constraint tests executed; general semantic, reader-facing and historical profile coverage remains open. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_prose.py): 4 passed in the 136-test ordinary Python suite. Coverage: missing semantic evidence, forbidden span, anchor order, all gates. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No rewriting, fact checking, semantic extraction, historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.
