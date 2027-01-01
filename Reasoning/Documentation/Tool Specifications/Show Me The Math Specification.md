# Show Me The Math Specification

## Practical orientation

**Question:** Which formal structure and evidence support a mathematical claim?

**Example:** A polynomial that agrees with every observed point can still have unknown behaviour outside the finite domain. A structurally complete declaration is not a mathematical proof.

**Native starting points:** `Tools.show_me_the_math.show_me_the_math`, `Tools.show_me_the_math.discover_finite`, `Tools.show_me_the_math.infer_finite`, `Tools.show_me_the_math.minimax_query`, `Tools.show_me_the_math.refine_file` (source-file clarity), `Tools.show_me_the_math.refine_file_systematic` (systematic source-file clarity).

**Inputs:** An admitted formal package/environment or a finite candidate family, domain, observations and evaluator.

**Interpretation boundary:** STRUCTURAL_PASS does not prove semantic validity. VERIFIED finite-domain agreement does not establish an infinite-domain theorem.

**Transfer exercise:** If two candidate functions agree on all observed inputs, which new observation could distinguish them?

**Related tools:** PD examines sensitive distinctions; Raise the Ceiling compares alternatives. These are optional routes, not required invocations.


Version: 4.11 | Status: governing greenfield specification for Personal-Tools; targeted bootstrap refinement; recovery and implementation qualification OPEN.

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

Show Me The Math (SMTM), mathematical discovery, reconstruction, development and verification.

### 1.2 Purpose and problem

Make load-bearing mathematics explicit and independently evaluable, rather than treating a displayed equation or a familiar name as sufficient.

### 1.3 Governing goal and goal type

A target object with protected intended behaviour; recover or construct and verify its claim-relevant mathematical structure on the declared basis and output scope; distinguish mathematical completeness, portability and evidenced progress. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

User-requested output (including equation-only projection) and target object's intended job are distinct; the latter governs mathematical obligations while the former governs requested delivery.

### 1.5 Roles and responsibilities

Own mathematical discovery/formalization and verification method; target-specific mathematics belongs to the target's specification; host-dependent discovery and actual computational verification are distinct (§9).

### 1.6 Scope and applicability

Targets may be relations, equations, algorithms, tools, requests or systems; claims are relative to scope, evidence, environment and protected behaviour.

### 1.7 Non-goals and ownership boundaries

Not automatic proof from syntax, a substitute for target ownership, or a guarantee every semantic operation is already formalized.

### Contract detail and recovered foundations

Show Me The Math (SMTM) discovers, reconstructs, develops, expresses and verifies the mathematical structure needed to preserve the intended behaviour of a target object. It produces mathematics that an independent consumer can understand, evaluate and, where required and feasible, realize without hidden conversation or repository knowledge.

The target may be a relation, equation, algorithm, data schema, tool, request contract or system. It may have an existing mathematical representation, a partly formalized description or only a stated purpose and evidence. The target's intended job governs the mathematical obligations. Recover existing mathematics when present; construct candidate mathematics when absent; distinguish the two. Do not equate a currently unformalized operation with a provably unformalizable operation.

The predecessor treated the phrase as a request contract. Personal-Tools gives the capability its own independently callable tool family. A request to display only an equation remains a supported projection, not the whole job. PD is a useful reference example, not a mandatory dependency. The mathematical structure of GOAL, Architect, PD and other targets belongs to their respective specifications; SMTM owns the method for discovering and validating it.

### Bootstrap use

SMTM may be applied before the final architecture or implementation of another tool exists. Distinguish recovery of existing equations and definitions, reconstruction from evidence, candidate invention, and independent verification. A source-backed historical formula is recovered but not automatically correct or sufficient for the new purpose; a newly invented equation must be identified as new. The target's Goal contract determines the required mathematical behaviour; Architect can challenge representation and decomposition without becoming a mandatory dependency. In self-application the same distinction holds: a description of the discovery algorithm is not a witness that the algorithm solves an unrestricted discovery problem.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

Claim-relative completeness, verified portability where required, or bounded progress with explicit residuals.

### 2.2 Completion and reopening criteria

Reopen on changes to target, protected behaviour, claim, evidence or environment; GREEN only for the exact verified/discharged claim.

### 2.3 Constraints

Typed assumptions, evidence class, admissible primitives, authority/version and requested claim scope.

### 2.4 Invariants

Preserve target behaviour, assumptions, counterexamples, negative evidence and distinction between recovered and newly proposed mathematics.

### 2.5 Optimization objectives

Improve explicitness, independent evaluability and realization efficiency without weakening protected semantics; no single scalar order adopted.

### 2.6 Authority and gates

Claim promotion needs the exact verification/discharge witness; changed goal requires authorization.

### Contract detail and recovered requirements

<a id="21-claim-relative-success"></a>
#### Claim-relative success

Freeze the target identity, purpose, protected behaviour, comparison basis, environment and requested output before selecting an approach. Distinguish:

- **Mathematical specification completeness:** definitions, semantic interpretation and claim-relevant mathematical obligations are closed relative to the declared basis.
- **Executable portability:** a supplied realization can be instantiated in the declared fresh environment and verified against protected behaviour.
- **Relative progress:** an evidenced improvement, with remaining obligations and the conditions for reopening explicitly recorded.

The full reconstructive portability contract requires both specification completeness and verified realization/equivalence. Neither a compact equation, a structural checklist, a source link, a familiar name, a passing unrelated test nor a successful import establishes full completion.

<a id="22-evidence-and-preservation"></a>
#### Evidence and preservation

Each material assertion has a claim, scope, basis, evidence and disposition. A proven result, a verified finite observation, a recovered historical assertion and a proposed formalization are distinct evidence classes. Evidence from one class does not silently establish another. Current/canonical claims additionally require an identified, consistent authority and version; historical claims retain their historical basis.

Keep the target's protected behaviour and assumptions invariant when evaluating alternatives unless the user authorizes a changed goal. Preserve meaningful residuals, counterexamples and negative results. Missing evidence defaults to OPEN. Inconsistent evidence is CONFLICT; disproven claims are FAILED; missing execution prerequisites are BLOCKED. A justified non-applicability witness may discharge an obligation only relative to its declared kind and scope.

A GREEN projection requires all obligations of that exact claim to be verified or validly discharged. Otherwise render RED and identify residuals. For local mathematical subclaims, GREEN may describe a verified definition or theorem without establishing global portability; attach the claim scope. Never promote an entire package from the colour of a component.

### Historical display obligations and scope

*Recovery provenance: [transfer-005](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-005). Source qualifications retained; no implementation certification follows.*

