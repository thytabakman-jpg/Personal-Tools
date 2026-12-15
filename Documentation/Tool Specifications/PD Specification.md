# PD and PDAudit Specification

## Practical orientation

**Question:** Which distinctions change the declared result?

**Example:** If a result depends only on the first coordinate of a two-coordinate case, the second may be irrelevant on that finite domain. Collapsing result classes loses a meaningful distinction.

**Native starting points:** `Tools.pd.run_pd`, `Tools.pd.run_pd_audit`, `Tools.pd.minimal_sensitive_sets`.

**Inputs:** Finite cases, result map, equivalence relation and representations.

**Interpretation boundary:** RELATIVE_CLOSE is bounded to the admitted domain and representation.

**Transfer exercise:** Could a coordinate found irrelevant become relevant after adding a case?

**Related tools:** Show Me The Math formalizes the frame; Multi-Object studies joint relationships. These are optional routes, not required invocations.


Version: 2.5 | Status: initial greenfield design; combined native reference candidate, full qualification OPEN.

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

PD (result-sensitivity analysis) with PDAudit as the coverage-aware extension.

### 1.2 Purpose and problem

Distinguish result-changing coordinates from representation variation and expose representation collapse.

### 1.3 Governing goal and goal type

An admitted case domain and result/representation maps; recover quotient classes, fibers and inclusion-minimal distinguishing supports under the declared equivalence; PDAudit additionally reports scoped coverage evidence. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

The user's question determines the result map and scope; a representation's intrinsic semantics cannot be inferred from the user's preferred conclusion.

### 1.5 Roles and responsibilities

Own quotient and sensitivity calculations; PDAudit adds audit controls; host supplies semantic cases, result meaning and coverage witnesses (§9).

### 1.6 Scope and applicability

Fixed admitted domain, valid equivalence and named representation maps; expanded-domain discovery is a separate claim.

### 1.7 Non-goals and ownership boundaries

Does not certify universal sensitivity or coverage from a fixed case frame; normalization and governance are distinct operations.

### Contract detail and recovered foundations

PD identifies result-changing distinctions relative to a fixed, admitted case domain, result map and result equivalence. PDAudit extends the same evaluation with case/representation coverage and audit controls. Maintain one intellectual home and one module with two public operations. PD alone is useful as a mathematical primitive; the current PDAudit necessarily calls PD. No claim that all possible historical variants are equivalent.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 1. Frozen job

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “1. Frozen job”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Solve the mathematics of the DIFFERENTIATE operator before using it as a reference operator for the rest of the operator basis.

The target is not causal attribution. It is contrastive, target-relative localization of which represented differences distinguish materially different result classes, plus the stronger question of which coordinate sets globally determine the result class.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 1. Closure decision

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “1. Closure decision”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Pass 001 left six items OPEN. This pass separates operator mathematics from computational,
representation-family, and historical-protocol questions and closes the mathematics that
belongs to DIFFERENTIATE itself.

The fixed-frame deterministic operator is now characterized by the cross-result support
hypergraph H_lambda. Its local contrasts, global determining sets, representation
adequacy, and coordinate-isomorphism invariants follow from that object.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 6. COMPARE / DISCRIMINATE reduction

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “6. COMPARE / DISCRIMINATE reduction”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

The candidate COMPARE/DISCRIMINATE operator was:

Disc_K(A) = {d : exists a,b in A, d(a) not≈ d(b), and d admissible}.

This contains two jobs:

1. candidate discriminator GENERATION;
2. result-sensitive discrimination/localization.

When the discriminator family D is supplied, define representation

lambda_D(a) = (d(a))_{d in D}.

Then DIFFERENTIATE on lambda_D returns exactly which discriminator supports separate
material result classes and which subsets globally determine them.

Therefore:

THEOREM 8 — DISCRIMINATION REDUCTION
COMPARE/DISCRIMINATE is not an additional core operator when its job is to localize
which supplied discriminators distinguish target result classes. It reduces to
DIFFERENTIATE after discriminator generation.

The operation that invents new discriminators belongs in G, not O.

A generic comparison whose requested output is an ordering, distance, relation graph, or
other non-result-sensitivity object does not reduce to DIFFERENTIATE merely because it
compares things. That belongs to another typed operator.

Disposition: remove COMPARE/DISCRIMINATE as a separate core-operator candidate in the
specific sense proposed by TOOL_LAYER_AND_CORE_OPERATOR_AUDIT_001.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 7. Historical PDAudit reconstruction

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “7. Historical PDAudit reconstruction”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

PDAudit 1.1 fixed-frame return:
<R_T, Fib_rho, {<lambda,MinSens_lambda>:lambda in Lambda}, kappa_A,kappa_Lambda>.

DIFFERENTIATE supplies R_T/Fib_q and, for every admitted lambda, H_lambda and MinSens.
The frame/control layer supplies kappa_A and kappa_Lambda and preserves OPEN frame
coordinates.

Therefore the fixed-frame PDAudit 1.1 mathematical behavior is reconstructed by:

K(frame/admission/equivalence/representation family)
+ O(DIFFERENTIATE)
+ C(OPEN/admission/provenance as applicable).

The dynamic historical audit system is not reducible to O alone because it also performs
discovery, representation generation, recursion, challenge, state update, and routing.
That is expected under the K,S,O,G,M,C,R architecture and is not an incompleteness in
DIFFERENTIATE.

Thus the operator reconstructs the mathematical fixed-frame PDAudit core without claiming
to reconstruct the whole historical tool as one primitive.

### Recovered foundation: NAMING — Current terminology

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/NAMING.md), section “Current terminology”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### PD

PD is the internal placeholder name for the umbrella research program.

Current program structure includes at least two related but nonidentical research objects:

1. formal determinacy / faithful determination;
2. dynamic audit / protocol theory.

PD may also appear as a historical label in source artifacts. A historical occurrence does not by itself establish that PD is the name of one formal predicate.

#### ED

ED is current mathematical shorthand for extension determinacy in a fixed formal frame.

\[
ED(F)
\iff
\forall b\in K\;|\Phi_b|=1.
\]

Equivalently:

\[
ED(F)\iff EX(F)\land UN(F).
\]

ED is not the current name of the whole research program.

#### Faithful determination

Faithful determination is broader than bare ED.

Bare extension uniqueness does not by itself establish:

- source fidelity;
- licensing;
- attribution;
- successful definition under a declared task;
- absence of supplementation.

Do not silently substitute ED for faithful determination.

#### PDAudit

PDAudit names the fixed-frame result/sensitivity audit family and its historical versions.

PDAudit is part of the PD program. It is not synonymous with ED.

#### Dynamic PD audit / protocol theory

The dynamic audit project studies how inquiry discovers, preserves, transforms, tests, and reports result-relevant variation across changing targets, representations, alternatives, grounds, and audit histories.

It is related to fixed-frame ED and PDAudit but is not identical to either.

#### Adjudicative Adequacy

"Adjudicative Adequacy" is retained as a historical project/paper title and provenance label.

It is not the preferred current umbrella name.

Historical filenames and citations containing this title remain unchanged for provenance integrity.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

Correct quotient/fibers, minimal supports and representation collapse, with audit-specific coverage where claimed.

### 2.2 Completion and reopening criteria

Recompute on changed frame, maps or equivalence; missing/invalid frames preserve OPEN; coverage qualification is separate.

### 2.3 Constraints

Admitted cases, valid equivalence and explicit audit evidence.

### 2.4 Invariants

Preserve raw results, frame-relative semantics and zero-yield evidence.

### 2.5 Optimization objectives

Inclusion-minimal supports are a mathematical property, not a global optimization of the user's task; efficiency gains must preserve the result.

### 2.6 Authority and gates

Audit controls and evidence license only the scoped claims they witness; no separate mutation authority.

### Contract detail and recovered requirements

Recover the quotient result classes, fibers, minimal result-sensitive coordinate supports and representation collapse on the declared domain. Preserve OPEN for missing frame or invalid equivalence. Keep raw evaluation distinct from normalization and governance, retain zero-incremental-yield evidence, and do not imply global coverage from a fixed frame. Audit evidence must actually witness its claims.

### Recovered PD source: FORMAL_CORE — 5. Licensed source closure and anti-supplementation

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “5. Licensed source closure and anti-supplementation”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Recovered source-closure state:

\[
E_0=
\langle
B,\Gamma_B,f,t,\tau
\rangle.
\]

A transformation is licensed relative to bearer/source \(B\) when

