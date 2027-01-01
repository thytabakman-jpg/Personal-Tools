# Prose Specification

## Practical orientation

**Question:** Does the writing communicate the intended meaning and claim strength?

**Example:** A forbidden-term check can pass while the text still overstates the evidence. A lexical match is only a candidate for semantic review.

**Native starting points:** `Tools.prose.assess`, `Tools.prose.coverage`, `Tools.prose.audit_load_bearing_words`, `Tools.prose.audit_sense_links`.

**Inputs:** Text, explicit checks, versioned profiles and attributed semantic evidence.

**Interpretation boundary:** PASS_RELATIVE covers supplied checks, not independent truth; lexical discoveries are not meaning verdicts.

**Transfer exercise:** How could you improve readability while retaining an uncertain claim's uncertainty?

**Related tools:** Pedagogy evaluates the broader instructional experience; Verify checks independent claims. These are optional routes, not required invocations.


Version: 1.7 | Status: bounded native development; semantic qualification OPEN.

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


### 5.1 Communication model (bounded numerical realization; semantic qualification OPEN)

Keep Prose's governing job as assessment of concrete reader-facing text against a frozen contract. Generation, rewriting, factual adjudication and inferred author preferences are outside its authority. The following is a research direction with bounded numerical realization in the separate functions described in §10; semantic and empirical qualification remains OPEN.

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

Historical recovery inventory: affirmative-first (with load-bearing negation exceptions), first-mention person dates, numeric-year date conventions, ordered anchors, question termination, Jewish lexical forms, reader load, plain language, named profiles and retained evidence. Preserve each historical contract and exception rather than equating approximate regular expressions with semantic certification. The original assess interface retains its existing declared lexical and semantic checks; profile_checks additionally provides limited opt-in diagnostics for three historical rules, not full predecessor parity. The predecessor is evidence, not permission to copy or substitute all rules without verification.

### 5.4 Focused implementation and verification boundary

First recover protected profile functionality through an independent optional contract adapter while keeping assess(text, forbidden=..., ordered=..., semantic_evidence=...) compatible. Then implement exact coverage intervals and conservative finite-vector comparisons using supplied evidence; no mandatory controller, external model, GPU or new shared Core abstraction. Test all-observed, all-unknown, empty inventory, invalid weights, duplicate identities, contradictory evidence, failed protection despite high coverage, incomparable objectives, ties, strict dominance, trade-offs, and unknown dimensions. Compare authentic author-approved examples within genre against paired reader paraphrases, intention recognition and effort observations before claiming empirical voice or cognitive-load validity. Readability measures are diagnostics only. Larger corpus feature extraction may use ordinary Python or separately authorized local computation; human/semantic review remains necessary.