The recovered behavioural obligations are maintained in [recursive display](#58-claim-indexed-recursive-display) and the [interface contract](#59-recovered-interface-and-presentation-contract), including expansion through supported blockers. The historical classification was an interface/rendering projection rather than a new primitive; that is lineage evidence, not a restriction on the greenfield tool's identity. Exact literal cross-chat trigger enforcement was not established. Claim-relative colour follows the status projection below.

## 3. Inputs, outputs and state

### 3.1 Inputs

- Target identity and description, purpose, required behaviour, and requested claim/output scope.
- Available evidence and existing mathematics, including explicit version/basis for current claims; source provenance.
- Candidate packages or a bounded generation domain where available; typed symbols, constraints, assumptions and obligations.
- Intended environment, admissible primitives and observable equivalence criteria; computation budget or termination constraints.

Incomplete input permits a partial result with explicit missing information; it never licenses invented definitions or proof.

### 3.2 Output

Return the target and claim basis, actual equations/relations/state or algorithm, recursively expanded load-bearing definitions, candidate provenance, typed external primitives, obligation/evidence ledger, counterexamples, unresolved residuals, and result scope. For executable claims include the realizer identity, actual environment and execution/equivalence witnesses. Distinguish the ideal predicate, observed evidence and structural checks.

Supported projections: full reconstructive package by default for a portability request; focused mathematical subobject for a narrow request; equation-only display when explicitly requested. The compact Σ equation is appropriate for displaying SMTM itself; display the target's own actual equation when another target is requested. Do not substitute 1, 1=1, a tool name or a colour label for the required mathematical structure. A compact projection never establishes reconstructive completeness by itself.

### Claim-indexed formal status record

*Recovery provenance: [transfer-017](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-017); [transfer-018-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-018-b). Source qualifications retained; no implementation certification follows.*

For object x and claim/job J, a candidate record is S_J(x) = (C_J(x), Req_J(x), W_J(x), E_J(x), F_J(x), X_J(x), O_J(x), I_J(x), B_J(x)). These fields respectively record component statuses, required load-bearing components, derived whole status, evidence, freshness/currentness, execution truth, OPEN/blocking reasons, invalidation triggers and last verified basis. Recovery and execution are distinct: candidate execution statuses are FULL_MATCH, OVERRIDE_MATCH, MISMATCH_BLOCKED, OPEN_UNRESOLVED_PROFILE and NOT_EXECUTED. X_J affects whole status only when execution truth is load-bearing for J. No old wrapper or status adapter is required by this record; possible Core ownership remains to be resolved before a common implementation is adopted.

## 4. Mathematical foundations

### 4.1 Target, contract and package

Let X denote a target, K its frozen contract (purpose, assumptions, protected observations, admissible contexts, comparison and evidence basis), P a candidate package, and E an intended execution environment. Define the assessment instance z = (X,K,P,E). The generic package carrier is:

    P = (identity, kind, signature, definitions, roots, primitives,
         obligations, protected_behaviour, equivalence_evidence,
         realizer, environment_contract).

A signature describes the relevant typed domains and codomains, not merely a name. Definitions carry mathematical meaning and declared dependencies; primitives carry types, semantics and provider contracts. Realizers are separate from mathematical definitions. Provenance identifies sources without making them runtime dependencies.

The predecessor's FullMath and RunSpec are tool-specific coordinates within the generic carrier, not required coordinates of every mathematical object. For a target whose behaviour is stateless, persistence may be discharged with a witness. A request contract needs recognition, evaluation and projection; it does not automatically need a configured controller. A tool may require initialization, execution, persistence, composition or other obligations according to its actual contract. Relation, equation and schema kinds require their relevant typed domains, interpretation and validation. Unknown kinds remain OPEN until their obligations are established.

### Status algebra

*Recovery provenance: [transfer-017-b](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-017-b). Source qualifications retained; no implementation certification follows.*

For each load-bearing component c, C_J(x,c) is one of RESOLVED, UNRESOLVED, PARTIAL, AMBIGUOUS, CONFLICT, ONLY_NAMED, STALE or OPEN. Unknown/unrecovered status does not default to RESOLVED. The tags are a recovered candidate vocabulary, not proof of their exhaustiveness or mutually exclusive operational meaning across every domain; any implementation must define the status assignment rule and evidence.

## 5. Mathematical model

### 5.1 Recursive definition closure

Let R be the complete set of load-bearing root symbols for the requested claim; D(s) denotes immediate dependencies of symbol s. On a finite declared universe U, define

$$
F(S)=R\cup\bigcup_{s\in S}D(s),\qquad L=\mu S.F(S).
$$

The finite worklist realization and complexity are specified in §7.1.

Define definition closure Δ as the set of instances z where every load-bearing symbol in L is supplied with a well-formed, semantically determinate definition, or is an explicitly typed primitive with a verified applicable provider contract; the roots and dependency declarations adequately cover the exact claim. For abstract specification claims, distinguish the availability of a mathematical interpretation from availability of a concrete executable provider.

Merely finding a symbol key in a dictionary does not establish a definition. A cyclic graph is not automatically invalid: recursive definitions need a well-founded, guarded or otherwise justified fixed-point semantics as applicable. Cycles without that justification remain OPEN. Unspecified roots, undeclared free symbols, inconsistent axioms and ambiguous interpretations require independent evidence checks.

### 5.2 Kind-indexed obligations

Let Req(kind(X),K) be the required obligations for the target kind and claim. For each obligation o, let V(o,z) mean verified satisfaction and N(o,z) mean justified non-applicability. Then

$$
\Omega=\{z:\forall o\in Req(kind(X),K),\ V(o,z)\lor N(o,z)\}.
$$

The requirement set itself is a claim that needs coverage evidence. Labels, arbitrary witness strings or caller-provided Booleans are not independent verification. Define mathematical specification completeness as z in Δ ∩ Ω for the mathematical claim with its obligation basis, including well-formedness, semantic validity and applicable proofs. The executable claim extends the basis to runtime obligations.

### 5.3 Effective realization and protected equivalence

Let Φ contain instances for which the package supplies an effective realizer, its explicitly declared providers are actually available, and instantiation in E is witnessed. Record import, initialization and execution separately; distinguish execution of a self-test from execution of target behaviour.

Let B_K(X,c) denote the protected observations or relations of X in admissible context c. Define the ideal equivalence predicate by

$$
X'\equiv_K X\iff \forall c\in C_K,\ B_K(X',c)=_K B_K(X,c),
$$

where C_K and the comparison relation =_K are defined by the target contract. For nondeterministic or probabilistic behaviour, define the protected relation or distribution and its allowed comparison explicitly rather than assume scalar equality. Let Ξ contain instances where X' = Instantiate(P,E) is established to be equivalent to X under K. Proof, exhaustive finite verification, and bounded empirical testing carry different scopes; the last alone cannot discharge an unbounded universal claim.

The historical characteristic equation is preserved as the compact full-portability projection:

$$
\boxed{\Sigma=\mathbf 1_{\Delta\cap\Omega\cap\Phi\cap\Xi}}
$$

The glyphs name the characteristic map and its four regions, not unexplained free variables. At instance z, Σ(z)=1 exactly when z belongs to all four regions. This is an ideal mathematical predicate, not a promise of a total computable decision procedure. A structural check estimates a weaker property. An evaluator returns a verified positive only when it possesses adequate evidence for membership; failure to establish membership is not proof of non-membership.

### 5.4 Discovery as a constrained inverse problem

The closure predicate evaluates a proposed package; it is not itself a discovery algorithm. For target X and frozen contract K, introduce a typed candidate language G and an interpretation function eval. G defines candidate expressions, algorithms, relations or other packages whose type signatures match the target. G is a research choice, not a claim about all possible mathematics. A grammar may be generated or expanded using evidence; record each grammar version and its coverage limitations.

For an admissible context c and candidate p, let B(p,c) denote its interpreted protected behaviour. Let A_K(p) encode admitted type, structural, mathematical and preservation constraints. Given a finite evidence set H of pairs (c,y) with a declared comparison relation M_K, define the version space:

$$
V(G,K,H)=\{p\in G:A_K(p)\land\forall(c,y)\in H,\ M_K(B(p,c),y)\}.
$$

This is a mathematical model of discovery by constraint elimination. Evidence can also consist of formulas, proofs, invariants or negative observations, represented by additional admitted predicates. For incomplete or uncertain evidence use explicit admissible outcome sets or a justified likelihood model; do not treat noisy observations as exact equations.

The ideal solution set is

$$
S(G,K,X)=\{p\in G:A_K(p)\land\forall c\in C_K,\ B(p,c)=_K B_K(X,c)\}.
$$

If H consists only of sound observations of X, and M_K does not exclude a genuinely equivalent candidate, then S is contained in V. Observations narrow a candidate space; they do not generally prove that the space contains the true structure or that a surviving candidate is correct.

### 5.5 Counterexample-guided discovery

For a fixed finite G, construct V_0 from admitted initial evidence. At step t choose a candidate p_t in V_t. A verification procedure returns one of:

- VERIFIED: a sound proof or exhaustive finite witness of the declared correctness predicate;
- COUNTEREXAMPLE(c,y): an admissible observation of X that the candidate fails;
- OPEN: verification inconclusive, missing or out of budget.

For a sound counterexample update

$$
V_{t+1}=\{p\in V_t:M_K(B(p,c),y)\}.
$$

A verified candidate enters the solution frontier. If seeking all solutions rather than one witness, retain verified candidates in a separate solution set and continue over unverified candidates; retain their provenance. When V is empty and no verified candidate exists, report EXHAUSTED relative to G, not impossible in all mathematics. OPEN leaves unrefuted candidates available for reentry. A budget or time limit is not evidence of nonexistence.

### 5.6 Choosing the most informative observation

For deterministic, exactly comparable outcomes in a finite version space V and a permitted query q, partition candidates by predicted outcome:

$$
V_{q,y}=\{p\in V:B(p,q)=y\}.
$$

If there is an accessible, trustworthy target-observation oracle, a defensible minimax query is

$$
q^*\in\arg\min_{q\in Q}\max_{y:V_{q,y}\ne\varnothing}|V_{q,y}|.
$$

This minimizes the largest surviving candidate set under the assumption that the true outcome is represented in V. It does not require a probability prior. If an observed outcome is absent from all partitions, the current space is exhausted under that evidence. If query costs differ, choose a declared budget-constrained comparison rather than silently assume equal costs. If a justified probability distribution is available, expected entropy reduction is an alternative, not a requirement. A query whose partitions do not split V provides no exact candidate discrimination.

### 5.7 Identifiability and the proper stopping boundary

Define observational equivalence over all admitted contexts by

$$
p\sim_K p'\iff \forall c\in C_K,\ B(p,c)=_K B(p',c).
$$