\[
\boxed{
L_B(E,E')
\iff
\operatorname{Cert}_B(E,E')
\land
\operatorname{Pres}_B(E,E').
}
\]

The preservation condition is

\[
\boxed{
\operatorname{Proj}_{V_B\cup\{\tau\}}
\operatorname{Mod}(E')
=
\operatorname{Proj}_{V_B\cup\{\tau\}}
\operatorname{Mod}(E).
}
\]

Recovered certificate families are

\[
N,D,F,R,C,
\]

where \(N\) is semantic/notational normalization, \(D\) deductive consequence, \(F\) factual instantiation, \(R\) source/index resolution, and \(C\) uniform compilation/execution without adding a cutoff, selector, priority rule, or premise.

Licensed closure is

\[
\boxed{
Cl_L(E_0)
=
\left\{
E_n:
E_0L_BE_1\cdots L_BE_n
\right\}.
}
\]

The recovered target-preservation result is

\[
\boxed{
E'\in Cl_L(E_0)
\Rightarrow
Comp_\tau(E')=Comp_\tau(E_0).
}
\]

Therefore

\[
\boxed{
|Comp_\tau(E_0)|>1
\land
|Comp_\tau(E_M)|=1
\Rightarrow
E_M\notin Cl_L(E_0).
}
\]

A later mechanism \(M\) can make an augmented system determinate, but the resulting determinacy is attributable to \(B+M\), not retroactively to \(B\).

The internal formal criterion for every admissible \(\operatorname{Cert}_B\) certificate remains open. The preservation and anti-retroactive-attribution results above do not depend on closing that taxonomy.

### Recovered PD source: FORMAL_INVENTORY — C. Application, supplementation, licensing, and attribution

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “C. Application, supplementation, licensing, and attribution”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-ATTR-001 — Target-conservative application

Job: formalize application that exposes fixed classificatory content without changing the permitted target extensions.

Sources:
- `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_and_Hostile_Audit_v1.0.md`
- repaired `v1.1`

Status: RECOVERED

Earlier notation

\[
V_\alpha(D,f)=V(D,f).
\]

Repaired compatible-classification notation

\[
Comp_\alpha(D,f)=Comp(D,f).
\]

Open comparison: same job with changed ED representation.

---

##### FM-ATTR-002 — Classificatory supplementation

Job: represent added classificatory content that changes the target possibilities.

Sources: same family as FM-ATTR-001.
Status: RECOVERED

Augmented specification

\[
D\oplus\kappa.
\]

Earlier strict-narrowing form

\[
V(D\oplus\kappa,f)\subsetneq V(D,f).
\]

Repaired target-affecting form

\[
Comp(D\oplus\kappa,f)\neq Comp(D,f).
\]

Critical rescue pattern

\[
|Comp(D,f)|>1
\]

and

\[
|Comp(D\oplus\kappa,f)|=1,
\]

so

\[
ED(D\oplus\kappa,f)
\]

can hold while

\[
\neg ED(D,f).
\]

---

##### FM-ATTR-003 — Licensing predicate

Job: distinguish a licensed extension/closure step from supplementation.

Source: recovered 2026-09-21 PD conversation state; exact persistent source still to be pinned down.
Status: PARTIAL

Recovered form

\[
L_B(E,E')
\iff
Cert_B(E,E')\land Pres_B(E,E').
\]

Recovered consequence: when \(|Comp_\tau(E_0)|>1\) and later machinery yields a singleton, determinacy is attributable to \(B+M\), not automatically to \(B\).

Open task: recover exact definitions of \(Cert_B\), \(Pres_B\), and compatible-target closure.

---

### Recovered PD source: PROTOCOL — Governing success test

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Governing success test”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

The protocol earns its complexity only when a run or comparison does at least one of the following:

1. identifies a real defect that changes a research result, representation, inference, or permitted action;
2. preserves a real distinction that a simpler architecture would lose;
3. demonstrates that an existing audit operation or method is redundant and can be removed or subsumed.

A run that produces none of these is recorded as ZERO INCREMENTAL YIELD.

Repeated zero-yield stages are candidates for deletion from the protocol.

### Recovered PD source: PROTOCOL — Phase L — Evidence-sensitive analytic action eligibility

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase L — Evidence-sensitive analytic action eligibility”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Separate:

1. INTERNAL CASE — the analytic grounds that make an action, retirement, repair, or replacement a live candidate;
2. EXTERNAL DEPENDENCE CHECK — evidence about users, downstream systems, compatibility obligations, environment, or other facts that can defeat the action;
3. ANALYTIC ELIGIBILITY — the audit result after those grounds and dependencies are evaluated;
4. GOVERNANCE AUTHORIZATION — a separate external authority decision, not conferred by the audit.

Do not infer:

\[
\text{internally obsolete}
\Rightarrow
\text{licensed to remove}.
\]

When external dependence is result-sensitive and has not been checked, use the candidate analytic eligibility range:

\[
\mathcal L_a
=
\{\mathrm{ELIGIBLE},\mathrm{BLOCKED},\mathrm{OPEN}\}.
\]

OPEN prevents missing external evidence from silently becoming permission. ELIGIBLE does not itself authorize intervention.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 9. Causal-language prohibition

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “9. Causal-language prohibition”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

The definitions are observational/contrastive.

From

D in H_lambda

one may infer that an admitted pair with different result classes differs only on coordinates in D.

One may not infer, without an intervention/causal model, that changing D causes the result change.

Accordingly "result-sensitive" is safe only when explicitly defined contrastively. "Causal determinant" is not licensed by DIFFERENTIATE alone.

## 3. Inputs, outputs and state

PD takes cases, rho, approx, named representation callables and optional explicit empty-domain allowance. Returns status, result classes, fibers, minimal sensitive sets, differing-result pairs, collapse and OPEN residue. PDAudit takes the same frame plus optional kappa_cases and kappa_representations providers; returns base results and additional audit fields. Semantic case generation, result meaning and admissibility remain host inputs. Missing coverage callbacks do not establish coverage.

### Recovered PD source: PROTOCOL — Mandatory mathematical object-integrity preflight

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Mandatory mathematical object-integrity preflight”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

For any target containing load-bearing mathematics, formal notation, theorem claims,
equations, operators, quantified semantic objects, or mathematical representations, the
following gate is mandatory before PD or PDAudit may treat those objects as stable inputs:

[MATHEMATICAL_OBJECT_INTEGRITY_GATE_001_2026-10-06.yaml](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MATHEMATICAL_OBJECT_INTEGRITY_GATE_001_2026-10-06.yaml)

This promotes the function-first lesson from working research into a protocol invariant.

Required order:

[
oxed{
	ext{symbol/object census}
ightarrow
	ext{type}
ightarrow
	ext{domain/codomain}
ightarrow
	ext{identity/equivalence}
ightarrow
	ext{quantifier domain}
ightarrow
	ext{composition legality}
ightarrow
	ext{representation/witness audit}
ightarrow
	ext{PD/PDAudit}
}
\]

PD/PDAudit may inspect an uncertified object to diagnose the integrity defect, but they
must not use that object as a stable primitive for downstream determinacy, sensitivity,
factorization, proof, optimization, or closure claims.

A mathematical PD/PDAudit result is nonterminal when any load-bearing object has status
OPEN, BLOCKED, or CONFLICT in the integrity ledger.

Any material mathematical discovery invalidates integrity certification for that new
object and its affected dependency cone. Recursive PD, PDAudit, HF2, or other mathematical
continuation must recertify the affected cone before using the new object as a premise.

The historical failure pattern this prevents is:

[
	ext{symbol/word}
ightarrow
	ext{operate on it}
ightarrow
	ext{discover later what object it was}.
]

The required replacement is:

[
oxed{
	ext{type}
ightarrow
	ext{object}
ightarrow
	ext{domain/codomain}
ightarrow
	ext{identity/equivalence}
ightarrow
	ext{operation}
}
\]

No PD/PDAudit mathematical closure is valid without a receipt bound to the exact target
identity/version.

### Recovered PD source: PROTOCOL — Mandatory mathematical prerequisite-integrity preflight

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Mandatory mathematical prerequisite-integrity preflight”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

After Mathematical Object Integrity passes and before mathematical PD/PDAudit may close, run:

[MATHEMATICAL_PREREQUISITE_INTEGRITY_GATE_001_2026-10-06.yaml](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MATHEMATICAL_PREREQUISITE_INTEGRITY_GATE_001_2026-10-06.yaml)

Required scope:

- hidden assumptions and proof prerequisites;
- finite/infinite and formula/theory scope;
- existence, uniqueness, choice, and degenerate cases;
- representation and information-loss use;
- proof-to-prose exactness;
- source/novelty boundary when originality is claimed.

A PASS Object Integrity receipt is necessary but no longer sufficient for mathematical closure.

### Recovered PD source: PROTOCOL — Phase J — External acquisition separation

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase J — External acquisition separation”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

When the audit identifies a discriminating question that cannot be resolved from the currently available evidence, do not treat the answer as another inference step.

Record separately:

1. QUERY — the discriminating information request;
2. ACQUIRE — the externally obtained evidence packet and provenance;
3. INTEGRATE — the admissible state revisions licensed by the new evidence.

Acquisition can return no result, one result, conflicting results, or evidence admitting several interpretations.

Receipt of evidence does not itself authorize one integration.

When future audit behavior depends on what information can be obtained, the acquisition environment must be represented inside the declared admissible continuation basis. Acquisition is a load-bearing semantic job; the literal \(\Xi\) tuple is not yet established as its uniquely minimal representation.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 10. Repaired operator return

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “10. Repaired operator return”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For one admitted representation lambda define

Differentiate_K(D) =
<Q,
 Fib_q,
 H_lambda,
 MinSens_lambda/status,
 Det_lambda or its symbolic predicate,
 MinDet_lambda/status,
 kappa_lambda>.

For a family Lambda of admitted representations, return the indexed family and preserve representation-level OPEN states.

Computational materialization of H_lambda or MinDet_lambda is not required when infinite or intractable; symbolic predicates/certificates are valid representations of the mathematical object.

## 4. Mathematical foundations

The model assumes a finite admitted case domain A, result map rho, equivalence approx and representation lambda with coordinate index set I. Equivalence is validated over observed result values. Coverage maps are separate from the fixed-frame quotient.

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-03 — Necessity / sufficiency typing

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-03 — Necessity / sufficiency typing”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-CHAR-001 characterization regime
- FM-CHAR-002 structural family \(G_{\mathcal M,\tau}\)
- FM-SUFF-001 comparison regime
- FM-SUFF-002 regime-relative model-expansion ED

Job

Prevent unindexed necessity/sufficiency claims and state exactly which object/class/regime is quantified over.

Current relation hypotheses

- FM-CHAR-001 is the most abstract current typing layer.
- FM-SUFF-001/002 are a model-theoretic specialization suited to definability comparisons.
- FM-CHAR-002 is a research-program placeholder for substantive structural conditions, not itself a theorem.

Audit status: OPEN.

---

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 2. Typed object

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “2. Typed object”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Fix

D = <A,Y,rho,~_T,lambda>

where A is the admitted case set, rho:A->Y, ~_T is the target-relative result equivalence, and

lambda:A->Product_{i in I} Z_i

is an admitted coordinate representation.

Let

Q = rho[A]/~_T

and let

q:A->Q

be the quotient result map.

For a,b in A define the coordinate difference support

Delta_lambda(a,b) = { i in I : lambda_i(a) != lambda_i(b) }.

Define the cross-result support family

H_lambda = { Delta_lambda(a,b) : q(a) != q(b) }.

H_lambda is a hypergraph on I, allowing the empty edge.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 5. MinSens is local contrast, not global determination

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “5. MinSens is local contrast, not global determination”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

This is the main mathematical correction.

MinSens_lambda answers:

"What are the smallest represented difference-supports actually witnessed between some pair of materially different result classes?"

It does NOT answer:

"What smallest coordinate set is sufficient to determine the result class for every admitted case?"

Define S subseteq I to be result-determining when

lambda_S(a)=lambda_S(b) => q(a)=q(b)

for all a,b in A.

THEOREM 5 — TRANSVERSAL CHARACTERIZATION

S is result-determining
iff
for every D in H_lambda, S intersection D != emptyset.

Proof:
lambda_S(a)=lambda_S(b) iff S intersection Delta_lambda(a,b)=emptyset.
Therefore S fails to determine q exactly when some cross-result pair has a difference support disjoint from S.

Hence the globally determining coordinate sets are exactly the hitting sets / transversals of H_lambda.

Define

Det_lambda = {S subseteq I : for all D in H_lambda, S intersection D != emptyset}

and

MinDet_lambda = Min_subseteq(Det_lambda).

Then MinDet_lambda is the family of minimal global coordinate bases through which q factors.

This yields a duality:

MinSens_lambda = minimal cross-result difference edges.
MinDet_lambda = minimal transversals of the cross-result difference hypergraph.

The two are not interchangeable.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 7. Partition formulation

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “7. Partition formulation”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Let ker(q) be the equivalence relation

a ~_q b iff q(a)=q(b).

For S subseteq I let ker(lambda_S) be

a ~_S b iff lambda_S(a)=lambda_S(b).

Then

S in Det_lambda
iff
ker(lambda_S) subseteq ker(q).

So result determination is exactly partition refinement: the coordinate partition induced by S must refine the result partition.

Representation adequacy of the full lambda is the special case S=I.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 2. Infinite-coordinate existence

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “2. Infinite-coordinate existence”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Let H be the cross-result support family on coordinate set I.

MinSens exists exactly when H has inclusion-minimal members. No stronger unconditional
claim is possible.

MinDet is the set of inclusion-minimal transversals of H.

THEOREM 7 — FINITE-EDGE TRANSVERSAL EXISTENCE
If I is finite and emptyset notin H, then MinDet is nonempty.

Proof: I itself hits every nonempty edge. The finite poset of hitting sets therefore has
an inclusion-minimal member.

For infinite I, minimal transversals need not exist without extra conditions. This is not
a defect in the operator; it is a legitimate OPEN/NO_MINIMUM state. The operator returns
the determining-set predicate Det even when MinDet has no member.

Thus the exact semantics are total at the predicate level and partial only at the
minimal-basis projection.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 4. Representation morphisms

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “4. Representation morphisms”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

A representation morphism from lambda on I to mu on J is result-faithful when there is a
map h:lambda[A]->mu[A] with mu=h o lambda and equality of mu-values does not identify
different q-classes beyond the declared comparison.

Three levels must be distinguished.

#### 4.1 Coordinate isomorphism
Coordinate bijection plus coordinatewise injective relabeling preserves support
hypergraphs up to vertex renaming. Therefore MinSens and MinDet are invariant up to that
renaming.

#### 4.2 Information refinement
If ker(lambda) subseteq ker(mu), lambda is at least as informative as mu. Result adequacy
is monotone toward refinement:
if q factors through mu, then q factors through lambda.

The converse fails.

#### 4.3 Arbitrary recoding
An arbitrary adequate representation can merge, split, or entangle coordinates while
preserving q. Coordinate-minimal supports are not invariant under such recodings.

Therefore the strongest general invariant across arbitrary adequate representations is
the q-fiber/result partition itself plus adequacy/factorization facts, not MinSens or
MinDet cardinality/shape.

This closes the representation-invariance question by proving the boundary rather than
inventing a stronger false invariant.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 5. Plural/set-valued results

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “5. Plural/set-valued results”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Let R:A->P_+(Y) or more generally let each a carry a nonempty admissible result set.
The operator requires a declared material result comparison relation ≡_R on result
objects. Define

q_R(a) = [R(a)]_{≡_R}.

Then all deterministic theorems apply verbatim to q_R.

If the task instead asks about overlap, dominance, possibility, necessity, or another
non-equivalence relation between plural result sets, that relation defines a different
contrast predicate C(a,b). Define

H_C = {Delta_lambda(a,b): C(a,b)}.

The upward-closure and transversal mathematics still holds for any symmetric declared
contrast predicate C. Factorization through a quotient requires C to arise from
inequivalence under an equivalence relation.

Thus plural outputs do not break DIFFERENTIATE. They require the frame to type what
counts as a material contrast.

## 5. Mathematical model

For finite admitted domain A, result map rho and equivalence approx, define result classes A/~ via rho and fibers of the resulting quotient. For representation lambda with coordinate index set I, a pair with inequivalent results witnesses the support D(x,y) = {i in I : lambda(x)_i != lambda(y)_i}. MinSens_lambda is the inclusion-minimal such support family, relative to the fixed frame. The empty support identifies representation collapse (distinct result classes sharing representation). PDAudit_1.1 = <R_T, Fib_rho, {<lambda, MinSens_lambda>}, kappa_A, kappa_Lambda>. Coverage maps remain explicit and separate from the quotient calculation. No claim of universal sensitivity beyond admitted cases.

### Recovered source passage: PD ordered interaction sensitivity

*Source: [historical System Center §8.5](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#85-pd). Historical evidence, not a new qualification.*

The canonical full mathematical identity remains open:

$$
\boxed{
\color{red}{
FullMath(PD)
}
}
$$

Canonical status PARTIAL_FULLMATH_OPEN.

Recovered lower-level mathematics includes ordered interaction sensitivity. For methods H_i,H_j on case C:

$$
\color{green}{
D_{i\rightarrow j}(C)
=
H_j(H_i(C))
\setminus
H_j(C)
}
$$

and semantic-role equality does not itself establish vulnerability recurrence:

$$
\color{green}{
RoleEq(x,y)
\not\Rightarrow
VRec(x,y).
}
$$

Thus the parent remains red while supported internal relations are green.

Source Projects/Mathematics and Formal Methods/PD/protocol/PROTOCOL.md

### Recovered source passage: PDAudit ordered interaction sensitivity

*Source: [historical System Center §8.6](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#86-pd_audit). Historical evidence, not a new qualification.*

The canonical full mathematical identity remains open:

$$
\boxed{
\color{red}{
FullMath(PDAudit)
}
}
$$

Canonical status PARTIAL_FULLMATH_OPEN.

The current audit experiment fixes independent baselines, immutable raw outputs, normalization after execution, ordered interaction tests, and zero-yield accounting.

$$
\color{green}{
D_{i\rightarrow j}(C)
=
H_j(H_i(C))
\setminus
H_j(C).
}
$$

No equation in the current canonical source closes every native PDAudit coordinate, so the parent stays red rather than being promoted from procedural detail.

Source Projects/Mathematics and Formal Methods/PD/protocol/PROTOCOL.md

### Recovered PD source: FORMAL_CORE — 1. Extension determinacy

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “1. Extension determinacy”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

For

\[
F=\langle K,S,\Phi\rangle
\]

with

\[
\Phi_b\subseteq\mathcal P(S_b),
\]

define local determinacy by

\[
LD_F(b)\iff |\Phi_b|=1
\]

and global extension determinacy by

\[
ED(F)\iff \forall b\in K\;|\Phi_b|=1.
\]

Existence and uniqueness components are

\[
EX(F)\iff \forall b\in K\;\Phi_b\neq\varnothing
\]

and

\[
UN(F)\iff \forall b\in K\;|\Phi_b|\le 1.
\]

Therefore

\[
\boxed{
ED(F)\iff EX(F)\land UN(F)
}
\]

under this frame semantics.

##### 1.1 Typed instantiations

The abstract permitted-extension set \(\Phi_b\) can be instantiated by richer semantic representations.

Definition-instance form

\[
\Phi_f=Comp(D,f).
\]

Task / semantic-representation form

\[
\Phi_b=\operatorname{Out}_\tau(\delta_d,b).
\]

Internal-realization form

\[
\Phi_f=\pi_D[\Omega(D,f)].
\]

Model-expansion form

\[
\Phi_M
=
\{
P^N\cap S_M:
N\in\operatorname{Exp}_a(M)
\}.
\]

These are typed instantiations of the same constitutive target property when the displayed identifications are justified. They are not treated as interchangeable without the required bridge.

The definition-to-model bridge remains separate from ED itself:

\[
d\rightsquigarrow_\tau\delta_d.
\]

It licenses transfer from a theorem about the semantic representation to a claim about the definition only when representation fidelity and anti-supplementation conditions are independently established.

Quantifier order is task-relative:

\[
\forall b\;\exists!E_b
\]

and does not entail one extension shared across all backgrounds.

### Recovered PD source: FORMAL_CORE — 2. Characterization regime

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “2. Characterization regime”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

A characterization regime can be represented as

\[
t=\langle X_t,\sigma_t,\approx_t,\mathfrak C_t\rangle
\]

with

\[
\sigma_t:X_t\to\mathcal F_{ED}.
\]

For a condition \(c\), sufficiency and necessity are regime-relative:

\[
\forall x\in X_t\,
[
\llbracket c\rrbracket_t(x)
\to
ED(\sigma_t(x))
]
\]

and

\[
\forall x\in X_t\,
[
ED(\sigma_t(x))
\to
\llbracket c\rrbracket_t(x)
].
\]

No unindexed substantive necessity or sufficiency theorem is inferred from these schemas alone.

### Recovered PD source: FORMAL_CORE — 3. PDAudit 1.0

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “3. PDAudit 1.0”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Historical compact form:

\[
\operatorname{PDAudit}_{1.0}(C)
=
\left\langle
\rho[A],
\min_{\subseteq}
\left\{
J\subseteq I:
\exists a,a'\in A\,
(a_{-J}=a'_{-J}\land\rho(a)\neq\rho(a'))
\right\},
\kappa_A
\right\rangle.
\]

This remains useful as a compact static audit over an already supplied admissible specification space. It does not by itself reconstruct the correct target, bearer, corpus, partition, aggregation rule, or representation family.

### Recovered PD source: FORMAL_CORE — 4. PDAudit 1.1 — repaired fixed-frame form

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “4. PDAudit 1.1 — repaired fixed-frame form”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

A fixed audit frame is

\[
\boxed{
F=
\left\langle
C,T,B,\Gamma_0,A,\rho,\approx_T,\Pi,\gamma,\Lambda
\right\rangle
}
\]

where

\[
\rho:A\to Y
\]

is the explicit complete audit-result map for the fixed frame and \(\approx_T\) is the target-relative equivalence relation on result values.

The target-relevant result classes are

\[
\boxed{
\mathcal R_T
=
\rho[A]/\!\approx_T
}
\]

and the labelled result fibers are

\[
\boxed{
\operatorname{Fib}_\rho(r)
=
\left\{
a\in A:
[\rho(a)]_{\approx_T}=r
\right\},
\qquad r\in\mathcal R_T.
}
\]

For every admissible coordinate representation

\[
\lambda:A\to\prod_{i\in I_\lambda}X_i,
\]

define the sensitive-coordinate family

\[
\boxed{
\operatorname{Sens}_\lambda
=
\left\{
J\subseteq I_\lambda:
\exists a,a'\in A
\left[
\lambda(a)_{-J}
=
\lambda(a')_{-J}
\land
\rho(a)\not\approx_T\rho(a')
\right]
\right\}.
}
\]

Then

\[
\boxed{
\operatorname{MinSens}_\lambda
=
\min_{\subseteq}\operatorname{Sens}_\lambda.
}
\]

The repaired fixed-frame audit returns

\[
\boxed{
\operatorname{PDAudit}_{1.1}(F)
=
\left\langle
\mathcal R_T,
\operatorname{Fib}_\rho,
\left\{
\left\langle
\lambda,
\operatorname{MinSens}_\lambda
\right\rangle:
\lambda\in\Lambda
\right\},
\kappa_A,
\kappa_\Lambda
\right\rangle.
}
\]

The result-changing pair relation remains derived operational data:

\[
\Delta_\rho
=
\left\{
(a,a')\in A^2:
\rho(a)\not\approx_T\rho(a')
\right\}.
\]

It is recoverable from the fiber partition and is therefore not required as a primitive component of the minimal return object.

Two cases must remain distinct.

No result-changing variation exists under the fixed frame:

\[
\operatorname{MinSens}_\lambda=\varnothing.
\]

The coordinate representation itself collapses result-changing specifications:

\[
\varnothing\in\operatorname{MinSens}_\lambda.
\]

The second is a representation defect, not a stopping condition.

PDAudit 1.1 is explicitly fixed-frame. When multiple values of \(T\), \(B\), \(\Pi\), \(\gamma\), or another frame coordinate remain admissible and result-sensitive, they must not be silently selected. Audit each admissible frame or represent that variation explicitly at an outer level.

### Recovered PD source: FORMAL_INVENTORY — A. Extension-determinacy semantics

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “A. Extension-determinacy semantics”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-ED-001 — Realization / target-projection semantics

Job: define ED while separating target uniqueness from internal semantic uniqueness.

Source: `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_and_Hostile_Audit_v1.0.md`
Library ID: `libfile_f6ceab8dadc4819180c722dd15918681`
Status: RECOVERED / HISTORICAL ACTIVE LINEAGE

\[
\omega\in\Omega(D,f)
\]

\[
\pi_D(\omega):S_D\to\mathbf B
\]

\[
V(D,f)=\{\pi_D(\omega):\omega\in\Omega(D,f)\}
\subseteq \mathbf B^{S_D}
\]

\[
ED(D,f)
\iff
\Omega(D,f)\neq\varnothing
\land
|V(D,f)|=1
\]

Equivalent pointwise form

\[
ED(D,f)
\iff
\Omega(D,f)\neq\varnothing
\land
\forall s\in S_D\
\left|
\{\pi_D(\omega)(s):\omega\in\Omega(D,f)\}
\right|=1
\]

Supporting outcome set

\[
O_{D,f}(s)=\{v(s):v\in V(D,f)\}.
\]

Open comparison: relation to FM-ED-002, FM-ED-003, and FM-ED-004.

---

##### FM-ED-002 — Compatible-classification semantics

Job: define ED directly at the target-classification level without requiring a universal internal-realization ontology.

Sources:
- `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_v1.1_Foundation_Repaired.md`
- `Adjudicative_Adequacy_Paper_1_Formal_to_Prose_Equivalence_Audit_v1.0.md`

Library IDs:
- `libfile_18ecea89c8a88191ae41e45efe1ac471`
- `libfile_4a5c9c9c10508191b7e400e05f394bec`

Status: RECOVERED / HISTORICAL REPAIR

\[
Comp(D,f)
=
\{
v\in\mathbf B^{S_D}:
\exists\omega\in\Omega(D,f)\,
TargetCompat(\omega,v;D,f)
\}
\]

with the explicit qualification that some architectures can specify \(Comp(D,f)\) directly.

For admitted instances

\[
\boxed{
ED(D,f)\iff |Comp(D,f)|=1
}
\]

and therefore

\[
|Comp(D,f)|=0\Rightarrow\neg ED(D,f)
\]

\[
|Comp(D,f)|>1\Rightarrow\neg ED(D,f).
\]

Open comparison: whether this is the preferred definition-level abstraction and FM-ED-001 is supporting semantic machinery.

---

##### FM-ED-003 — Task / output-set semantics

Job: make the definition task independently fixed and distinguish a definition from its semantic representation.

Source: `Pasted markdown(20260920-021802).md`
Library ID: `libfile_d266947b09888191ab4a9a562c364f3a`
Status: RECOVERED / LATER HISTORICAL DEVELOPMENT

\[
\tau=(K,S),\qquad K\neq\varnothing
\]

\[
d\rightsquigarrow_\tau\delta_d
\]

\[
\boxed{
ED_\tau(\delta_d)
\iff
\forall b\in K\;
|\operatorname{Out}_\tau(\delta_d,b)|=1
}
\]

Interpretive job of the bridge

\[
d\rightsquigarrow_\tau\delta_d
\]

is to license exporting a formal result about \(\delta_d\) back to the actual definition \(d\).

Open comparison: whether \(\operatorname{Out}_\tau\) is an instance of \(\Phi_b\), \(Comp(D,f)\), or a distinct task-level abstraction.

---

##### FM-ED-004 — Current frame / permitted-extension semantics

Job: give a minimal abstract ED core independent of a particular semantic realization model.

Source: `/PD/WORKING/THEORY/FORMAL_CORE.md`
Status: CURRENT-CANDIDATE

For

\[
F=\langle K,S,\Phi\rangle
\]

with

\[
\Phi_b\subseteq\mathcal P(S_b),
\]

define

\[
LD_F(b)\iff |\Phi_b|=1
\]

and

\[
ED(F)\iff\forall b\in K\;|\Phi_b|=1.
\]

Existence and uniqueness

\[
EX(F)\iff\forall b\in K\;\Phi_b\neq\varnothing
\]

\[
UN(F)\iff\forall b\in K\;|\Phi_b|\le 1.
\]

Therefore

\[
\boxed{
ED(F)\iff EX(F)\land UN(F)
}
\]

Open comparison: exact abstraction map from FM-ED-001 through FM-ED-003.

---

##### FM-ED-005 — Expansion / target-invariance semantics

Job: represent target determination model-theoretically as existence of expansions plus invariance of the target projection.

Source: recovered prior PD/ED conversation state; exact source document still to be pinned down.
Status: PARTIAL

Recovered form

\[
TD_a(M)
\iff
\operatorname{Exp}_a(M)\neq\varnothing
\land
\forall N_1,N_2
\bigl(
P^{N_1}\cap S_M=P^{N_2}\cap S_M
\bigr)
\]

\[
ED(a)\iff\forall M\in K\,TD_a(M).
\]

Recovered interpretation: equivalent to a coverage/existence condition plus fiberwise target invariance.

Open task: recover the exact controlling source and surrounding definitions before any promotion.

---

##### FM-ED-006 — Quantifier-order control

Job: prevent collapse of task-relative unique extensions into one extension shared across all backgrounds.

Source: recovered prior PD/ED conversation state.
Status: RECOVERED CONCEPTUAL CONTROL / SOURCE PINNING OPEN

Intended

\[
\forall b\;\exists! E\subseteq S_b
\]

not

\[
\exists E\;\forall b.
\]

---

### Recovered PD source: FORMAL_INVENTORY — B. Characterization, necessity, sufficiency, and mechanism

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “B. Characterization, necessity, sufficiency, and mechanism”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-CHAR-001 — Characterization regime

Job: type necessity and sufficiency relative to an explicit regime.

Source: `/PD/WORKING/THEORY/FORMAL_CORE.md`
Status: CURRENT-CANDIDATE

\[
t=
\langle
X_t,\sigma_t,\approx_t,\mathfrak C_t
\rangle
\]

\[
\sigma_t:X_t\to\mathcal F_{ED}.
\]

Sufficiency of condition \(c\)

\[
\forall x\in X_t
[
\llbracket c\rrbracket_t(x)
\to
ED(\sigma_t(x))
]
\]

Necessity

\[
\forall x\in X_t
[
ED(\sigma_t(x))
\to
\llbracket c\rrbracket_t(x)
].
\]

---

##### FM-CHAR-002 — Structural mechanism family

Job: distinguish a substantive explanatory/mechanism theorem from the constitutive ED normal form.

Source: `Pasted markdown(20260920-021802).md`
Status: RECOVERED / OPEN PROGRAM

For independently specified structural family

\[
\mathcal M
\]

and task \(\tau\), candidate structural conditions are represented by

\[
G_{\mathcal M,\tau}.
\]

Research question: determine when such conditions are sufficient, necessary, or jointly necessary and sufficient for ED.

Control: no universal representation-independent lower-level iff is presumed.

---

##### FM-SUFF-001 — Comparison regime

Job: compare sufficient architectures only within an explicit language/model/transformation regime.

Source: `Adjudicative_Adequacy_Sufficiency_Paper_Control_Record_v0.1.md`
Library ID: `libfile_f10b8a27c3a48191867d47751ac32471`
Status: RECOVERED / HISTORICAL

\[
\mathcal R=
(\mathcal L,K,\sigma,\alpha,P,\mathcal T).
\]

Here \(\mathcal L\) is the logic, \(K\) admitted base structures, \(\sigma\) protected/base vocabulary, \(\alpha\) auxiliary vocabulary, \(P\) target predicate, and \(\mathcal T\) permitted comparison transformations.

---

##### FM-SUFF-002 — Regime-relative target determination

Job: define target uniqueness over model expansions inside FM-SUFF-001.

Source: same as FM-SUFF-001.
Status: RECOVERED / HISTORICAL

\[
ED_{\mathcal R}(T,P)
\]

iff for every \(M\in K\)

1. at least one expansion \(N=(M,P^N,\alpha^N)\) satisfies \(T\), and
2. for any two satisfying expansions \(N_1,N_2\) of the same \(M\),

\[
P^{N_1}=P^{N_2}.
\]

---

##### FM-SUFF-003 — Finite explicit target compilation

Job: show that in the bounded explicit finite regime, ED specifications compile to explicit factual-vocabulary formulas.

Source: `Adjudicative_Adequacy_Sufficiency_Paper_Control_Record_v0.1.md`
Status: RECOVERED PROJECT DERIVATION / NON-NOVEL

For target variable \(P_s\)

\[
\varphi_s(F)=
\bigvee_{i\in I}
\exists A\,
\exists(P\setminus\{P_s\})
\left(
T_i(F,P,A)\land P_s
\right).
\]

Under ED, throughout the admitted finite factual domain,

\[
P_s\leftrightarrow\varphi_s(F).
\]

---

##### FM-SUFF-004 — Classical first-order projective Beth collapse

Job: establish expressive implicit-to-explicit collapse under unrestricted classical first-order semantics.

Source: `Adjudicative_Adequacy_Sufficiency_Paper_Control_Record_v0.1.md`
Status: LITERATURE RESULT

If fixing the \(\sigma\)-reduct fixes \(P\), projective Beth yields a first-order \(\sigma\)-formula \(\varphi\) such that

\[
T\models
\forall\bar x
\left(
P(\bar x)\leftrightarrow\varphi(\bar x)
\right).
\]

ED still separately requires existence.

---

##### FM-SUFF-005 — Finite-model Beth separation

Job: show that exact-one target determination in finite-model semantics does not guarantee uniform first-order explicit definability.

Source: `Adjudicative_Adequacy_Sufficiency_Paper_Control_Record_v0.1.md`
Status: LITERATURE RESULT

Recovered result: over unbounded finite structures, there are first-order specifications with exactly one target relation on each admitted finite base structure but no uniform first-order base-vocabulary formula defining that target over all such structures.

Concrete witness family: unique alternating unary predicate on finite linear orders, not uniformly FO-definable in the order language.

---

##### FM-SUFF-006 — LFP expressive extension

Job: distinguish recursive/fixed-point expressive power from ordinary FO explicit rule form on finite structures.

Source: `Adjudicative_Adequacy_Sufficiency_Paper_Control_Record_v0.1.md`
Status: LITERATURE RESULT

Recovered result: LFP expresses recursive properties such as reachability not uniformly FO-definable on finite graphs; on ordered finite structures FO(LFP) captures PTIME.

A separate retained caution is that moving to LFP does not automatically restore a universal Beth-collapse theorem.

---

##### FM-RED-001 — Expressive versus compilational target reduction

Job: prevent “can represent the same target” from being mistaken for “same architecture/procedure.”

Source: `Well_Defined_Classification_and_Explicit_Criteria_Argumentative_Core_Draft_v0.3.md`
Library ID: `libfile_16b79795600c81918c3596125189871b`
Status: RECOVERED

Expressive target reduction asks whether every target relation fixed by form \(A\) can be represented explicitly by form \(B\) in the declared regime.

Compilational target reduction additionally requires a uniform transformation preserving factual domain, target scope, source-primitive meanings, and classificatory content, without solving the classifications first and re-encoding them.

---

### Recovered PD source: FORMAL_INVENTORY — E. PDAudit mathematics

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “E. PDAudit mathematics”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-PDA-100 — PDAudit 1.0

Job: preserve all currently admissible results and localize result-sensitive coordinates in a supplied specification space.

Source: `/PD/WORKING/THEORY/FORMAL_CORE.md`
Status: CURRENT-CANDIDATE / HISTORICAL VERSION

\[
\operatorname{PDAudit}_{1.0}(C)
=
\left\langle
\rho[A],
\min_{\subseteq}
\left\{
J\subseteq I:
\exists a,a'\in A\,
(a_{-J}=a'_{-J}\land\rho(a)\neq\rho(a'))
\right\},
\kappa_A
\right\rangle.
\]

---

##### FM-PDA-110A — Stored PDAudit 1.1 package

Job: separate target-relevant result classes from coordinate-relative sensitivity and track openness of substantive and representation spaces.

Source: `/PD/WORKING/THEORY/FORMAL_CORE.md`
Status: CURRENT-CANDIDATE

\[
\operatorname{PDAudit}_{1.1}(F)
=
\left\langle
\mathcal R_T,
\mathrm{Fib}_\rho,
\Delta_\rho,
\{
\langle\lambda,\operatorname{MinSens}_\lambda\rangle:
\lambda\in\Lambda
\},
\kappa_A,
\kappa_\Lambda
\right\rangle.
\]

\[
\mathcal R_T=\rho[A]/\!\approx_T
\]

\[
\mathrm{Fib}_\rho(r)
=
\{a\in A:[\rho(a)]_{\approx_T}=r\}
\]

\[
\Delta_\rho
=
\{(a,a')\in A^2:
\rho(a)\not\approx_T\rho(a')\}.
\]

---

##### FM-PDA-110B — Latest conversation PDAudit 1.1 frame

Job: type the full audit frame and return the target-result partition plus coordinate-relative minimal sensitivity.

Source: current 2026-09-21 conversation
Status: CURRENT-CANDIDATE / NOT YET CANONICALIZED

Frame

\[
F=
\left\langle
C,T,B,\Gamma_0,A,\approx_T,\Pi,\gamma,\Lambda
\right\rangle.
\]

Audit output

\[
\operatorname{PDAudit}_{1.1}(F)
=
\left\langle
\mathcal R_T,
\mathcal P_\rho,
\{
\langle\lambda,\operatorname{MinSens}_\lambda\rangle:
\lambda\in\Lambda
\},
\kappa_A,
\kappa_\Lambda
\right\rangle.
\]

\[
\mathcal R_T
=
\rho[A]/\!\approx_T
\]

\[
\mathcal P_\rho
=
\left\{
\left\{
a\in A:
[\rho(a)]_{\approx_T}=r
\right\}
:
r\in\mathcal R_T
\right\}.
\]

For

\[
\lambda:A\to\prod_{i\in I_\lambda}X_i,
\]

\[
\operatorname{MinSens}_\lambda
=
\min_{\subseteq}
\left\{
J\subseteq I_\lambda:
\exists a,a'\in A
\left[
\lambda(a)_{-J}
=
\lambda(a')_{-J}
\land
\rho(a)\not\approx_T\rho(a')
\right]
\right\}.
\]

\[
\kappa_A,\kappa_\Lambda
\in
\{\mathrm{OPEN},\mathrm{CLOSED}\}.
\]

Open comparison: exact relation between \(\mathcal P_\rho\) and \(\mathrm{Fib}_\rho\), whether \(\Delta_\rho\) is redundant/derivable or should remain explicit, and whether the expanded frame coordinates belong in the formal definition or in the audit-instance specification.

---

##### FM-PDA-111 — Representation map

Job: make MinSens explicitly relative to a coordinate representation.

Source: PDAudit 1.1 lineage.
Status: CURRENT-CANDIDATE

\[
\lambda:A\to\prod_{i\in I_\lambda}X_i.
\]

This blocks treating coordinate-relative minimality as representation invariant without proof.

---

### Recovered PD source: PROTOCOL — Phase K — Semantic-role recurrence test

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase K — Semantic-role recurrence test”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

When a previously problematic architecture, selector, bridge, committee, criterion, or other functional element appears to disappear, search for later elements that reproduce its semantic job under a different name or representation.

Compare at least:

- functional role;
- dependency position;
- information-flow or compatibility role;
- failure mode;
- lifecycle and retirement conditions.

Name inequality is not evidence of role inequality.

Role similarity is not itself a vulnerability-recurrence verdict:

\[
RoleEq(x,y)
\not\Rightarrow
VRec(x,y).
\]

Use role similarity as evidence for the richer recurrence analysis, which must distinguish at least same-generator recurrence, relocation, deeper-defect exposure, repair-generated vulnerability, and unrelated new failure.

Treat role comparison as a derived macro over existing audit operations unless a case demonstrates behavior that those operations cannot reproduce.

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-01 — Definition of extension determinacy

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-01 — Definition of extension determinacy”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-ED-001 realization/projection semantics
- FM-ED-002 compatible-classification semantics
- FM-ED-003 task/output-set semantics
- FM-ED-004 frame/permitted-extension semantics
- FM-ED-005 expansion/target-invariance semantics

Shared apparent job

Represent when fixed classificatory content determines exactly one complete target extension while excluding vacuous success.

Current relation hypotheses

1. FM-ED-001 → FM-ED-002  
   Candidate relation: REVISION / ABSTRACTION.
   `Comp(D,f)` was introduced partly so the target classification set can be specified directly without committing every architecture to an explicit \(\Omega(D,f)\).

2. FM-ED-002 ↔ FM-ED-003  
   Candidate relation: SAME TARGET AT DIFFERENT TASK/REPRESENTATION LEVELS.
   `Comp(D,f)` is definition-instance centered; `Out_\tau(\delta_d,b)` is task/background centered and adds the explicit representation bridge \(d\rightsquigarrow_\tau\delta_d\).

3. FM-ED-003 → FM-ED-004  
   Candidate relation: ABSTRACTION.
   \(\Phi_b\) appears able to represent the permitted extensions produced by `Out`, but this map has not yet been formally proved.

4. FM-ED-005  
   Candidate relation: MODEL-THEORETIC SPECIALIZATION / ALTERNATIVE REPRESENTATION.
   Exact comparison remains blocked by incomplete source reconstruction.

Audit status: OPEN.

Required audit

- define explicit translations among \(V\), \(Comp\), \(\operatorname{Out}\), \(\Phi\), and target projections of expansion spaces;
- prove equivalence where claimed;
- determine which formulation is minimal for the formal core and which remain supporting representations;
- preserve the definition-to-model bridge separately from the constitutive ED equation.

---

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-05 — Application versus supplementation

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-05 — Application versus supplementation”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-ATTR-001 target-conservative application
- FM-ATTR-002 classificatory supplementation
- FM-ATTR-003 licensing predicate

Job

Determine whether later machinery merely exposes already-fixed classificatory content or adds new classificatory content, and therefore where determinacy is attributable.

Current relation hypotheses

- \(V_\alpha=V\) and \(Comp_\alpha=Comp\) perform the same job under two ED representations.
- the repaired `Comp` formulation is a candidate successor because it avoids requiring explicit \(\Omega\) in every architecture;
- \(D\oplus\kappa\) formalizes supplementation by target-space change;
- FM-ATTR-003 is potentially a more general licensing calculus, but its exact definitions are not yet recovered.

Audit status: OPEN and high priority for G2A.

---

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-07 — PDAudit output semantics

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-07 — PDAudit output semantics”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-PDA-100 PDAudit 1.0
- FM-PDA-110A stored PDAudit 1.1
- FM-PDA-110B latest conversation PDAudit 1.1
- FM-PDA-111 representation map

Job

Represent all target-relevant results, preserve unresolved variation, and localize result-sensitive coordinates without treating coordinate-local minimality as invariant.

Critical comparison

110A returns

\[
\mathcal R_T,\ \mathrm{Fib}_\rho,\ \Delta_\rho,\ \{\langle\lambda,\operatorname{MinSens}_\lambda\rangle\},\ \kappa_A,\ \kappa_\Lambda.
\]

110B returns

\[
\mathcal R_T,\ \mathcal P_\rho,\ \{\langle\lambda,\operatorname{MinSens}_\lambda\rangle\},\ \kappa_A,\ \kappa_\Lambda
\]

and explicitly types

\[
F=
\langle C,T,B,\Gamma_0,A,\approx_T,\Pi,\gamma,\Lambda\rangle.
\]

Open questions

1. Is \(\mathcal P_\rho\) merely the fiber partition represented extensionally, making it information-equivalent to \(\mathrm{Fib}_\rho\) once paired with \(\mathcal R_T\)?
2. Is \(\Delta_\rho\) derivable from the fiber partition and therefore redundant in the return object, or does keeping it explicit serve an independent audit job?
3. Do \(C,T,B,\Gamma_0,\Pi,\gamma\) belong in the formal frame definition, or are some audit-instance metadata?
4. Does the newer frame solve target/bearer/partition/aggregation typing without overloading the compact static audit?

Audit status: ACTIVE PRIORITY. No version is marked LOCKED.

---

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 3. Existing MinSens rewritten exactly

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “3. Existing MinSens rewritten exactly”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

The old definition was

Sens_lambda =
{J subseteq I : exists a,b [
lambda(a)_{-J}=lambda(b)_{-J} and q(a)!=q(b)
]}.

But

lambda(a)_{-J}=lambda(b)_{-J}
iff
Delta_lambda(a,b) subseteq J.

Therefore

THEOREM 1 — UPWARD-CLOSURE CHARACTERIZATION

Sens_lambda = upward_closure(H_lambda)
            = {J subseteq I : exists D in H_lambda with D subseteq J}.

Proof: direct substitution of the equivalence above.

COROLLARY 1

Sens_lambda is upward closed under subset inclusion.

COROLLARY 2 — MINIMAL-SUPPORT CHARACTERIZATION

Whenever inclusion-minimal elements exist,

MinSens_lambda = Min_subseteq(H_lambda).

Thus MinSens is exactly the clutter of inclusion-minimal coordinate-difference supports among cross-result pairs. It is not an unexplained minimization object.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 4. Three mathematically distinct states previously compressed

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “4. Three mathematically distinct states previously compressed”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

THEOREM 2 — NO RESULT VARIATION

H_lambda = emptyset iff |Q| <= 1.

So MinSens=emptyset can mean there is no material result variation at all.

THEOREM 3 — REPRESENTATION COLLISION

emptyset in H_lambda
iff
exists a,b [lambda(a)=lambda(b) and q(a)!=q(b)].

Equivalently,

emptyset notin H_lambda
iff
q factors uniquely through lambda[A].

That is, there exists a unique map q_bar:lambda[A]->Q such that

q = q_bar o lambda.

Proof: the standard quotient/factor-through condition. q_bar(lambda(a))=q(a) is well-defined exactly when equal represented values never carry different result classes.

Consequently an empty edge is not a "zero-coordinate sensitivity." It is a demonstrated failure of lambda to carry enough information to represent the target result.

THEOREM 4 — MINIMUM EXISTENCE

If I is finite and H_lambda is nonempty, MinSens_lambda is nonempty.

More generally, MinSens exists exactly to the extent that H_lambda has inclusion-minimal members. A sufficient condition is that (H_lambda, proper-subset) is well-founded.

For infinite coordinate systems, H_lambda can be nonempty while having no minimal edge. Therefore an implementation must distinguish:

NO_RESULT_VARIATION,
REPRESENTATION_COLLISION,
MINIMA_FOUND,
NO_MINIMAL_SUPPORT / OPEN.

It cannot encode all four as an empty MinSens set.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 10. Final mathematical specification

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “10. Final mathematical specification”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For fixed frame K and admitted representation lambda, DIFFERENTIATE is characterized by

q:A->Q,
Delta_lambda(a,b)={i:lambda_i(a)!=lambda_i(b)},
H_lambda={Delta_lambda(a,b):q(a)!=q(b)}.

Derived:

Sens_lambda = upward_closure(H_lambda),
MinSens_lambda = Min_subseteq(H_lambda) when minima exist,

Det_lambda = {S subseteq I: for all D in H_lambda, S intersection D != emptyset},
MinDet_lambda = Min_subseteq(Det_lambda) when minima exist.

Equivalent global determination condition:

S in Det_lambda
iff q factors through lambda_S
iff ker(lambda_S) subseteq ker(q)
iff S hits every D in H_lambda.

Adequacy:

lambda adequate for q
iff emptyset notin H_lambda
iff q factors through lambda.

This is the mathematical kernel.

## 6. Mathematical justification

A support is minimal by inclusion, not necessarily cardinality. An empty support witnesses representation collapse. These follow from the definitions in §5; an independent general correctness proof and oracle comparison remain qualification obligations, not established results.

### Recovered PD source: FORMAL_CORE — 6. Restricted historical audit results

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “6. Restricted historical audit results”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

These results are retained only under the assumptions of their original fixed-corpus / fixed-target style submodels unless separately rederived.

##### 6.1 Result-completeness closure

Audit-world space:

\[
\Omega_C
=
\{
\langle F,a\rangle:
F\in\mathfrak F_C,\;
a\in A_F
\}.
\]

Recovered recursive closure form:

\[
Cl_{\mathcal Q,\Gamma}(X_0)
=
\operatorname{lfp}E_{\mathcal Q,\Gamma}.
\]

For a set of audit worlds \(X\),

\[
R(X)
=
\{
\bar\rho(\omega):
\omega\in X
\}.
\]

Result completeness of attack family \(\mathcal Q\) relative to the supplied completeness basis \(\Omega_C^\ast\) is

\[
\boxed{
RC(\mathcal Q)
\iff
R(Cl_{\mathcal Q}(X_0))
=
R(\Omega_C^\ast).
}
\]

Hence

\[
\boxed{
RC(\mathcal Q)
\land
|R(Cl_{\mathcal Q}(X_0))|=1
\Rightarrow
|R(\Omega_C^\ast)|=1.
}
\]

This is a relative closure theorem. It does not certify that \(\Omega_C^\ast\) is globally exhaustive.

##### 6.2 False-closure / nonidentifiability

Let the currently discovered set \(D\subsetneq\Omega_C^\ast\) yield only result \(r\).

Two full completions can be observationally identical on \(D\):

\[
\Omega_1=D\cup U_1,
\qquad
\Omega_2=D\cup U_2,
\]

with every undiscovered world in \(\Omega_1\) yielding \(r\), while at least one undiscovered world in \(\Omega_2\) yields

\[
r'\neq r.
\]

The observed state

\[
\langle D,\rho|_D\rangle
\]

is identical in both cases. Therefore a procedure restricted to the current evidence cannot distinguish genuine global result closure from false closure.

Thus

\[
|R(D)|=1
\]

does not by itself imply global result closure.

##### 6.3 Minimum result-complete attack basis

Restricted finite nonrecursive decision problem:

choose

\[
\mathcal B\subseteq\mathcal Q,
\qquad
|\mathcal B|\le k,
\]

such that

\[
\boxed{
R(Cl_{\mathcal B}(X_0))
=
R(Cl_{\mathcal Q}(X_0)).
}
\]

In the restriction where each attack \(q_i\) reveals a fixed result set \(R_i\), let

\[
U=\bigcup_iR_i.
\]

Selecting at most \(k\) attacks whose revealed-result union equals \(U\) is exactly Set Cover. Membership in NP follows by explicit union comparison. Therefore this restricted minimum result-complete attack-basis decision problem is NP-complete.

##### 6.4 Stable-claim antitonicity

The historical formula recovered is

\[
X\subseteq Y
\Rightarrow
S(Y)\subseteq S(X).
\]

The exact original definition of \(S(X)\) has not yet been recovered. The formula is retained as a historical result schema and is not generalized beyond that provenance.

##### 6.5 Recursive complementarity / non-submodularity

Historical utility form:

\[
g(\mathcal B)
=
|R(Cl_{\mathcal B}(X_0))|.
\]

The historical exact counterexample has not been fully recovered.

A new explicit witness establishing the same mathematical job is:

\[
X_0=\{\omega_0\},
\]

\[
\rho(\omega_0)=\rho(\omega_1)=r_0,
\qquad
\rho(\omega_2)=r_1.
\]

Let attack \(p\) add \(\omega_1\) from \(\omega_0\), and let attack \(q\) add \(\omega_2\) only when \(\omega_1\) is present.

Then

\[
g(\varnothing)=1,
\]

\[
g(\{p\})=1,
\]

\[
g(\{q\})=1,
\]

and

\[
g(\{p,q\})=2.
\]

Therefore the marginal gain of \(q\) is

\[
g(\{q\})-g(\varnothing)=0
\]

but

\[
g(\{p,q\})-g(\{p\})=1.
\]

This violates diminishing returns. Hence recursive result-yield utility can be monotone without being submodular.

This is an audited reconstruction of the result, not a claim that the exact historical witness has been recovered.

### Recovered PD source: FORMAL_INVENTORY — D. Counterexamples and negative results

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “D. Counterexamples and negative results”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-CEX-001 — W1 target uniqueness without unique internal realization

Job: refute global necessity of unique complete internal realization.

Sources:
- `Adjudicative_Adequacy_Paper_1_Step_3_Publication_Standard_Counterexample_Proofs.md`
- `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_and_Hostile_Audit_v1.0.md`

Status: RECOVERED

Core conclusion

\[
ED(D_1)\land\neg UniqueRealization(D_1).
\]

Equivalent structural lesson

\[
|\Omega(D,f)|>1
\]

can coexist with

\[
|Comp(D,f)|=1.
\]

Exact force: unique target extension does not entail unique complete internal realization.

---

##### FM-CEX-002 — W2 historical two-node presented cycle

Job: refute global necessity of presented target-dependency acyclicity.

Source: `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_and_Hostile_Audit_v1.0.md`
Status: RECOVERED / HISTORICAL WITNESS

Two-variable simultaneous Boolean constraints yield a unique target valuation while the presented dependency graph contains a cycle/self-loop.

Conclusion

\[
ED(D_2)
\land
\neg PresentedAcyclic(D_2).
\]

Status relation: later repaired by FM-CEX-003 for presentation strength, not logical invalidity.

---

##### FM-CEX-003 — W2 repaired three-node cycle

Job: provide a cleaner no-self-loop counterexample to presented target-dependency acyclicity.

Source: `Adjudicative_Adequacy_Paper_1_Maximal_Formal_Backbone_v1.1_Foundation_Repaired.md`
Status: RECOVERED / REPAIRED WITNESS

\[
p\leftrightarrow(q\land r)
\]

\[
q\leftrightarrow(p\land r)
\]

\[
r\leftrightarrow(p\land\neg q).
\]

Unique classical target valuation

\[
(p,q,r)=(0,0,0).
\]

Thus

\[
Comp(D_2,f_2)=\{(0,0,0)\}
\]

and

\[
ED(D_2,f_2).
\]

The dependency graph is cyclic with no self-loop, hence

\[
\neg PresentedAcyclic(D_2).
\]

Therefore

\[
ED(D_2,f_2)\land\neg PresentedAcyclic(D_2).
\]

---

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-02 — Constitutive decomposition of ED

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-02 — Constitutive decomposition of ED”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-ED-004 EX
- FM-ED-004 UN
- theorem \(ED\iff EX\land UN\)
- FM-ED-006 quantifier-order control

Job

Expose the direct failure modes of ED and prevent quantifier misreading.

Current verdict

The EX/UN biconditional is a constitutive decomposition of ED under the frame semantics. It is not yet treated as an explanatory/mechanism theorem.

Audit status: STABLE CANDIDATE; relation to other ED representations still needs translation proof.

---

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-04 — Explicit-definability / architecture-reduction results

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-04 — Explicit-definability / architecture-reduction results”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-SUFF-003 finite explicit compilation
- FM-SUFF-004 classical FO projective Beth collapse
- FM-SUFF-005 finite-model Beth separation
- FM-SUFF-006 LFP expressive extension
- FM-RED-001 expressive vs compilational target reduction

Job

Determine when target-determining specifications collapse to explicit criteria, and distinguish expressive equivalence from stronger architecture-preserving compilation.

Current verdict

These are not rival equations. They are regime-indexed results with materially different semantics.

Audit status: SOURCES RECOVERED; integration into current G2S/G2C architecture still OPEN.

---

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-06 — Negative witnesses against global necessities

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-06 — Negative witnesses against global necessities”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-CEX-001 W1 internal-uniqueness witness
- FM-CEX-002 historical W2
- FM-CEX-003 repaired W2

Job

Defeat proposed global necessary conditions for ED.

Current verdict

- W1 and W2 attack different necessity candidates and are COMPLEMENTARY.
- FM-CEX-003 is a presentation-strength REVISION of FM-CEX-002, not a correction of a logical invalidity.
- no witness licenses a broader conclusion than the exact property it falsifies.

Audit status: largely stable; exact role in current indexed-necessity program remains to be reclassified.

---

### Recovered predecessor material: FM-PROT-006 — Continuation-relative behavioral quotient

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md). Historical result; not independently qualified.*

Let R be a space of audit representations/states. Let C be a declared family of
well-typed admissible continuations or testers and let AI return the audit-information
observation relevant to the comparison.

Define

r ~=_C r'

iff

for every K in C,
AI(K[r]) ~= AI(K[r']).

Assuming the observation-equivalence relation is itself an equivalence relation,
~=_C is an equivalence relation.

The quotient R/~=_C is therefore the coarsest partition that identifies exactly the
states behaviorally indistinguishable under the declared continuation/observation
regime.

Any proposed exact semantic compression s:R->S for that same regime must be constant on
~=_C classes. If s is also behaviorally complete, its induced partition equals the
~=_C partition up to isomorphism of class labels.

This is a continuation-relative semantics result, not an absolute minimality theorem.
Changing C or AI can change the quotient.

### Recovered predecessor material: FM-PROT-007 — External acquisition environment is necessary when future behavior separates it

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md). Historical result; not independently qualified.*

Let internal audit state be sigma and external acquisition environment be e.
Suppose two worlds w1=(sigma,e1) and w2=(sigma,e2) share the same internal state.

If there exists an admitted future query/continuation K such that

AI(K[w1]) != AI(K[w2]),

then no exact future-sensitive audit semantics can factor through sigma alone.

Proof:

A semantics depending only on sigma assigns the same semantic state to w1 and w2, but
the admitted continuation distinguishes them observationally.

Therefore a future-sensitive semantics must retain enough environment information to
separate behaviorally distinct acquisition futures. Literal storage of the full
environment is not required; any quotient preserving the relevant future distinctions
is sufficient.

This resolves the current acquisition-representation question conditionally: explicit
environmental information is necessary exactly where future source availability changes
admissible behavior independently of internal state.

### Recovered predecessor material: FM-PROT-008 — Relative closure certificate

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md). Historical result; not independently qualified.*

Fix a declared continuation/test basis C and a task-relative observable-information
preorder <=_I.

An audit state r is C-closed when no admitted continuation produces a strict increase
or protected change in the relevant audit information:

for every K in C,
not ( AI(r) <_I AI(K[r]) )

and no K changes a protected terminal control verdict.

A finite or otherwise exhaustively checkable CLOSED continuation basis can therefore
support a relative closure certificate after every member is tested under the declared
regime.

When C is OPEN, clean passes over a tested subset C0 establish only C0-relative
closure. They do not establish global completeness.

This formalizes the distinction between bounded convergence and universal audit
completeness.

### Recovered predecessor material: FM-PROT-009 — DETECT, TYPE, and ROUTE do not collapse in general

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md). Historical result; not independently qualified.*

The successor runtime contains three pre-audit semantic jobs:

DETECT -> TYPE -> ROUTE.

They are behaviorally distinct in general.

1. DETECT does not determine TYPE:
   two cases can both require semantic audit while one is a naming/referent problem and
   the other is a source/provenance problem.

2. TYPE does not determine ROUTE:
   two cases of the same problem type can require different methods or compositions
   because available evidence, protected capabilities, authority, cost, or regression
   obligations differ.

3. ROUTE does not determine DETECT:
   the same audit family can be reached from materially different trigger patterns.

Therefore none of the adjacent jobs can be eliminated without extra sufficiency
conditions establishing that its output is a function of the retained neighboring job
over the admitted runtime domain.

This is a non-collapse result, not a proof that the current concrete DETECT/TYPE/ROUTE
representations are minimal.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 6. Factorization theorem for coordinate subsets

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “6. Factorization theorem for coordinate subsets”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

THEOREM 6

For S subseteq I, the following are equivalent:

1. S is result-determining.
2. q factors through lambda_S.
3. every fiber of lambda_S is contained in one q-fiber.
4. S hits every edge of H_lambda.

Thus DIFFERENTIATE connects four equivalent views:

coordinate view,
factorization view,
fiber/partition view,
hypergraph-transversal view.

This is the strongest clean characterization obtained in this pass.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 8. Structural laws

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “8. Structural laws”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

LAW 1 — UPWARD MONOTONICITY OF LOCAL SENSITIVITY

J in Sens_lambda and J subseteq J'
implies J' in Sens_lambda.

LAW 2 — UPWARD MONOTONICITY OF DETERMINATION

S in Det_lambda and S subseteq S'
implies S' in Det_lambda.

LAW 3 — ANTICHAIN PROPERTY

MinSens_lambda and MinDet_lambda are antichains under subset inclusion whenever defined.

LAW 4 — RESULT-CLASS INVARIANCE

Q and the q-fibers do not depend on lambda. Coordinate localization does.

LAW 5 — COORDINATE-ISOMORPHISM INVARIANCE

If lambda' is obtained from lambda by a coordinate bijection plus injective relabeling within each coordinate, the induced bijection sends H_lambda to H_lambda', MinSens_lambda to MinSens_lambda', and MinDet_lambda to MinDet_lambda'.

General representation changes need not preserve either minimal family. Therefore representation invariance must not be asserted beyond an explicit representation morphism.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 12. Multi-view comparison result

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “12. Multi-view comparison result”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Coordinate deletion view:
best for reading the historical definition.

Difference-support hypergraph view:
best for local minimal contrasts and algorithmic structure.

Fiber/partition view:
best for semantic adequacy and representation collision.

Transversal view:
best for global determining bases.

Factorization view:
best for the theorem-level statement and connection to the wider PD program.

These are mathematically equivalent where stated, but they expose different jobs. No single view can be deleted from exposition until the intended downstream use is fixed.

## 7. Algorithms and complexity

Freeze case sequence; snapshot result values; validate reflexivity, symmetry and transitivity of result equivalence over observed values. Partition cases; snapshot each representation; compare differing-result pairs; reduce supports by inclusion rather than enumerate the full coordinate powerset. Detect empty-support collapse separately. PDAudit calls PD once and adds supplied coverage evaluations. Reevaluate when the frame changes; the full configured recurrence remains unqualified.

Pair comparison may be quadratic in case count; representation and equivalence-provider costs, validation and support reduction require separate accounting. No measured performance bound is asserted.

### Recovered PD source: FORMAL_INVENTORY — F. Dynamic protocol semantics

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “F. Dynamic protocol semantics”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-PROT-001 — Historical epistemic sequence

Job: represent the old recursive audit as a sequence of epistemic states.

Source: `/PD/WORKING/PROTOCOL/AUDIT_METHODS.md`
Status: RECOVERED HISTORICAL METHOD OBJECT

\[
E_0\to E_1\to\cdots\to E_n.
\]

---

##### FM-PROT-002 — Operation semantic signature

Job: compare heterogeneous historical audit operations by typed semantic function.

Source: `/PD/WORKING/PROTOCOL/PROTOCOL_CURRENT_STATE.md`
Status: CURRENT-CANDIDATE

\[
\sigma(o)
=
\langle
D_o,
P_o,
I_o,
\Delta_o,
R_o,
L_o,
C_o
\rangle.
\]

---

##### FM-PROT-003 — Operation equivalence candidate

Job: identify operations that are the same up to admissible renaming.

Source: same as FM-PROT-002.
Status: CANDIDATE

\[
o\equiv o'
\iff
\sigma(o)\cong\sigma(o').
\]

---

##### FM-PROT-004 — Operation specialization candidate

Job: represent one audit operation as a restriction of another while preserving transformation/output/license/downstream consequence.

Source: same protocol lineage.
Status: CANDIDATE

\[
o\preceq o'.
\]

Exact formal conditions remain to be completed.

---

##### FM-PROT-005 — Operation composition candidate

Job: determine when a sequence of operations performs the same audit job as one operation.

Source: same protocol lineage.
Status: CANDIDATE

\[
o\equiv o_k\circ\cdots\circ o_1.
\]

Exact admissible-input and preservation conditions remain to be completed.

---

### Recovered PD source: PROTOCOL — Phase B — Normalize findings

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase B — Normalize findings”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Raw outputs remain immutable.

A separate normalization pass maps raw findings into the common finding ledger.

Do not rewrite raw audit output to make methods look more similar.

Finding relation labels:

- SAME
- REFINEMENT
- NOVEL
- CONFLICT
- PROVENANCE_ONLY
- IRRELEVANT_TO_CURRENT_THEORY

### Recovered PD source: PROTOCOL — Phase D — Chat–document delta

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase D — Chat–document delta”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

For each normalized C0 finding, test its relation to D0.

Allowed statuses:

- ALREADY_ENTAILED
- COMPATIBLE_BUT_ABSENT
- CONTRADICTED
- CHANGES_ARCHITECTURE
- PROVENANCE_ONLY
- UNSUPPORTED

Only COMPATIBLE_BUT_ABSENT, CONTRADICTED, and CHANGES_ARCHITECTURE findings enter the challenge packet.

### Recovered PD source: PROTOCOL — Phase E — Challenge D0

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase E — Challenge D0”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Construct a challenge packet G_C from surviving chat-derived findings.

Each challenge finding is tested against D0 without editing D0.

Required result:

- survives;
- fails;
- duplicates existing content;
- reveals a defect in D0;
- reveals only missing provenance.

### Recovered PD source: PROTOCOL — Phase F — Ordered interaction experiments

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase F — Ordered interaction experiments”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Only after independent baselines.

Priority sequences:

1. H1 -> H4
2. H4 -> H1
3. H2 -> H4
4. H1 -> H4 -> H1

For an ordered pair define incremental interaction yield:

\[
D_{i\rightarrow j}(C)
=
H_j(H_i(C))
\setminus
H_j(C)
\]

A claimed order effect requires a normalized finding that is absent from the independent H_j baseline and appears after H_i.

### Recovered PD source: PROTOCOL — Phase I — Reduction

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase I — Reduction”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

A method or operation can be merged or removed only when all demonstrated behavior it contributes is recoverable elsewhere.

Reduction failure criterion:

A proposed simplification loses a demonstrated finding, distinction, order effect, provenance dependency, epistemic or analytic-eligibility output, control behavior, or sensitivity structure.

### Recovered PD source: PROTOCOL — Stop / simplify rule

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Stop / simplify rule”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

After two full D_n cycles, any stage that repeatedly produces ZERO INCREMENTAL YIELD and does not act as a necessary control becomes a deletion candidate.

The protocol itself is therefore subject to the same reduction program.

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-08 — Dynamic audit-operation mathematics

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-08 — Dynamic audit-operation mathematics”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-PROT-001 epistemic sequence
- FM-PROT-002 semantic signature
- FM-PROT-003 equivalence
- FM-PROT-004 specialization
- FM-PROT-005 composition

Job

Recover mathematical semantics of the successful historical audit protocol.

Current verdict

The semantic-signature representation is richer than the older linear sequence but does not supersede the sequence's historical/epistemic job. These are likely COMPLEMENTARY levels.

Equivalence/specialization/composition remain candidate relations rather than established full theory.

Audit status: OPEN.

---

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 3. Computational complexity

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “3. Computational complexity”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

For an explicitly supplied finite hypergraph H:

- membership J in Sens is polynomial by checking whether some D in H satisfies D subseteq J;
- checking S in Det is polynomial by checking S intersects every D in H;
- checking a supplied S is inclusion-minimal determining is polynomial by Det(S) plus
  failure of Det(S\{i}) for every i in S;
- finding a determining set of size <= k is HITTING SET and is NP-complete;
- enumerating all MinDet is therefore an output-sensitive transversal-enumeration problem.

These are complexity properties of a finite explicit-input implementation, not new
semantic assumptions.

MinSens is directly obtained by deleting nonminimal edges from explicit H. Complexity can
be higher when A/q/lambda are accessed only through oracles because H itself must then be
discovered. Access-model complexity remains implementation-relative and is not required
for mathematical closure of the operator.

## 8. Execution architecture

Freeze the declared frame; PDAudit calls PD once and adds supplied coverage evaluations. Reevaluate on a changed frame. Full configured recurrence remains unqualified.

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

PD and PDAudit share a module and base calculation. The host supplies semantic cases, result meaning, admissibility and optional audit providers. Other tool consumers remain candidates for investigation; no shared Core primitive is assumed.

## 10. Implementation correspondence

Candidate [Tools/pd.py](../../Tools/pd.py) combines the existing Take-5 native cores in one standard-library module with independent run_pd and run_pd_audit entry points. The audit function reuses PD directly without a second import or duplicate implementation. Other helper operations remain local until a genuine shared consumer is demonstrated. This is reference material for redesign, not a final implementation.

`result_partition` realizes fixed-frame partitioning, `minimal_sensitive_sets` realizes support reduction, and `run_pd` / `run_pd_audit` expose the two operations.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Deferred runtime: code and test locators are from pinned repository source; no execution or portable qualification of PD/PDAudit is claimed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify source-level candidate evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| PD/PDAudit/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_empty_domain_open`, `test_invalid_equivalence_open` | OPEN — Declared domain and equivalence admission have source-level test locators; provider authenticity and current execution remain deferred. |
| PD/PDAudit/I02 | [§5](#5-mathematical-model) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_minimal_support`, `test_representation_collapse` | OPEN — Source test locators cover support and collapse; full result semantics remain open. |
| PD/PDAudit/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_audit_preserves_base_result_and_coverage` | OPEN — Source test locator distinguishes base result and coverage; broader provider handoff remains open. |
| PD/PDAudit/I04 | [§11](#11-verification-and-evidence) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_audit_missing_domain_open` | OPEN — Source test locator for missing domain; case and representation coverage beyond supplied frame remain open. |
| PD/PDAudit/F01 | [§4](#4-mathematical-foundations) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_invalid_equivalence_open` | OPEN — Source test locator for equivalence validity; full historical assumptions remain unreconciled. |
| PD/PDAudit/F02 | [§5](#5-mathematical-model) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_minimal_support` | OPEN — Finite quotient and support code/test located; wider sensitivity model remains open. |
| PD/PDAudit/F03 | [§6](#6-mathematical-justification) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_representation_collapse` | OPEN — Source-level counterexample fixture located; general proof and historical equivalence remain open. |
| PD/PDAudit/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/pd.py`: `run_pd, run_pd_audit, _fixed_partition, _minimal_sensitive_sets` | `Tests/test_pd.py`: `test_empty_domain_open`, `test_audit_preserves_base_result_and_coverage` | OPEN — Fixed-frame limits and audit coverage locators; open-domain discovery and deferred runtime qualification remain open. |

## 11. Verification and evidence

Initial [test_pd.py](../../Tests/test_pd.py) covers minimal support, representation collapse, missing cases, invalid equivalence and reuse of PD by PDAudit. Add independent oracle comparisons against brute-force finite supports, mutable-provider and arity tests, malformed inputs, actual coverage evidence, immutable raw results, normalization separation, analytic eligibility and zero-yield accounting, plus configured and fresh-chat execution. Initial tests are not yet a certificate.

### Recovered PD source: PROTOCOL — Phase A — Independent D0 baselines

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase A — Independent D0 baselines”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Run each H1–H4 in an isolated context containing only:

- D0;
- that method's packet;
- the common target statement.

Do not expose a run to another run's output.

Run each method twice:

- H1-D0-R1
- H1-D0-R2
- H2-D0-R1
- H2-D0-R2
- H3-D0-R1
- H3-D0-R2
- H4-D0-R1
- H4-D0-R2

The duplicate runs test execution variance.

##### Native and controlled modes

H1 and H2 run in native mode.

H3 and H4 require two distinctions:

NATIVE mode:
The method constructs the admissible space/frame it needs from D0.

CONTROLLED mode:
H3 and H4 receive the same explicitly frozen target and admissible specification space so operator differences can be separated from input-construction differences.

Do not compare H3 and H4 as operators until a controlled-mode comparison exists.

### Recovered PD source: PROTOCOL — Phase C — Independent C0 baselines

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase C — Independent C0 baselines”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

After the exact C0 transcript is materialized and hashed, repeat H1–H4 independently on C0.

Use the same isolation rule and duplicate-run rule.

### Recovered PD source: PROTOCOL — Phase G — Promotion

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase G — Promotion”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Validated repairs produce D1.

D0 remains immutable evidence.

Promotion requires:

- defect or omission identified;
- grounds recorded;
- proposed change recorded;
- expected effect recorded;
- non-regression obligations recorded.

### Recovered PD source: PROTOCOL — Phase H — Regression rerun

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Phase H — Regression rerun”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Run the same baseline suite on D1.

A successful repair cycle must show no loss of previously supported findings or distinctions, and at least one material improvement from the following:

- the targeted defect disappears;
- chat–document delta shrinks;
- an unnecessary operation becomes demonstrably redundant;
- representation-sensitive ambiguity is preserved more accurately.

### Recovered PD source: PROTOCOL — Critical validity rule

*Source: [protocol/PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md), section “Critical validity rule”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

A run executed in a context that has already seen another audit's findings is not an independent baseline.

Label it PILOT or ORDERED-COMPOSITION, never INDEPENDENT.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 1. Purpose

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “1. Purpose”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Test PD prospectively or pseudo-prospectively without allowing later outcomes to shape the frozen PD findings.

The primary target is incremental detection capacity relative to comparator methods, not merely a high raw hit rate.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 2. Case-admission gate

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “2. Case-admission gate”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

A candidate case is eligible only when all required conditions hold.

For software/system-architecture cases:

1. the target is a real software or technical system, not a documentation/template repository;
2. the case contains project-specific architecture evidence before the cutoff;
3. there is enough pre-cutoff material to reconstruct a meaningful architecture state;
4. for a historical holdout, there is enough post-cutoff history to evaluate at least some frozen findings; for a prospective holdout, a preregistered observation window, outcome criteria and acquisition plan make later evaluation feasible without requiring outcomes to exist at admission;
5. the cutoff can be enforced using immutable commits, releases, dated artifacts, or equivalent records;
6. the PD and comparator analysts do not inspect the post-cutoff outcome record before their outputs are frozen; any historical outcome-availability screening is conducted using non-outcome metadata or by a separate curator whose exposure is recorded and not communicated to the analysts;
7. the case was not deliberately chosen because a known later failure conveniently fits a PD claim.

A case failing the gate is rejected before scoring. Record every screened case, its admission decision and grounds before reveal; do not remove cases after outcomes are known. A pseudo-prospective run cannot claim model-blinding merely because external retrieval was restricted.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 3. Pre-registration

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “3. Pre-registration”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Before analysis, freeze:

- case identifier;
- case-selection rule;
- cutoff date/version;
- admissible pre-cutoff source set;
- comparator method(s);
- scoring rule, including the unit of finding, duplicate/overlap normalization, severity criteria, treatment of unscorable claims and adjudication procedure;
- equivalent source access and declared analysis budgets for PD and comparators;
- any known prior exposure to the case or its outcomes;
- what counts as direct, partial, unsupported, and contradicted evidence;
- stopping rule for the pre-cutoff analysis.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 4. Blind analysis phase

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “4. Blind analysis phase”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Use only pre-cutoff evidence.

Produce two separate outputs:

1. PD output;
2. comparator output.

The PD output records at least:

- current architecture alternatives;
- hidden or weakly grounded selectors;
- representation-sensitive requirements;
- missing distinctions;
- discriminating information requests;
- robust versus vulnerable decisions;
- predicted failure or revision frontiers;
- epistemic/action licenses and their grounds.

Do not rewrite the PD output after reveal.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 5. Freeze

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “5. Freeze”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Before reveal:

1. serialize both outputs;
2. compute cryptographic hashes of both serialized outputs and retain their immutable copies; if this is unavailable, label the run an unverified freeze rather than an independently validated holdout;
3. record the exact pre-cutoff snapshot identity;
4. record the time/date of freeze;
5. record any unavailable evidence.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 6. Reveal and scoring

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “6. Reveal and scoring”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Only after freeze, inspect post-cutoff evidence.

For each frozen claim assign:

- 2 = direct confirmation;
- 1 = partial confirmation;
- 0 = evaluable but not demonstrated;
- -1 = contradiction.

Do not score mere plausibility as confirmation. Record unevaluable claims separately as UNSCORABLE, not zero, and publish their count and grounds. Preserve frozen claim wording; matching and scoring occur in a separate ledger. Where possible use independent adjudicators blinded to method identity and record disagreements. If unavailable, identify the assessment as same-context or non-blinded.

Also record:

- false positives;
- missed later architecture changes;
- findings already produced by comparators;
- genuinely incremental PD findings;
- findings that cannot be evaluated from the available future record.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 7. Incremental-yield target

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “7. Incremental-yield target”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

The central validation quantity is not raw PD score.

A first working object is:

\[
\Delta_{PD}
=
\operatorname{Confirmed}(PD)
\setminus
\operatorname{Confirmed}(Comparators)
\]

with overlap judged at the level of substantive finding, not wording. Define Confirmed as the deduplicated findings receiving direct confirmation; report partial confirmation separately. Comparators denotes the union of their confirmed findings on the same case and evidence basis. An incremental finding does not by itself establish net superiority; assess missed findings, contradictions, unscorable claims and costs as well.

Where useful also record:

- precision-like confirmed / scorable findings;
- contradiction rate;
- unsupported rate;
- comparator overlap;
- severity/materiality of incremental findings.

No single aggregate metric is yet canonical.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 8. Acquisition-sensitive scoring

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “8. Acquisition-sensitive scoring”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

When a PD finding claims that a decision depends on missing external information, score separately:

1. whether the missing information was genuinely external to the frozen internal state;
2. whether later acquisition changed the admissible architecture space or action license;
3. whether PD identified the correct discriminator before reveal.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 9. Semantic-role recurrence scoring

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “9. Semantic-role recurrence scoring”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

When PD predicts recurrence under a renamed abstraction, the match requires more than name similarity.

Record whether the later element preserves materially the same:

- system role;
- dependency position;
- failure mode;
- lifecycle/retirement problem;
- information-flow or compatibility function.

A mere lexical rename is not enough.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 10. Validation classes

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “10. Validation classes”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Classify evidence as:

- FORMATIVE APPLICATION — case helps generate or repair PD;
- TOOL-BLINDED HISTORICAL PILOT — future data hidden during the active run, but public-history contamination cannot be ruled out;
- MODEL-BLINDED HISTORICAL HOLDOUT — model access to future outcome is credibly excluded;
- PROSPECTIVE HOLDOUT — PD output frozen before the future outcome exists;
- REPLICATION — previously specified protocol rerun on new cases.

Do not collapse these evidence classes.

### Recovered PD source: HOLDOUT_VALIDATION_PROTOCOL — 11. Stop and escalation rules

*Source: [protocol/HOLDOUT_VALIDATION_PROTOCOL.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/HOLDOUT_VALIDATION_PROTOCOL.md), section “11. Stop and escalation rules”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

Stop or reject the case when:

- the cutoff cannot be enforced;
- outcome leakage is discovered before freeze;
- the historical case lacks enough future evidence to score material claims, or the preregistered prospective observation window has ended without enough evidence; a prospective case awaiting its scheduled reveal remains OPEN rather than rejected solely because the future outcomes do not yet exist;
- scoring categories have to be changed after seeing the future;
- the case-selection rule was outcome-driven.

Protocol changes learned from one pilot apply only to later cases unless the earlier case is explicitly rescored under a predeclared retrospective rule.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 11. Raise-the-Ceiling result

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “11. Raise-the-Ceiling result”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

Previous ceiling:
a definition of Sens and MinSens.

New ceiling:
an exact characterization theorem connecting the existing MinSens object to a cross-result hypergraph, plus a new necessary-and-sufficient characterization of global result-determining coordinate sets as hypergraph transversals / factorization bases / partition refinements.

Strict gain:
- explains what MinSens mathematically is;
- separates local contrast from global determination;
- supplies exact existence/failure states;
- supplies necessary-and-sufficient conditions;
- exposes representation collision as factorization failure;
- yields representation-invariance conditions;
- blocks causal overinterpretation.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 8. Hostile tests

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “8. Hostile tests”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

#### H1 empty result variation
|Q|=1 gives H=emptyset. Sens=emptyset. The empty coordinate set determines q.
PASS.

#### H2 representation collision
Same lambda value with different q gives emptyset in H. No hitting set exists because no
set intersects the empty edge. q does not factor through lambda.
PASS.

#### H3 incomparable local minima
H contains {a,b} and {c}. MinSens preserves both.
PASS.

#### H4 global/local separation
H={{a,b},{c}} gives MinSens={{a,b},{c}} but MinDet={{a,c},{b,c}}.
Therefore local minimal differences and global minimal determining bases are demonstrably
different.
PASS.

#### H5 refinement monotonicity
An adequate coarse representation remains adequate after adding information. Removing
information can create collision.
PASS.

#### H6 arbitrary recoding
Replacing two coordinates by one injective joint code preserves q but changes coordinate
support geometry. Hence unrestricted MinSens invariance is false.
PASS.

#### H7 plural-result contrast
Quotienting result sets by a declared equivalence restores the same theorem schema.
PASS.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 9. Exhaustive finite regression

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “9. Exhaustive finite regression”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

An exhaustive machine check was run over every binary result labeling of the full Boolean
cube in dimensions 1, 2, and 3: 276 result maps total.

For every map, minimal transversals of H_lambda exactly equaled the directly computed
minimal coordinate subsets S satisfying

lambda_S(a)=lambda_S(b) => q(a)=q(b).

Result: PASS 276/276.

This is regression evidence, not a proof; Theorem 5 supplies the proof.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

Current candidate has optional coverage fields and mutable containers; audit enforcement and full qualification remain OPEN.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Investigate whether audit controls can be enforced rather than declared as Boolean flags. The existing candidate returns mutable result containers and optional coverage fields; flags are not independent proof. Examine host/provider boundaries, resource bounds for quadratic pair comparison, fixed-frame versus expanded-frame discovery, and whether other tools legitimately reuse PD. Preserve both entry points unless later evidence warrants a change.

### Recovered PD source: FORMAL_CORE — 7. Current limitations

*Source: [theory/FORMAL_CORE.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_CORE.md), section “7. Current limitations”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

The current formal core does not establish

- that any represented admissible space is globally exhaustive;
- that a fixed target, bearer, partition, aggregation rule, or representation family is uniquely correct when alternatives remain admissible;
- that the certificate taxonomy in Section 5 is complete;
- that every historical theorem has been recovered with its original proof and notation;
- that the dynamic historical PD protocol has already been reduced to one final operator basis;
- that formal target determinacy alone establishes task-relative fidelity of a real definition.

These remain explicit open dependencies.

### Recovered PD source: FORMAL_INVENTORY — H. Historical formal results whose exact theorem statements still need recovery

*Source: [theory/FORMAL_INVENTORY.md](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_INVENTORY.md), section “H. Historical formal results whose exact theorem statements still need recovery”. Predecessor material; not reconciled or independently qualified in Personal-Tools.*

##### FM-HIST-001 — Stable-claim antitonicity
Job: historical theorem/result.
Status: PARTIAL.
Exact theorem statement: NOT YET RECOVERED.

##### FM-HIST-002 — Result-completeness closure
Job: historical closure theorem/result.
Status: PARTIAL.
Exact theorem statement: NOT YET RECOVERED.

##### FM-HIST-003 — False-closure / nonidentifiability
Job: historical negative result.
Status: PARTIAL.
Exact theorem statement: NOT YET RECOVERED.

##### FM-HIST-004 — Restricted Set-Cover hardness
Job: complexity result for minimal result-complete attack bases.
Status: PARTIAL.
Exact theorem statement and reduction: NOT YET RECOVERED.

##### FM-HIST-005 — Recursive complementarity / non-submodularity

### Recovered predecessor material: FORMAL_RESULT_REGISTER — Cluster FR-10 — Historical theorem backlog

*Source: [original section](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/theory/FORMAL_RESULT_REGISTER.md), “Cluster FR-10 — Historical theorem backlog”. Predecessor model or evidence; not synthesized or adopted.*

Members

- FM-HIST-001 stable-claim antitonicity
- FM-HIST-002 result-completeness closure
- FM-HIST-003 false-closure/nonidentifiability
- FM-HIST-004 restricted Set-Cover hardness
- FM-HIST-005 recursive complementarity/non-submodularity

Job

Preserve previously derived mathematical results whose exact statements are not currently in the canonical corpus.

Current verdict

No adjudication permitted yet. Exact statement + assumptions + proof/counterexample must be recovered first.

Audit status: BLOCKED ON RECOVERY.

---

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001 — 13. Remaining OPEN mathematics

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_001.md), section “13. Remaining OPEN mathematics”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

1. Infinite-coordinate existence/compactness conditions for MinDet.
2. Computational complexity of finite MinSens/MinDet under different access models to A and q.
3. Morphisms between non-isomorphic admitted representations and the strongest invariant recoverable across them.
4. Extension from deterministic q to set-valued/plural result correspondences.
5. Whether COMPARE/DISCRIMINATE reduces exactly to DIFFERENTIATE using this hypergraph formulation.
6. Whether this operator plus generators/controls reconstructs historical PDAudit behavior without loss.

Disposition: ACCEPT_AS_DIFFERENTIATE_MATH_BASELINE_CANDIDATE.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 11. What remains outside operator-math closure

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “11. What remains outside operator-math closure”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

These are live research/runtime questions, not holes in the operator definition:

- global exhaustiveness of A or Lambda;
- discovery of the correct target/equivalence/frame;
- empirical utility of DIFFERENTIATE inside configured tools;
- efficient oracle algorithms for enormous/implicit A;
- full historical dynamic PDAudit reduction;
- completeness/minimality of the entire operator basis.

They belong to K/G/M/C/S/R, computational implementation, or whole-system theory.

### Recovered foundation: DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002 — 12. Closure status

*Source: [original research](https://github.com/thytabakman-jpg/Reaserch/blob/1ded5516a06cb6b25deb68798d3722ede5867863/Projects/Mathematics%20and%20Formal%20Methods/PD/research-web/operators-and-composition/mathematics/DIFFERENTIATE_SENSITIVITY_DETERMINACY_PASS_002.md), section “12. Closure status”. Source-relative account retained for later synthesis; no promotion or independent verification is implied.*

DIFFERENTIATE fixed-frame mathematical core:
CLOSED RELATIVE TO DECLARED SEMANTICS.

The word CLOSED does not mean global mathematical exhaustiveness. It means every
identified operator-local proof obligation from Pass 001 has either:
(a) been proved,
(b) been given exact existence/failure conditions,
(c) been reduced to the operator,
or
(d) been typed outside the operator boundary with grounds.

Next operator selection can now proceed from the revised operator frontier, not the
obsolete 12-operator list.

## 13. Sources and provenance

Sources: [PD native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd.py), [PDAudit native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd_audit.py), [four-tool recovery](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/FOUR_TOOL_STRONG_REALITY_RECOVERY_162_2026-09-27.md), [protected tests](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/tests/test_four_tool_recovery_20260927.py). Existing source evidence is not a full configured qualification of the new module.


## Goal clarification and result-sensitive questions

PD can be applied to a finite set of source-grounded missing-information hypotheses. Each case maps to its candidate goal effect through `rho`; each representation coordinate is a yes/no question's predicted answer for that case. `minimal_sensitive_sets` identifies the smallest question-coordinate sets that distinguish different goal effects. A question outside every minimal sensitive set does not distinguish the declared outcomes and is not credited as result-sensitive. This is relative to the supplied hypotheses and answer predictions; PD does not establish that those hypotheses are exhaustive or that their evidence is true.

## Optional application: visual and temporal distinctions

For a fixed visual-analysis frame, separate concept identity, role, representation channel, direction, temporal phase, visible evidence and evaluator judgment. Compare a common family vocabulary with its discriminating features; distinguish a shared shape from a shared meaning, and a smooth transition from a successful teaching transition. Where the host supplies declared encodings, Pedagogy's visual-distinction audit can identify comparison gaps; use Show Me The Math for measured geometry or render traces and Prose for label meanings. Do not convert a design preference into an independently established perceptual or learner effect. This is application guidance for existing PD/PDAudit operations, not an additional mandatory preflight.