Research sources: [Gricean pragmatics](https://plato.stanford.edu/entries/pragmatics/); [Wilson and Sperber (2004), Relevance Theory](https://www.dan.sperber.fr/?p=93); [Kintsch (2005), comprehension and construction-integration](https://doi.org/10.1080/0163853X.2005.9651676). Historical policy and constraints: [Take-5 Prose](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py) and [profile definitions](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose_profiles.py). Source recovery, implementation and empirical validation remain OPEN.



### 5.5 Provisional authorial voice profile

The user-specific profile is a declared, genre-conditioned communication contract, not an authorship detector or a statistical imitation model. It separates explicit preferences from observed tendencies and preserves their different evidential status.

**Academic profile — explicit preferences:** lead with the substantive claim and place necessary qualifications after it; avoid formulaic negative-first contrasts while retaining logically necessary negation; develop a central question or conceptual tension rather than mechanically reciting assignment prompts, while satisfying every actual assignment requirement; vary sentence lengths and maintain connected idea progression; use direct, clear, accessible and intellectually precise language; use Canadian English spelling; avoid unnecessary colons and em/en dashes; keep claims proportionate to evidence and distinguish findings, inferences, hypotheses and unresolved questions; include analogies only when they advance the central argument; use first-person positioning when the task calls for a personal view.

**Academic profile — observed tendencies:** interrogate definitions and assumptions; develop arguments through distinctions, implications, examples and counterexamples; use questions to open or advance reasoning; prefer a clear intellectual angle; occasionally use dry irony or self-aware humour where appropriate. These are provisional qualitative observations, not universal requirements.

**Conversational profile:** preserve natural, direct and responsive language, questions, contractions, intentional emphasis, humour and self-correction when they carry meaning. Do not transfer speech disfluencies into edited academic prose.

**Email profile:** courteous, direct and natural; state the request clearly; retain warmth without unnecessary formality or padding; use Canadian English spelling.

**Evidence provenance:** profile development uses user-authored dictated/transcribed philosophical, academic and reflective passages from 2024–2026, one user-authored professional email sample, and explicit corrections to assistant drafts. Dictated samples inform conceptual movement and conversational tendencies only. Speech fillers, false starts, transcription errors and repetitions are excluded as evidence of written academic style. Assistant-generated prose is excluded unless the user explicitly approved that exact wording as representative. Peer posts, quoted passages, source text and other people's writing are excluded. Raw personal samples are not copied into the repository. The available composed academic sample base is too small for statistical stylometry, so the profile remains PROVISIONAL.

**Assessment separation:** `voice_profile(genre)` returns the versioned profile (profile version 1.1); `voice_diagnostics(text, genre=...)` returns descriptive indicators and candidate-bound review spans; `assess_voice(text, genre=..., semantic_evidence=...)` applies attributed semantic review. Diagnostics include approximate sentence/paragraph lengths, first-person and question counts, connective markers, colon/dash occurrences, negative-first patterns and possible American spellings. These are review signals, not automatic violations or a similarity score. Sentence segmentation and spelling candidates are approximate and context-sensitive.

Voice evidence gates are `voice_fidelity`, `idea_progression`, `register_fit`, `claim_precision` and `audience_fit`. Each evidence row binds a PASS/FAIL/OPEN disposition and nonblank source to the exact candidate SHA-256 and profile version. PASS_RELATIVE requires PASS evidence for all five gates and no OPEN evidence. Evidence authenticity and semantic correctness remain the responsibility of the supplying reviewer. A changed candidate or profile version invalidates the prior evidence binding. No function silently rewrites text or infers authorship.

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
| Prose/I05 | [§5.5](#55-provisional-authorial-voice-profile) | `Tools/prose.py`: `voice_profile` | `Tests/test_prose.py`: `test_genre_profiles_and_sample_provenance` | OPEN — Genre-specific explicit preferences and sample exclusions are declared; the profile is provisional and composed academic samples remain insufficient for empirical qualification. |
| Prose/I06 | [§5.5](#55-provisional-authorial-voice-profile) | `Tools/prose.py`: `voice_diagnostics` | `Tests/test_prose.py`: `test_diagnostics_are_descriptive_not_a_similarity_score`, `test_contextual_review_signals_and_canadian_spelling` | OPEN — Candidate-bound descriptive measures and contextual review flags are tested; segmentation, spelling and stylistic relevance remain approximate and require human review. |
| Prose/I07 | [§5.5](#55-provisional-authorial-voice-profile) | `Tools/prose.py`: `assess_voice` | `Tests/test_prose.py`: `test_voice_assessment_requires_complete_candidate_bound_evidence`, `test_voice_assessment_fails_on_a_failed_gate`, `test_stale_or_malformed_voice_evidence_is_rejected` | OPEN — Five evidence gates and exact candidate/profile binding are tested; assessor authenticity, semantic correctness and empirical voice fidelity remain unverified. |

### Bounded communication and author-voice implementation (v1.5)

- `coverage(items)`: iterable of unique nonblank item IDs, positive exact int or Fraction weights (not bool or float), and CORRECT/INCORRECT/OPEN states. Returns exact Fraction coverage/loss intervals and original items; empty inventory remains OPEN. No inferred reader state, item authenticity or mandatory-gate certification.
- `compare(left, right, *, left_status, right_status, criteria)`: explicit common ordered criterion inventory; each mapping contains exact rational closed intervals in a caller-defined higher-is-better scale or None. Caller establishes comparable frame and admitted evidence. FAIL is INELIGIBLE; OPEN is unresolved. Conservative strict dominance, equality of point intervals, trade-off and unresolved overlapping intervals are distinguished, with per-criterion relations. A touching interval yields only a weak relation; at least one independently strict relation is necessary for dominance. Retain attribution and assess candidate identity outside this numerical function; a caller-supplied PASS_RELATIVE is not independently authenticated.
- `profile_checks(text, *, rules, allowed_negative_spans=())`: optional bounded diagnostics for AFFIRMATIVE_FIRST, NUMERIC_YEAR_DATES_ONLY and QUESTION_TERMINATES_PARAGRAPH. PLAIN_LANGUAGE and READER_LOAD remain OPEN; no semantic PASS is returned. First-sentence negation with a preceding affirmative-predicate check is a heuristic, not proof of negative-first ordering; exact supplied exception spans must contain the flagged negation. Semantic exception adequacy remains reviewable. Paragraph/question/date recognition is surface-based; quotations, punctuation and formatting may require independent interpretation. Historical person dates, Jewish lexicon and named-profile adapter remain OPEN. The existing assess signature and result shape are unchanged.
- `voice_profile(genre)`: returns the provisional academic, conversational or email profile with explicit preferences, observed tendencies, sample provenance and exclusions. The profile contains no raw personal samples.
- `voice_diagnostics(text, genre=...)`: returns a SHA-256 binding to the exact input text, descriptive sentence/paragraph measures and review signals for contrast patterns, negative openings, punctuation and spelling candidates. It deliberately emits no similarity score and does not decide whether a flagged feature is inappropriate in context.
- `assess_voice(text, genre=..., semantic_evidence=...)`: retains evidence for five semantic gates — voice fidelity, idea progression, register fit, claim precision and audience fit. Each row must bind to the exact text hash and profile version. All five PASS dispositions are required for PASS_RELATIVE; missing or OPEN evidence remains OPEN, and any FAIL returns FAIL. This is a bounded evidence handoff, not semantic authentication.
- The profile is PROVISIONAL because the available academic samples are mostly dictated/transcribed. Oral disfluencies and assistant-generated drafts are excluded from written-style inference. No raw personal writing samples are stored in this repository. Empirical validation requires additional user-approved composed examples by genre and independent reader comparison.

## 11. Verification and evidence
[Focused tests](../../Tests/test_prose.py): 4 passed in the 136-test ordinary Python suite. Coverage: missing semantic evidence, forbidden span, anchor order, all gates. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

v1.3 receipt: independently retrieved Personal Tools v1.20 archive, manifest source commit `7bfb9cfdf2601c34e6ab93a654c7768e4eae8f79`, all 53 manifest Python blob hashes verified. Ordinary Python baseline 274 tests passed, candidate 278 passed (four new methods with multiple cases). Published Prose source blob `3f7113b3dc8bb9819d1a95608d13a8dfa5a563b6` and tests blob `4050264ac9a7698e0fda56c7a812fb3036ce807c` match tested candidate exactly. v1.4 follow-up corrected an observed false-positive pattern (affirmative predicate before a subordinate negative qualification), scoped exception suppression to the negation itself, and added one regression method. The same pinned candidate suite passed 279 tests. Exact published source blob `19dd91cf459ec7d169cbc92b2f4e4e648c9b6560` and test blob `4aabe64aa461ee2f215964cb040376eab40635a7` match the tested bytes. Concurrent unrelated main changes are outside this pinned full-suite result; current-main portable synchronization and fresh-chat qualification remain OPEN. No Actions execution requested.



v1.5 authorial voice receipt: six voice-specific regression methods executed in ordinary Python against the exact published voice-function block; all six passed. The cases cover genre-specific profiles, sample provenance and exclusions, descriptive-only metrics, exact candidate hashing, contextual review signals, Canadian spelling candidates, complete evidence gates, failed gates, and stale/malformed evidence rejection. Published source blob `09e77621588fe7aa1f56434162bd1f0b1c72c866` and test blob `67924a06b1960472ef025a99ef9745e43d3227e`. The combined current-main suite was not executed in this pass; the prior 279-test v1.4 receipt remains scoped to its pinned candidate. No GitHub Actions run, GPU workload, or raw sample publication was used.

Current Prose author-voice obligations I05-I07 are explicitly OPEN for full qualification. No package synchronization or fresh-chat qualification was performed in this pass.


v1.6 provenance refinement: profile version advanced to 1.1 to explicitly exclude peer posts, quoted passages, source text and other people's writing from authorial samples. Six focused ordinary-Python regression methods passed against the exact published voice-function block, including profile version binding and rejection of stale evidence. Published source blob `be224063182cb98584df4a7f8690c2bb940db287` and test blob `18b29cdc4af1027245933a25b5c40a5a43a9d819`. Full combined suite and portable release synchronization remain OPEN.

## 12. Limitations, alternatives and open questions
No rewriting, fact checking, semantic extraction, full historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. The authorial profile remains provisional and is not a forensic authorship model. Diagnostic signals can be contextually appropriate and require review. The small composed-sample base prevents statistical claims about sentence rhythm or lexical style. Additional adversarial input validation, historical recovery, reader-comprehension testing and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.


## Optional occurrence-level semantic audit and discovery

The additive `audit_load_bearing_words` operation distinguishes exact text occurrences rather than matching word names. Inputs are a frozen text and frame identity, declared occurrence spans, attributed semantic assessments bound to the SHA-256 of that text and frame, and an optional coverage witness. It preserves conflicting reports and reports exact-relative, overloaded, partial, known unresolved, unrepresented, non-bearing-relative and open dispositions. Conflicting assessments remain open. Empty or uncovered inventories remain open. A locator is not itself proof of semantic adequacy. The operation does not discover all critical occurrences, verify an artifact, authenticate a semantic reviewer or certify truth.

Responsibility allocation: Prose owns occurrence-level linguistic evidence assessment; PD owns counterfactual sensitivity of a supplied semantic/result function; Show Me The Math owns transitive mathematical definition closure; Architect owns declared structural dependency and ownership paths; Multi-Object owns cross-text relations; Search and Verify own discovery and independent evidence checks. ICC may route unresolved findings to those existing interfaces, without duplicating their algorithms or imposing mandatory calls on ordinary prose reviews. Semantic and inventory witnesses remain external obligations. Scope is a finite declared frame, not universal semantic recognition.

The optional discover_load_bearing_words function enumerates all regex word tokens and contiguous whitespace-separated phrases up to a caller-chosen positive word bound (default three), with stable exact character spans. It returns LEXICAL_ONLY and OPEN; this is not semantic identification, nor exhaustive coverage of punctuation-bearing, discontinuous or longer expressions. The audit retains distinct occurrences and accepts multiple agreeing artifact locators without conflating different senses. Conflicting semantic claims stay open.

Verification: 555 scoped portable regression tests passed locally (544 baseline plus 11 focused tests). Native Show Me The Math load_bearing_closure was executed on the declared model. It returned 14 reachable symbols, including semantic census and provider evidence. Semantic provider qualification and historical equivalence remain open. No existing function is replaced.


## Cross-occurrence semantic identity (bounded)

`audit_sense_links` reuses the text- and frame-bound occurrence assessment and evaluates explicitly declared semantic-identity edges. SAME_REQUIRED with independently supplied, exactly bound unequal sense IDs fails relative to the declaration; DISTINCT_ALLOWED permits differing IDs without certifying logical validity. Missing or conflicting endpoint evidence remains OPEN. A nonempty, qualified occurrence inventory and resolved link inventory are needed for relative acceptance. This is not automatic inference extraction, logical proof or cross-file equivalence. Five focused tests and 574 scoped portable regression tests passed locally.