### 5.8 Claim-indexed recursive display

The historical recursive display operator is distinct from the portability predicate in §5.3. It governs what is visibly expanded, rather than whether the target can execute. For a claim basis K and mathematical object v, let m_K(v) be its recovered mathematical expression, r_K(v) indicate that its mathematical role is fully recovered for K, and D_K(v) be its supported load-bearing mathematical constituents. On a finite acyclic dependency structure, define

$$
h_K(v)=\begin{cases}
m_K(v),&r_K(v)=1,\\
\operatorname{OPEN}(\operatorname{name}(v)),&r_K(v)=0,
\end{cases}
$$

$$
\operatorname{SHOW}_K(v)=\begin{cases}
h_K(v),&D_K(v)=\varnothing,\\
(h_K(v),(\operatorname{SHOW}_K(u))_{u\in D_K(v)}),&D_K(v)\ne\varnothing.
\end{cases}
$$

The OPEN marker corresponds to the historical red unresolved leaf, not necessarily a disproven mathematical claim. Expand recovered as well as unresolved composites; a green name alone is not a valid terminal. Preserve the original mathematical form when known, bind the current referent and its version before expansion, and expose missing or conflicting identities rather than silently selecting one. The original recursion is recovered from the Legacy Research System Center; notation is normalized to avoid collision with the portability region Δ.

For shared or cyclic dependency graphs, a finite graph projection with explicit back-references and justified recursive semantics replaces unrestricted tree unfolding. This extension is a candidate design, not a verified renderer. Unsupported cycles or incomplete dependency declarations retain their residuals. Definition closure is distinct from universal result resolution: a mathematically complete partial operator can legitimately return OPEN on an admitted input. Self-containment, runtime portability and automatic host invocation are distinct claims.

### 5.9 Recovered interface and presentation contract

The recovery workflow below adds source-coverage obligations to mathematical discovery. It does not change the historical interface, which is retained in this section.

The historical repository resolver accepted the exact normalized command “show me the math” (case-insensitive; non-alphanumeric runs become spaces). The separate earlier package contract also recognized “show the math”, “show me the full math”, “show me the full math equation”, “give me the actual math”, and “show me the actual math” as substrings after case and whitespace normalization. These are historical recognition alternatives, not a requirement to intercept every occurrence in conversation. Recognize actual request intent; preserve explicit target and claim scope. Missing target binding is OPEN (historical TARGET_BINDING_OPEN), not an invented referent. Repository route admission was ROUTING_CONTRACT_RESOLVED, not execution or completion. Resolve current identity, version and mathematical basis before projection; stale or conflicting authority blocks a current claim. A changed target, basis, canonical definition, newly recovered child or newly available evidence reopens the affected result.

Preserve the original mathematical form where known; define unfamiliar/local symbols and their domains to the extent required for independent interpretation. Expand each supported load-bearing composite, including unresolved composites, until actual mathematical leaves or explicit typed unresolved leaves are reached. Attach epistemic status to the smallest independently status-bearing mathematical occurrence (including repeated symbols used under different claims); pure structural syntax is neutral. Rendering changes across surfaces preserve mathematical meaning, hierarchy and status. Where a governing capture requirement applies, preserve newly emitted mathematics with provenance; capture is a distinct responsibility, not evidence of mathematical validity.

Historical interface metadata distinguished phrase recognition, current referent binding, mathematical recovery, status classification, rendering and capture from actual runtime realization. Its portability route was activated only for a machine-executability or portability claim; the relevant effective compilation/runtime witness was required, not mere mathematical self-containment. The old Tool Conductor dependency belongs to that source system, not the standalone Personal-Tools design. Universal native-host interception, a generic recursive renderer for every formal object, and rendering fidelity across all surfaces were explicitly open; these historical limitations do not certify their present resolution.

<a id="recovered-presentation-scope"></a>

**Status-bearing references and presentation scope.** The recovered legacy convention extends the occurrence-level rule in §5.9 beyond displayed equations: a named formal object or operation, or a load-bearing formal-language term, bears its claim-relative status when used in prose, headings, tables or other presentations. A translation denoting the same referent inherits its exact status; ordinary descriptive prose and structural syntax stay neutral. Changing a term's meaning is load-bearing if it changes the represented object, relation, admissible operation, state transition or result. Apply the same referent/status checks at each supported output surface, including interim outputs, rather than treating prose as evidence-free. Where status or rendering support is unavailable, do not fabricate resolution or successful rendering: use an explicit qualified fallback or withhold the unsupported formal presentation. This is a recovered presentation requirement, not evidence of universal host interception or execution. Source: [Universal Mathematical Color Invariant, exact historical clauses](https://github.com/thytabakman-jpg/Reaserch/blob/265eae1aec377b437d764d079711bba142d71ee4/Shared%20Tool%20System/Mathematics%20and%20Capabilities/UNIVERSAL_MATHEMATICAL_COLOR_INVARIANT.md#L167-L223).

### 5.10 Evidence recovery and reconciliation candidate

For an explicitly enumerated source universe S, define a reviewed subset R of S. For each reviewed source, record a scope decision and a finite set of extracted material claims C_s with exact source revision and location. A destination trace is a relation M from source claims to destination claims, retained source-specific records or explicit unresolved dispositions. Each material general claim needs a fidelity witness for its mapping; variants with different assumptions or outputs remain separate until a proved equivalence or a justified scope decision. A filename match is not a reviewed source; a citation is not a transferred claim; a destination mapping is not verification of the source mathematics. Relative recovery closure requires all declared S reviewed and every material claim disposition justified. Global discovery beyond S remains OPEN unless S is independently shown exhaustive. Source retirement requires a separate dependency and fidelity witness; do not erase evidence needed by independent consumers. This is a new bounded recovery model supporting specification synthesis rather than a new mathematical definition of portability.

For candidate comparison distinguish VERIFIED, REFUTED and OPEN. Unknown admissibility or an unexecuted verification is not refutation; a failure of an observation test eliminates a candidate only if the observation and its comparison semantics are sound. The finite version-space theorem in §6.1 assumes total sound decisions; a practical partial evaluator preserves undecided candidates and may return OPEN. If all verified candidates are requested, maintain disjoint verified, rejected and unverified sets with provenance and stop only at a declared coverage or budget boundary; exhausting the unverified set with verified candidates is successful enumeration, not no-solution EXHAUSTED.

### Claim-relative whole status, explanation and colour

*Recovery provenance: [transfer-017-c](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-017-c); [transfer-017-d](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-017-d); [transfer-019](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-019); [transfer-020](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-020). Source qualifications retained; no implementation certification follows.*

W_J(x)=RESOLVED iff Req_J(x) is resolved, every c∈Req_J(x) has C_J(x,c)=RESOLVED, every explicitly required nonmathematical condition is verified, and no live contradiction, OPEN blocker or stale witness can alter J. Otherwise W_J(x) is not RESOLVED. This is a candidate ledger realization of the protected claim-relative colour contract, not independent evidence that the requirement set is complete. Colour_J(x,c)=GREEN iff C_J(x,c)=RESOLVED, and Colour_J(x)=GREEN iff W_J(x)=RESOLVED; otherwise RED. Colour is derived from status, not authored independently. Blocking_J(x)={c∈Req_J(x): C_J(x,c)≠RESOLVED}. The explanation projection is Explain_J(x)=(W_J(x), Blocking_J(x), O_J(x), E_J(x), Next_J(x)); Next_J is a supported recovery/discriminator action when known. For a materially referenced unresolved object, expose blockers or the unresolved requirement set. The projection is derived and non-authoritative.

For rendered occurrence o, distinguish Occ_J(o)=(Referent, Role, SemanticValue, RecoveryStatus). SemanticValue may be a status-algebra element or another typed value. RecoveryStatus records whether the occurrence's meaning and role are recovered for the exact claim. Colour_J(o)=GREEN iff RecoveryStatus_J(o)=RESOLVED; otherwise RED for status-bearing occurrences. Pure structural syntax remains neutral as in §5.9. For an object occurrence derive recovery status from C_J/W_J; for a status literal derive it from the definition and assignment of the literal, not the value denoted. Thus in a verified assignment Status_J(x)=OPEN, x may be red while the literal OPEN is green. No status word has an intrinsic colour. This refines, not replaces, component and whole-object projection.

## 6. Mathematical justification

### 6.1 Finite elimination theorem

**Finite elimination theorem.** Assume G is finite, the admission and evidence tests terminate and are sound, and a total verifier supplies either a sound verification witness or an admissible counterexample rejecting the proposed candidate. Each rejected candidate is removed, no valid solution is removed, and cardinality of V strictly decreases on each rejection. Thus the loop terminates after at most |V_0| candidate proposals, returning a verified solution or EXHAUSTED. Proof: induction on the update proves S is contained in every V_t; a counterexample excludes p_t, so |V_{t+1}| < |V_t|. A finite nonnegative decreasing cardinality cannot decrease indefinitely. With an incomplete verifier or bounded resources, termination is still enforceable by a budget, but the outcome may be OPEN. The theorem does not establish total verification for unrestricted candidate programs.

### 6.2 Identifiability

When =_K is an equivalence relation, so is sim_K. Recovery of protected behaviour identifies an equivalence class, not necessarily a unique expression or implementation. Distinct candidates with identical protected observations cannot be distinguished by querying those observations, even with an unlimited number of them. Proof: each permitted observation yields the same outcome for both, so any adaptive query transcript is identical for both (for a randomized query policy, fix its random seed). Extra observations, a justified structural requirement or a stronger authority source are required to distinguish internal mechanisms. A simplicity preference selects a representative; it does not prove that representative is the original mechanism.

For a finite class, if each pair of distinct observational equivalence classes admits a separating query and the permitted query set can be searched, repeated separating queries can identify a single equivalence class in at most k-1 informative steps when the target belongs to the initial k classes. This bound concerns classes, not syntactic expressions or the cost of finding a query.

Keep three claims separate: a candidate fits observed evidence; it is verified against the full declared contract; it uniquely recovers the original mathematical identity. The second need not imply the third. Keep all verified incomparable candidates when K does not license selection.

### 6.3 Mathematical formalizability versus computability

The inverse problem and its correctness predicate can be defined mathematically even when no total decision algorithm exists. For arbitrary Turing-complete programs, a total verifier deciding universal behavioural equivalence would solve the halting problem: given a machine M and input w, construct P that simulates M(w) and returns 0 if that simulation halts, and compare P with the program Z that always returns 0. P and Z compute the same partial function on a nonempty input domain exactly when M(w) halts. A total decision procedure for their equivalence would therefore decide halting, a contradiction. This limitation assumes unbounded Turing-complete execution and termination-sensitive equivalence; finite decidable fragments do not inherit it automatically. Rice's theorem gives a broader limit for nontrivial extensional semantic properties of partial computable functions.

Do not infer that discovery, reasoning or other existing tool behaviours are intrinsically nonmathematical. Mathematical specification, decidability, practical computability, available evidence and successful execution are separate questions. Use bounded search, decidable fragments, sound proof checking, or partial verification with OPEN results where appropriate. Grammar expansion, invention of a new representation, recovery of an unstated target goal and semantic interpretation remain distinct research tasks; the finite elimination theorem cannot certify them.

### 6.4 Self-application: discriminating the four-region predicate

The ideal full-portability predicate in §5.3 is a conjunction, not an independently established decision procedure. To test its Boolean structure independently of the truth of any region membership, index the four regions by I = {0,1,2,3} in the order Δ, Ω, Φ, Ξ. Encode a hypothetical membership vector by x = Σ(i∈I) 2^i b_i, with b_i in {0,1}. The finite hypothesis language is the 16 sub-conjunctions indexed by subsets A of I (bit mask a):

    g_a(x) = 1 if (x & a) = a, and 0 otherwise.
    f(x) = 1 if x = 15, and 0 otherwise.

This is a new derived finite discrimination problem, not a recovered historical definition or a proof of the actual region memberships. The target f agrees with g_15 on all 16 contexts. For each i, the single-missing-region context x_i = 15 - 2^i gives g_a(x_i)=0 exactly when i belongs to A. Consequently the four negative controls {7,11,13,14} identify the full conjunction uniquely in this language. Each is necessary: omitting x_i leaves the conjunction of I without i indistinguishable from the full conjunction at every other context. The all-positive context 15 discriminates no candidate. More generally, for an arbitrary Boolean function on four inputs, omitting any one context leaves an alternative differing only there; four controls do not establish equivalence over that larger language.

For partial evidence H, distinguish candidate identification (|V|=1, conditional on the declared candidate language and sound evidence) from full-domain verification (all contexts observed, or a sound proof with an adequately established basis). The current finite verifier deliberately returns OPEN with a singleton surviving set when domain observations are missing. This is not a contradiction. A proof that the conjunction is correct as a Boolean function cannot discharge any of the four membership obligations for an actual target. In particular, self-application must not use the tool's own declaration of correctness as a witness for its correctness.

For the minimax calculation, the size of the positive bucket at context x is 2^popcount(x), because each subset of the set bits is a candidate; the negative bucket has size 16 minus that count. The smallest possible largest bucket is 8, achieved by any context with exactly three set bits. This establishes an optimal first query within this finite hypothesis language and equal-cost query model, not a general global search optimum.

## 7. Algorithms and complexity

### 7.1 Finite graph closure

The closure L is exactly the set reachable from R in the directed dependency graph. With a visited set and a worklist, every reachable vertex is processed once; on a finite graph, time is O(|V_L|+|E_L|) before deterministic output sorting, and auxiliary space is O(|V_L|+|E_L|) including stored graph data. This establishes termination and reachability for declared finite dependencies, not completeness of the declarations.

### 7.2 Candidate search and query complexity

A simple finite-domain implementation may use exhaustive evaluation. If |G|=N, |C_K|=M and each behavioural evaluation costs at most T, naive exhaustive candidate validation costs O(NMT) before generation and bookkeeping. Incremental evidence filtering can reuse evaluations; an optional cached candidate-context matrix costs O(NM) space and makes partitions and repeated tests cheaper. Choose caching only where repeated access justifies its memory cost. Enumerating a grammar can grow exponentially in expression size; bound size, constants and operators explicitly.

Computing all partitions directly for Q queries costs O(|Q||V|T) plus grouping; the gain can be compared with simply testing the first counterexample. Query selection is optional, not an additional mandatory tool.

### 7.3 Operational method

1. Freeze target and success contract; separate existing mathematical recovery from new formalization. Use GOAL or Architect when their expertise is useful, without mandatory invocation.
2. Discover candidate types, variables, relations, constraints, transformations and observations from evidence. Declare a typed candidate language, its bounds and comparison basis; construct the initial version space. Form competing representations when the target is underdetermined.
3. Formalize each candidate: declare signatures, roots, definitions, dependencies, assumptions, primitives and kind-specific obligations. Expand the reachable dependency graph; identify missing definitions, cycles and coverage gaps.
4. Verify mathematical interpretation, consistency and claim-relevant proofs or counterexamples. For executable claims actually instantiate the realizer, check its providers and execute scoped behavioural comparisons.
5. Apply counterexample-guided elimination with a sound verifier or explicit OPEN disposition. Use a permitted discriminating observation when it provides useful information at acceptable cost. Compare verified alternatives against K, retaining observationally equivalent or incomparable candidates as appropriate. Iterate within the declared resource budget. Return EXHAUSTED only relative to a fully searched declared space.
6. Project the selected verified mathematics and residual frontier at the requested level. Preserve provenance and the conditions for reentry.

### 7.4 Iterative source refinement (file-target capability)

When the target is executable source and the requested job is mathematical clarity, recover the load-bearing relationship behind the least transparent eligible portion. Compare the existing expression with a candidate representation on readability, understanding and organization. Do not privilege mathematical notation, compression, speed, abstraction or unification unless it actually improves the requested goal. Ordinary code can remain the clearer expression.

Use the current accepted source as the next research basis. For each attempt retain the prior accepted source identity (SHA-256 of its UTF-8 text with surrogatepass), affected location, candidate source, mathematical relationship, clarity rationale, review and evidence. Admit a replacement only when the reviewer establishes clarity improvement and protected-behaviour preservation on the declared basis. Preserve failed or open evidence and continue exploring other portions within the declared attempt budget. Re-examine the source after acceptance rather than treating a previously generated list as a closed inventory. A bounded campaign with no further proposed change is OPEN, not a theorem that all mathematical clarity opportunities are exhausted.

A request to run Show Me The Math on a source-code file selects this file-target capability by default unless the user explicitly requests explanation only or another projection. Discover the least transparent portions, recover the mathematics, and actually replace justified expressions when edits are authorized. Examine multiple opportunities per file; repeat against the latest accepted source, revisit interactions, and continue until meaningful opportunities are substantially exhausted or a declared resource boundary is reached. A host must report unresolved coverage rather than infer exhaustion from one improvement. Preserve functional behaviour, public interfaces, state, ordering, error semantics and numeric behaviour as applicable. For a multi-file campaign, Plan may establish the current file inventory, group dependencies and reassess after each phase; neither Plan nor Architect is a mandatory dependency of the file operation.

The native `refine_file(path, propose, review, max_attempts=20)` entry point reads the exact UTF-8 source bytes, invokes `refine_source`, and returns the accepted source, original SHA-256 and currentness observation. The host may apply changes only on the authorized current basis, with relevant integration verification. A stale file requires reconciliation, not overwrite. The default budget is an attempt bound, not evidence of exhaustion. The native `refine_source` entry point coordinates these transitions over a source snapshot. Host callbacks identify opportunities, discover or reconstruct mathematics, implement candidates, and assess clarity and equivalence; the native loop neither discovers arbitrary mathematics unaided nor runs or publishes candidate programs. The returned accepted source may be applied by an authorized host after checking currentness and relevant integration tests. Architect can challenge the location, boundaries and necessity of the mechanism after a mathematical pass; it remains optional, not a runtime dependency or additional release gate. This same procedure applies to Show Me The Math itself.


### 7.5 Systematic source refinement (bounded, additive)

For source-code clarity campaigns, prefer `Tools.show_me_the_math.refine_file_systematic` (or `refine_source_systematic` for snapshots) when the host can supply opportunity, candidate, review and comparison adapters. The prior `refine_file` and `refine_source` interfaces remain valid, including cases where numeric probes are not admissible. A native Python AST detector supplies ordered structural hints; other languages, including JavaScript and JSON, require a host detector. Detection and symbol overlap are hints, not proof of mathematical relevance or dependency completeness.

`MathOpportunity`, `MathRelation`, `MathIntegerAxis`, `MathFiniteAxis`, `MathCandidate` and `MathReview` represent the declared opportunity, mathematical relation, assumptions, protected observations and competing replacements. Integer axes yield bounded endpoint, neighbour, zero and midpoint probes; explicit finite scalar axes admit noninteger witnesses and preserve typed values and signed zero. Cartesian products exceeding the probe limit remain OPEN, not silently truncated. Comparison adapters return True, False or None for the actual protected observations. A false comparison retains its counterexample; a missing observation or OPEN preservation verdict cannot admit a replacement. No candidate source is executed by the engine.

Review uses whole-source relative coordinates (local clarity, contextual clarity, organization), each -1, 0 or 1. Admission requires at least one positive coordinate, no negative coordinates, host preservation PASS, and no failing or missing bounded probe. Compare all admitted alternatives within the candidate budget using Pareto dominance; retain the frontier and select the first frontier candidate by declared generator order. This is a tie policy, not an assertion of unique optimality. Reject revisits to accepted source identities and repeated identical proposals on the same basis; re-inventory all opportunities after each accepted change, retaining prior evidence and symbol-overlap hints. Prior reviews are stale after a change. Record unreviewed, missing-candidate and evidence-open coverage; never infer global exhaustion from a finite detector pass. Source mutation remains outside the native engine; reconcile currentness before authorized integration.

Verification: eleven additive tests in `Tests/test_math_source_refinement.py` cover Python detection, typed probes, cycles, alternative comparison, contextual degradation, counterexamples, missing evidence, repeated attempts, bounded coverage, syntax and host-adapted geometry. On the frozen v1.63 source basis, all 780 local tests passed; native Raise the Ceiling returned GAIN for the seven declared new controls. Finite probe success and host review are not a proof of general program equivalence, unrestricted discovery or fresh-chat activation.

## 8. Execution architecture

### 8.1 Execution boundary

Ordinary ChatGPT can supply semantic research, candidate generation and interpretation. Standard-library Python can evaluate precisely represented bounded contracts, calculate results, check declared dependencies and execute supported verification routines. These boundaries describe current capabilities, not permanent impossibility. A host that does not load or invoke this tool cannot be forced to recognize a phrase by its Python file. Fresh execution assumes the explicitly declared runtime and inputs, not a literal machine without an interpreter.

### 8.2 Stopping and reentry

For finite graph closure, stop when the worklist is empty. Discovery or proof search may be unbounded in general; impose a declared stopping condition and return OPEN or relative progress if exhausted. Termination of structural graph traversal does not prove termination of mathematical discovery.

### Invalidation and re-verification

*Recovery provenance: [transfer-018](https://github.com/thytabakman-jpg/Reaserch/blob/9490fe17b00498a14452d3f720a3c48b83b5feca/Tool%20Research%20Transfer%20v1.md#transfer-018). Source qualifications retained; no implementation certification follows.*

The candidate trigger set I_J can include changes to object identity, version/current-selector, requirements, mathematical evidence, representation, wrapper/profile, execution receipts, authority/admissibility, dependency/architecture, accepted contradiction or supersession. A materially affected coordinate becomes STALE before emission, successor admission or completion is claimed and requires re-verification against the current basis before RESOLVED is restored. This specializes the existing reopen condition; it is a claim-status rule, not an instruction to import the predecessor's controller. Common ownership with other tools is an open design question.

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

Use one substantive specification, one independently callable Python module and one dedicated test module when implemented. Internally distinguish discovery, formalization, verification and presentation; these are functions/responsibilities rather than separate files, controllers or services. The same typed package supplies deterministic views; do not maintain two independently authoritative mathematical representations. Source histories and shared research stay with their respective owners.

Keep tool-specific functionality within the module. A shared graph primitive may be admitted to Core only after comparing actual consumers (including Architect) for identical semantics, independent verification and a demonstrable benefit. No controller, external API, network access, automatic GitHub workflow or extra module is required by this specification. The ordinary-runtime goal governs selection of implementation mechanisms.

GOAL and Architect may assist semantic recovery when useful; neither is a mandatory import. See §7.3.

### Collective ownership and optional composition

Own discovery, formalization and verification of mathematical structure. A target tool owns its domain judgment and the authoritative mathematics specific to that judgment; mathematical findings may be delivered as evidence to it. PD's specialized equivalence/sensitivity judgment and Multi-Object's relation reconciliation are distinct. No tool is required simply because its mathematics is under examination. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

### 10.1 Existing realization

[Tools/show_me_the_math.py](../../Tools/show_me_the_math.py) is the current predecessor reference candidate, not a certified realization of this specification. It exposes load_bearing_closure, assess and show_me_the_math, uses standard-library Python and has no Core or other tool imports. Its legacy assessment computes declared graph reachability and structural field checks; it does not establish root completeness, validate definitions, independently check providers, or execute the equivalence tests named in the package. The separate bounded discovery API implements exact finite-domain mathematical search. The earlier GREEN/complete values referred only to structural checks. The updated legacy API reports STRUCTURAL_PASS or STRUCTURAL_FAIL, with structural_complete separate from complete (always false for this checker); surface_value returns None because the ideal characteristic membership is unverified. structural_surface_value exposes the legacy Boolean indicator. Its default Python 3.12 requirement differs from the repository's 3.10+ target; resolve and test before qualification.

### 10.2 Replacement design

Separate structural admission and evidence-qualified verification in the result contract. Implement schema validation, finite dependency diagnostics and actual bounded verification before exposing any certification result. Represent claims that have no evaluator as OPEN; do not silently promote them. Permit host-assisted candidate generation and optional specialized search/proof procedures while preserving a standalone computational core. Support Python 3.10+ unless a demonstrated requirement justifies a different target. Do not run untrusted supplied programs without an authorized execution boundary.

### 10.3 Implemented bounded discovery API

The module now supplies discovery independently of the legacy structural assessment:

- discover_finite(candidates, domain, observations, evaluate, initial_contexts=(), max_proposals=None): finite integer-tuple candidate language, integer contexts and exact integer observations; trusted deterministic evaluator. Returns status, witness, remaining candidates, domain, admitted observations, counterexamples, proposal count and reason.
- polynomial_candidates(max_degree, coefficients, max_candidates=100000): deterministic bounded integer polynomial grammar, ordered by sparsity, coefficient magnitude and tuple order. Coefficients include zero so lower-degree polynomials are represented. Count and storage guards reject oversized requests; the default is a resource policy, not a mathematical limit.
- evaluate_polynomial: exact Horner evaluation; discover_polynomial combines the grammar and finite verifier.
- minimax_query: selects the permitted query minimizing the largest exact-outcome bucket, with input-order tie-breaking; returns None when no query separates candidates.
- refine_source(source, propose, review, max_attempts=...): optional bounded source-snapshot refinement. SourceReplacement identifies location, proposed source, relation and clarity reason. SourceReview records independent host clarity and preservation dispositions with evidence; acceptance requires IMPROVED and PASS. Returns accepted source, attempt history, count and an explicit OPEN stopping reason. It does not certify host evidence or perform file, repository or workflow operations.

VERIFIED means agreement with all supplied observations covering the declared finite domain, not unrestricted mathematical equivalence, independent validation of the target observations or recovery of a unique mechanism. All equivalent surviving candidates are returned. OPEN represents missing observations or exhausted proposal budget; EXHAUSTED means no consistent candidate in the declared space. Malformed input or evaluator errors raise exceptions rather than being treated as disproof. Do not execute untrusted evaluators. Candidate generation is bounded; the proposal budget does not bound all filtering or evaluator cost. No automatic grammar expansion is implemented.

The new discovery functions use standard-library Python 3.10-compatible syntax. The predecessor self-test retains its own 3.12 requirement. Neither API depends on GitHub or another tool at runtime.

`load_bearing_closure` realizes declared finite reachability; `discover_finite` realizes bounded evidence filtering; `minimax_query` realizes the finite minimax rule. The ideal full-portability predicate has no qualified total evaluator.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Show Me The Math/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_evaluator_cannot_replace_frozen_observations`, `test_validation_and_error_propagation` | OPEN — Frozen observations and validation protected; evidence truth and family discovery remain open. |
| Show Me The Math/I02 | [§5](#5-mathematical-model) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_generic_and_minimax` | OPEN — Finite discovery and minimax rule checked; semantic mathematical model choice remains open. |
| Show Me The Math/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_partial_observations_and_nonidentifiability` | OPEN — Nonidentifiability retained; wider observation-provider adequacy remains open. |
| Show Me The Math/I04 | [§11](#11-verification-and-evidence) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_all_125_targets_against_independent_polynomial_oracle` | OPEN — Independent polynomial oracle covers declared family; unrestricted family coverage remains open. |
| Show Me The Math/F01 | [§4](#4-mathematical-foundations) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_malformed_declarations_do_not_pass` | OPEN — Declared mathematical admission fails closed; historical formal carriers remain to reconcile. |
| Show Me The Math/F02 | [§5](#5-mathematical-model) | `Tools/show_me_the_math.py`: `load_bearing_closure, assess` | `Tests/test_show_me_the_math.py`: `test_graph_closure_against_independent_oracle` | OPEN — Bounded graph closure checked; structural mathematics beyond declared graph remains open. |
| Show Me The Math/F03 | [§6](#6-mathematical-justification) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_all_125_targets_against_independent_polynomial_oracle` | OPEN — Finite oracle checks polynomial recovery; distinguish theorem proof from empirical qualification. |
| Show Me The Math/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/show_me_the_math.py`: `discover_finite, discover_polynomial, assess` | `Tests/test_show_me_the_math.py`: `test_outside_family_and_budget` | OPEN — Out-of-family and budget limits tested; generalization to arbitrary models remains open. |

## 11. Verification and evidence

**Bounded execution receipt (CPython 3.13.5).** All six existing discovery tests passed, including the independent 125-polynomial oracle. The cross-tool test discovers the doubled pair-count polynomial (0,-1,1) on actual Multi-Object runs for n=3 through 10. This establishes finite-domain agreement only, not general mathematical completeness. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt.

### Standalone bootstrap acceptance obligations (not executed)

Apply SMTM to Goal and Architect using the same protocol: pin the source authority; recover the actual mathematical objects, not names; compare competing expressions under explicitly matched assumptions; locate undefined symbols and counterexamples; show a bounded verification witness; return what remains OPEN. Include a pair of mathematically equivalent expressions, a similarly named inequivalent model, an unknown provider, an incomplete source universe and a source whose retirement would break an evidence dependency. Test whether an independent reader can reconstruct the stated bounded operator from the package. The [Take-5 recovery anchor](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/integration/CURRENT_SHOW_ME_THE_MATH.md) verifies only its predecessor's declared structural/isolated-process behaviour; it explicitly records that named equivalence tests were not executed by the generic checker. Its general mathematics already redirects to this specification; historical integration evidence is not a second standalone authority.

### 11.1 Required qualification tests (not yet executed in this repository)

The dedicated test module Tests/test_show_me_the_math.py now covers the bounded discovery API. Remaining full qualification requires the following tests:

- Finite graph reachability against an independent oracle; transitive/dangling dependencies, duplicate edges, self-loops, deep graphs, empty and incomplete roots, invalid types and missing definitions.
- Semantically invalid definitions despite graph closure, justified recursive definitions versus unjustified cycles, inconsistent assumptions, unknown kinds, unverified obligations and invalid non-applicability witnesses.
- Fabricated provider flags, absent or wrong realizers, failed initialization, missing or named-but-unexecuted equivalence checks, failing behavioural comparison, and empirical evidence misrepresented as universal proof.
- Currentness and provenance conflict, deterministic projection, equation-only output versus full package, no hidden context or repository dependency, and compatible Python versions.
- Candidate generation and selection on a bounded domain with known answers, counterexample-driven refinement, incomplete evidence, budget exhaustion, incomparable alternatives and repeatable results.
- Self-application and fresh-environment execution; representative PD, GOAL, Architect and MultiObject targets with separately defined protected observations and negative controls.

For each test identify the exact claim, input, oracle, actual result and scope. Benchmark graph size and reachable density, verification workload, candidate count, memory and time; do not invent numerical acceptance thresholds before a baseline and task budget exist.

### 11.2 Historical evidence and known failure modes

Take-5 reported successful fresh-environment execution of its single portable module and hidden-dependency negative tests, with historical validation runs 36256766753 and 36256766706 (see recovery anchor). Those witnesses concern the predecessor and do not establish semantic completeness or qualification of Personal-Tools v2. The previous self-package uses declared evidence fields; a successful structural self-assessment cannot independently prove the contract it describes.

The campaign and subsequent MT audit distinguish a validated plan from an executed semantic tool, traversal from execution, a portable self-test from a campaign-specific run, a written report from a report derived from actual runtime output, a commit from validated runtime evidence, and relative artifact completion from execution truth. Preserve these distinctions in results rather than require the predecessor's campaign machinery.

The legacy System Center records multiple historical generations and seven definition-level closures. Its generated view is not a source of mathematical authority and does not establish runtime availability, evidence completeness or global maximality. The Goal display run and Sigma/router recovery are examples of projection and target-identity discrimination; they are not proofs of a universal discovery algorithm.

A bounded evidence-invariance regression changes the caller's observation mapping from inside an evaluator whose numeric return remains deterministic. The verifier must still filter, verify and report against the values admitted at invocation start. This witnesses preservation of the finite evidence basis, not trust in arbitrary evaluator code.

No full runtime qualification, performance benchmark, formal proof of unrestricted discovery completeness or release qualification is asserted by this document.

### 11.3 Bounded mathematical discovery experiment

A transient standard-library Python experiment, executed in the ChatGPT Python environment during the v3 research, tested the finite elimination law independently of the current repository implementation. It used exact integer arithmetic; no external APIs, libraries or network were needed. This is a reproducible algorithm witness, not a test of the repository module.

Candidate family: p(x)=a+bx+cx² with a,b,c in {-2,-1,0,1,2}; 125 candidates. Domain: the seven integers from -3 to 3. Initial evidence: target output at x=0. Candidates are ordered by number of nonzero coefficients, then sum of absolute coefficients, then lexicographic coefficient tuple. On each proposal, check the seven domain points in ascending order and filter the surviving space by the first counterexample. A candidate passing all seven points is verified only for that domain. The following minimal reference pseudocode specifies the experiment:

    V = [p for p in G if p(0) == target(0)]
    repeat up to budget:
        if V empty: return EXHAUSTED
        p = first(V)
        bad = first x in D with p(x) != target(x), or NONE
        if bad is NONE: return VERIFIED(p)
        V = [q for q in V if q(bad) == target(bad)]
    return EXHAUSTED if V empty else OPEN

Observed results:

| Case | Result |
|---|---|
| Target x²+1 | VERIFIED (1,0,1); first candidate (1,0,0) fails at -3; 25 surviving candidates reduced to 1 |
| Each of all 125 in-family targets | 125/125 verified with exact original coefficient tuple; at most 2 rejection/filter steps per target |
| Target x³ | EXHAUSTED within the declared quadratic family; 25 candidates reduced to 0 at -3 |
| Target x²+1, zero proposal budget | OPEN |

Distinct quadratic polynomials cannot agree at three distinct points unless their difference is the zero polynomial; this explains identifiability of coefficients in the experiment. The verifier nevertheless checks all seven declared points. No runtime benchmark or general discovery-completeness claim follows. Minimax query selection, proof generation, automatic grammar expansion and open-ended semantic recovery were not tested. Retain this experiment as a reproducible acceptance case for the next implementation, including an additional deliberately underdetermined one-point observation case.

### 11.4 Implementation test evidence

The five dedicated discovery tests passed in a local CPython 3.13.5 environment, running the identical new discovery-function source and test source separately from the unchanged predecessor body. They cover all 125 quadratic targets against an independent direct polynomial oracle, candidate exhaustion, zero proposal budget, partial observations, nonidentifiability, generic discovery, minimax selection, input validation and evaluator error propagation. The full combined module, legacy status changes, existing repository test suite, Python 3.10 compatibility and fresh-chat distribution have not been executed in this test environment; qualification remains OPEN. The bounded verification result does not certify full portability.

### 11.5 Native self-application receipt (CPython 3.13.5)

Source basis: [native implementation blob 9052abf8234a23f6df32870049aa0477e90c5203](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Reasoning/Tools/show_me_the_math.py), independently matched by Git blob SHA-1 to the retrieved Personal Tools v1.1 ZIP; test module blob 823894e5bbaeef2920777bc37972817469984f07. Executed in ordinary ChatGPT Python after extraction; the full existing suite passed 57/57. No GitHub Actions or Work Mode was used.

Use discover_finite with candidates tuple((a,) for a in range(16)), domain tuple(range(16)), evaluator lambda p,x: int((x & p[0]) == p[0]), and independent target observations {x: int(x == 15) for x in range(16)}. Observed results:

| Evidence | Native result | Surviving masks |
|---|---|---|
| All 16 contexts | VERIFIED; 16 proposals, 15 counterexamples | 15 |
| Four single-missing-region controls | OPEN (incomplete domain) | 15 |
| Controls 7, 11, 13 only | OPEN | 14, 15 |
| All-positive context only | OPEN | 0 through 15 |

minimax_query returned (7,8), matching §6.4. These witnesses test the finite discovery and discrimination mathematics on SMTM's own Boolean projection, not the semantic truth of Δ, Ω, Φ or Ξ.

Independently enumerated every directed graph on three labelled vertices (2^9 = 512, including loops) and every root subset (2^3 = 8). Compared load_bearing_closure against a separate reflexive Floyd–Warshall reachability oracle: 4096/4096 exact agreements. This is an exhaustive finite reachability witness, not evidence that arbitrary declared roots or definitions are semantically adequate.

Negative controls on the native legacy assessment: SELF_PACKAGE gives STRUCTURAL_PASS and surface_value returns None. Replacing its root definition with None gives STRUCTURAL_PASS; replacing its root list with an empty list also gives STRUCTURAL_PASS. In both cases complete is False. The latter observations expose declaration-validation gaps, not a false full certification. Empty roots can be legitimate for some claims; the nonempty self-package's declared root set cannot be removed without a claim-relative coverage witness. Do not mechanically reject all empty roots. The malformed definition needs typed admission diagnostics in any successor checker. No change to the predecessor code or its certification boundary is made by this mathematical refinement.

Disposition: finite conjunction discrimination, finite graph reachability and bounded native self-application witnessed; complete root/obligation coverage, sound semantic evidence admission, actual provider/realizer/protected-equivalence verification, general candidate-language development, Python 3.10 execution and independent fresh-chat qualification remain OPEN. The full ideal self-application is not certified.

### Native declaration-validation refinement

The reachable dependency graph now validates roots and dependency sequences as finite lists or tuples of nonblank strings, and reachable definition rows as mappings with explicit dependency sequences. Malformed declarations produce structural failure and explicit definition errors; direct closure rejects them. Empty roots remain admissible as declarations, not proof of complete coverage. Cycles terminate under finite reachability but require separate semantic justification. The structural indicator incorporates these errors, while full certification remains OPEN. The updated native module passed the integrated 62-test suite; all 4,096 three-node graph/root combinations agreed with an independent reachability oracle.

### Ten-cycle native self-refinement receipt

Starting from commit `9916beaf025eb334983df8bd3aa49a0d41245857`, the native `refine_source` entry point ran ten host-reviewed attempts over the latest accepted source with a budget of ten. Seven accepted, three rejected for lack of clarity gain. Each accepted attempt passed the existing dedicated suite and bounded before/after comparisons of outputs and exceptions.

| Cycle | Mathematical object | Disposition | Comparisons |
|---|---|---|---:|
| 1 | Graph fixed point: mark reached vertices at frontier admission | Accepted | 4101 |
| 2 | Witness-qualified obligation discharge | Accepted | 140 |
| 3 | Initial evidence domain inclusion | Accepted | 2000 |
| 4 | First counterexample in ordered domain | Accepted | 2000 |
| 5 | Lexicographic support cardinality and L1 norm | Accepted | 100 |
| 6 | Expected and observed frame set inclusion | Accepted | 576 |
| 7 | Aggregate evidence precedence | Accepted | 576 |
| 8 | Horner recurrence versus direct polynomial sum | Retained existing | 0 |
| 9 | Relative uniqueness predicate | Retained existing | 0 |
| 10 | Source acceptance conjunction | Retained existing | 0 |

Total: 9493 bounded comparisons. Final scoped suite: 53 tests passed; standalone self-assessment exited successfully. Tested source blob: `30659a9f08e266cd095852e17b3a03d219adbf7d`. The host's clarity judgments are not mathematical proofs; the campaign ends OPEN at its attempt budget. The graph change preserves reachable symbols and declaration diagnostics for ordinary declared graphs; traversal order is internal and not promised for side-effectful mappings. No unrestricted equivalence or search-completeness claim follows.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

Open-ended semantic discovery may require host work; bounded checking is not full discovery or portability qualification.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Compare these approaches on identical target contracts:

- Structural checking: inexpensive, deterministic and independently useful, but insufficient for mathematical discovery or certification.
- Typed symbolic representation with executable or proof-backed obligations: makes definitions and witnesses explicit; requires a justified representation, evaluator and coverage discipline.
- Bounded candidate search with counterexamples: useful where the search domain and test oracle can be formalized; limited by the search basis and budget.
- Host-assisted mathematical research plus independently executable verification: supports open-ended targets now; its host-dependent steps remain distinct from executable computation.

The proposed greenfield architecture is the last approach with bounded typed candidate generation, exact version-space filtering and independently witnessed verification as the initial computable discovery method. Extend the supported candidate languages only when evidence justifies the new scope. Host reasoning is not assumed inherently necessary. Use the simplest effective representation for each target. The predecessor CTIR and typed functional-system IR are alternatives and research evidence; adopting either requires a demonstrated preservation/efficiency gain. A canonical semantic source with deterministic projections is preferred over independent duplicate authorities.

Open research: root and obligation completeness; semantic validation for arbitrary representations; admissible recursive definitions; proof and counterexample generation; candidate-space construction and termination; protected equivalence for partial, stochastic or interactive behaviour; sound evidence admission; and the limits of general automated formalization. Distinguish a counterexample or impossibility theorem with stated assumptions from a missing implementation or unresolved research question.

<a id="recovered-specialized-formal-search-jobs"></a>

### Recovered specialized formal search jobs

Three proposed target-specific formal discovery jobs refine the candidate-language method, not a new general-purpose tool. (1) Minimal obstruction: given typed X, property P and a strict reduction/predecessor relation ≺, identify CE={x∈X:¬P(x)} and the minimal frontier {x∈CE: no y∈CE with y≺x}. Require a failure witness and adequate predecessor coverage/minimality evidence for each returned object; a generic counterexample is insufficient. (2) Local-to-global characterization: seek C from structurally simpler or local data such that G(x)⇔C(x) on a declared class. Require both implications, a noncircular C that neither calls G nor simply encodes equivalent exhaustive witness search, and justified structural/locality/cost gain. Pairwise agreement is not a global theorem. (3) Tractability frontier: type structural subclasses (including nested X0⊆X1⊆…⊆X where appropriate); record proved algorithmic upper/lower and parameterized bounds, maximal supported tractable/FPT regions and adjacent hardness/reduction witnesses. Explicitly distinguish unsupported boundary cases from proved hardness; no claim of globally complete classification. The formal discovery method can investigate each job while target-domain definitions and proofs remain with the mathematical owner. Solve or Raise the Ceiling may use admitted results, without acquiring proof authority. General discovery, complexity comparison and verification remain OPEN.

Historical research provenance: [capability 4](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-4), [capability 8](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-8), [capability 12](https://github.com/thytabakman-jpg/Reaserch/blob/7d40ecfecd84fa4bf86fcae5ec2709ae8dabe2c8/Tool%20Research%20Transfer%20v1.md#yaml-capability-12). The source excerpts preserve the original distinctions and exact source locations. These are bounded research refinements, not claims of implementation or complete qualification.

## 13. Sources and provenance

The following immutable source revisions preserve the original mathematics, historical records and architecture alternatives. The relevant findings are synthesized in the sections above; complete historical campaign content and the mathematical specifications of other tools remain at their original owners. Personal-Tools owns general SMTM mathematics; source-system-specific integration and independent historical evidence remain distinct. Retired general definitions remain recoverable at their pinned historical commits.

- [Recovery anchor and appended portability/self-hosting audits](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/integration/CURRENT_SHOW_ME_THE_MATH.md): relevant to §§2–5 and 7–8: exact-use closure, compact display, external host boundary.
- [Portable mathematical object contract](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/architecture/PORTABLE_MATHEMATICAL_OBJECT_CONTRACT_001_2026-09-26.md): §§3–5: generic carrier and kind-indexed obligations.
- [Mathematical colouring](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/integration/CURRENT_MATHEMATICAL_COLORING.md): §§2–4: exact-use evidence, identity/currentness and fail-closed presentation; shared historical renderer not imported.
- [Full tool mathematical identity contract](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md): §4: predecessor tool-specific package specialization, not a mandatory new architecture.
- [Goal/problem/solution display run](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/artifacts/show-math/GOAL_PROBLEM_SOLUTION_RUN_001_2026-09-26.md): §3: equation-only projection and display-versus-portability distinction.
- [Sigma/router recovery](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/artifacts/show-math/SIGMA_ROUTER_EQUATION_RECOVERY_001_2026-09-27.md): §11: example of distinguishing similar symbols and recovering a target equation without promoting unrelated candidates.
- [Full-system campaign](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/artifacts/full-system-campaign/FULL_SYSTEM_SHOW_ME_THE_MATH_CAMPAIGN_REPORT_001_2026-09-26.md): §11: separation of configured, host-bound and native evidence.
- [Campaign audit](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/artifacts/full-system-campaign/MT_AUDIT_PRIOR_CAMPAIGN_SUMMARY_003_2026-09-26.md): §11: plan, execution, report and runtime witness distinctions.
- [Legacy campaign audit copy](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/System-Wide%20Experiments/System%20Campaigns%20and%20Audits/Take-5%20Campaign%20Records/artifacts/Take-5%20Full%20System%20Campaign/MT_AUDIT_PRIOR_CAMPAIGN_SUMMARY_003_2026-09-26.md): Content identical to Take-5 audit at the reviewed heads; provenance retained, no second authority.
- [Consolidated execution records](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Tool%20and%20System%20Research/ImprovementCore/runs/Show%20Me%20the%20Math%20ImprovementCore%20Execution%20Records%20v1.md): §11: five original reports/reconciliation records; historical claims retained at source.
- [Consolidated System Center mathematics](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md): §§4–6,11: three historical generations, recursion, residuals and examples of other tools; not the generic tool definition.
- [System Center 003](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/SHOW_ME_THE_MATH_SYSTEM_CENTER_003_2026-09-26.md): §11: generated, non-authoritative CTIR view; seven definition closures do not establish runtime closure.
- [Role Core IR 001](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/ROLE_CORE_CANONICAL_TRANSLATION_IR_001_2026-09-26.md): Historical design superseded by 002; preserve original provenance.
- [Role Core IR 002](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/ROLE_CORE_CANONICAL_TRANSLATION_IR_002_2026-09-26.md): §§4,9–10: one canonical semantic representation and deterministic projections; candidate, not adopted universal IR.
- [Typed functional system IR candidate](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/TYPED_FUNCTIONAL_SYSTEM_IR_CANDIDATE_001_2026-09-26.md): §12: alternative typed algebra and compilation architecture; not a dependency.
- [Recovered PD/Sigma pair](https://github.com/thytabakman-jpg/Reaserch/blob/53c7582d70da655665c22519f0d83b83e728a8f0/Shared%20Tool%20System/Mathematics%20and%20Capabilities/Core%20System%20Mathematics/architecture-v2/RECOVERED_MATH_PAIR_CHEAP36_SIGMA_001_2026-09-27.md): §5: characteristic equation; PD mathematics remains owned by PD.

- [Predecessor portable Python implementation](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/runtime/show_me_the_math_portable.py): source blob f61c0930f2af984aad1352ae6df7f57af01edcaf.
- [Predecessor self-hosting regression](https://github.com/thytabakman-jpg/Take-5/blob/c6ad461d1e0ca51a495d7e6aea7d19cc37d61c6a/tests/test_show_me_the_math_self_hosting.py): historical execution evidence.
- [Personal-Tools specification v1](https://github.com/thytabakman-jpg/Personal-Tools/blob/f5645ba6a3d957a1b944bf9dc72bf86dc9cc8ebc/Documentation/Show%20Me%20The%20Math%20Specification%20v1.md): prior greenfield specification, preserved in Git history.
- [PD specification](PD%20Specification.md), [Goal specification](Goal%20Specification.md), [Architect specification](Architect%20Specification.md), [Multi-Object specification](Multi-Object%20Specification.md): separate target definitions and optional collaborators.
- [Core](../Core.md) and [Tool Documentation Standard](../Tool%20Documentation%20Standard.md): responsibility and admission standards.

- [Legacy recursive display equation (migration basis)](https://github.com/thytabakman-jpg/Reaserch/blob/4a957e8f140df06e4e7701aa7d543fcc4e97deb8/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md): §5.8; the mathematical projection is not a portability proof. [Take-5 recovery anchor at migration basis](https://github.com/thytabakman-jpg/Take-5/blob/6dcb4f62007e361dba70dbb1eaddf00531dfd841/integration/CURRENT_SHOW_ME_THE_MATH.md): §§2–5, 11.

- [Legacy interface contract, project copy](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/SHOW_ME_THE_MATH_INTERFACE_CURRENT.yaml) and [shared copy](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Shared%20Tool%20System/Controllers%20and%20Runtime/ImprovementCore/tool-ecosystem/SHOW_ME_THE_MATH_INTERFACE_CURRENT.yaml): §5.9; historical recognition, presentation, portability and open coordinates. [Legacy resolver](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Shared%20Tool%20System/Controllers%20and%20Runtime/Runtime%20Implementations/Reaserch%20Runtime/runtime/show_me_the_math_interface.py) and [earlier package contract](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Shared%20Tool%20System/Controllers%20and%20Runtime/Runtime%20Implementations/Take-5%20Runtime%20Snapshot/runtime/show_me_the_math_contract.py): historical matching and admission behaviour. No new runtime implementation or validation is claimed.

### External mathematical research

- Rajeev Alur et al. (2013), [Syntax-guided synthesis](https://dspace.mit.edu/entities/publication/bf74e326-5c4c-4a29-867a-cb0bd67fcc9f): grammar-constrained candidates and logical correctness specification; supports §5.4.
- Armando Solar-Lezama, [Counterexample Guided Inductive Synthesis, lecture 10](https://people.csail.mit.edu/asolar/SynthesisCourse/old_htms/Lecture10.htm): counterexample refinement; supports §5.5.
- Abate et al. (2018), [Counterexample Guided Inductive Synthesis Modulo Theories](https://www.repository.cam.ac.uk/items/e0f2aa2a-af2b-4b9b-9429-6ff0a99a3559): theory-assisted synthesis as a future alternative, not a dependency.
- [Introduction to Theoretical Computer Science: Universality and uncomputability](https://introtcs.org/public/lec_08_uncomputability.html): halting and Rice's theorem; supports the explicit limitation in §6.3.
- [Personal-Tools specification v2](https://github.com/thytabakman-jpg/Personal-Tools/blob/1f74667dc37b3dc4749264886f27bf3c9e013709/Documentation/Show%20Me%20The%20Math%20Specification%20v2.md): prior consolidated specification.


## Finite semantic hypothesis filtering

`infer_finite(candidates, observations, predict, identity=...)` filters a finite candidate language against explicit observations. `predict(candidate, observation_id)` returns a predicted string or `None` when the candidate does not determine that observation. The result retains surviving candidates, eliminated candidates with counterexamples, and unresolved predictions. `UNIQUE_RELATIVE` requires exactly one surviving candidate, at least one observation, and a prediction for every supplied observation. It is not proof that the candidate is true or that the declared candidate language is exhaustive. Empty evidence, unresolved predictions, or multiple survivors remain OPEN; no survivors returns EXHAUSTED.

## Optional application: semantic motion and geometric fidelity

Translate a visual claim into explicit geometric or time-dependent invariants before choosing a numerical check. Separate invariant centre or orientation, symmetry, direction, scale, phase, speed, easing, endpoint continuity, and spatial/label clearance where relevant. Compare forward and reverse paths against their own specified endpoints and interruption conditions; compare equivalent representations on the same input rather than assuming matching output. Use assess_render_trace with actual measured observations and declared bounds; do not invent frame samples or universal animation durations. A mathematically valid trace does not establish instructional meaning. Pedagogy owns that review, including its optional directional learning-journey audit. This guidance introduces no new native mathematics operation.
