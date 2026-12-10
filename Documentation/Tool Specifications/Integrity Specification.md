# Integrity Specification

## Practical orientation

**Question:** Does an object have sufficient compatible support?

**Example:** Two routes can cover separate obligations but be incompatible together. Forward realization differs from reverse grounding.

**Native starting points:** `Tools.integrity.run_integrity`, `Tools.integrity.minimal_certificates`, `Tools.integrity.reopen_set`.

**Inputs:** Direction, object/job/basis, obligations, routes and compatible coverage evidence.

**Interpretation boundary:** ORPHAN and GHOST findings depend on admitted completeness; incomplete evidence remains OPEN.

**Transfer exercise:** What makes two routes covering a and b a compatible certificate?

**Related tools:** Architect finds relationships; Verify assesses witnesses. These are optional routes, not required invocations.


Version: 1.6 | Status: initial greenfield specification and bounded native candidate; full qualification OPEN.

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

Integrity (legacy Orphan/Ghost), a directional support audit.

### 1.2 Purpose and problem

Detect absent required realizations and ungrounded active realizations without mistaking references for support.

### 1.3 Governing goal and goal type

A declared object/job and obligation set; evaluate forward realization or reverse grounding on the admitted support basis; success is a valid support certificate, established defect or faithful OPEN/conflict disposition. Standing tool function; developing and validating the capability is a capability target, while a specific invocation has a bounded task target.

### 1.4 User and task goal alignment

The user's audit question defines direction and scope; obligations are grounded in the object's governing job rather than inferred from labels.

### 1.5 Roles and responsibilities

Own directional support/certificate evaluation; host supplies obligations, terminal validity and route-completeness evidence; repair is external (§9).

### 1.6 Scope and applicability

Named compatible routes, obligations and tri-state validity/completeness under a bounded search basis.

### 1.7 Non-goals and ownership boundaries

Not general architecture analysis, automatic repair or proof from link existence.

### Contract detail and recovered foundations

Integrity (legacy Orphan/Ghost, OrphanScan, Ghost) audits the adequacy of required realizations and grounding of active realizations relative to a job, basis and time. It is a directional support audit, not a generic architecture replacement. Forward-realization defects are legacy orphans; reverse-grounding defects are legacy ghosts.

## 2. Success and governing conditions
<a id="2-success-conditions-and-invariants"></a>

### 2.1 Success criteria

Inclusion-minimal compatible support certificates or an evidence-licensed failure/OPEN/conflict outcome, with affected dependents where supported.

### 2.2 Completion and reopening criteria

Reassess on changed routes, obligation or terminal evidence; incomplete search is not established failure.

### 2.3 Constraints

Declared direction, route compatibility, obligation coverage and validity evidence.

### 2.4 Invariants

Preserve forward/reverse distinction, alternate certificates and uncertainty.

### 2.5 Optimization objectives

Certificate inclusion-minimality is a scoped property; efficient search must preserve completeness claims and alternatives.

### 2.6 Authority and gates

No editing authority; PASS/FAIL claims require the corresponding evidence.

### Contract detail and recovered requirements

Keep the two directions explicit. Adequate support may require several compatible terminal-grounded routes jointly covering obligations. Return inclusion-minimal certificates, preserve redundant alternatives, distinguish proven failure from incomplete search, classify supported conflict separately, and identify affected result-sensitive dependents. Do not infer validity from a reference's existence.

## 3. Inputs, outputs and state

Inputs: object, direction (FORWARD_REALIZATION or REVERSE_GROUNDING), job/basis identifiers, nonempty obligation set, named routes with covered obligations and tri-state terminal validity, explicit incompatible route pairs, tri-state route-domain completeness and dependent adjacency. A bounded search limit applies. Output: PASS/FAIL/OPEN for that directional query, minimal certificates, defect label where failure is established, and reopen candidates. Conflict between independently supported claims is a separate intended operation; it remains OPEN in the initial kernel.

## 4. Mathematical foundations

Let O be finite obligations, R admitted candidate routes, cover(r) subset O, terminal(r) in {true,false,unknown}, and incompatibility relation I on route pairs. A valid family F subset R contains only terminal-valid routes and no incompatible pair. Pairwise compatibility is the bounded specialization; arbitrary higher-order compatibility is a research obligation. D maps a changed object to its result-sensitive direct dependents.

## 5. Mathematical model

Adeq(F) iff F is valid and union_{r in F} cover(r) contains O. Cert= inclusion-minimal adequate families. PASS if Cert is nonempty; FAIL if none exists and the route domain and relevant validity are complete; otherwise OPEN. Orphan_J(a) iff a is required and forward realization fails. Ghost_J(b) iff b is active and reverse grounding fails. Invocation asserts the relevant required/active status as host input. ReopenSet_J(x)={x} union D⁺(x), using supplied result-sensitive adjacency, for an established defect; potential dependents of unresolved support are likewise reported as candidates, not proven causal impacts.

### Recovered source passage: State-relative support model

*Source: [ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md), original section “State-relative support model”. Historical model; not reconciled or adopted by this recovery pass.*

Direction:

d in {FORWARD_REALIZATION,REVERSE_GROUNDING}.

Protected obligation set:

Q_{J,t}(x,d).

Admitted support routes:

Routes_{J,K,t}(x,d).

For route r:

Sat(r) subseteq Q_{J,t}(x,d).

Adequate support:

AdeqSupport_{J,K,t}(x,d)

iff

exists F subseteq Routes_{J,K,t}(x,d)
[
 Compat_J(F)
 and
 union_{r in F} Sat(r)=Q_{J,t}(x,d)
 and
 TerminalValid_{J,K,t}(F)
].

Support certificates are the inclusion-minimal compatible adequate covers:

SupportCert_{J,K,t}(x,d)
=
Min_subseteq
{F : F witnesses AdeqSupport_{J,K,t}(x,d)}.

### Recovered source passage: Status

*Source: [ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md), original section “Status”. Historical model; not reconciled or adopted by this recovery pass.*

Status_{J,K,t}(x,d)
=
PASS
when adequate support is witnessed;

FAIL
when absence of adequate support is certified relative to a licensed complete route/obligation domain;

OPEN
otherwise;

CONFLICT
when incompatible supported resolutions survive and J requires reconciliation.

Then:

Orphan_{J,K,t}(x)
iff
Required_{J,t}(x)
and Status(x,FORWARD_REALIZATION)=FAIL.

Ghost_{J,K,t}(x)
iff
Active_{J,t}(x)
and Status(x,REVERSE_GROUNDING)=FAIL.

### Recovered historical display: Integrity

*Source: [historical System Center](https://github.com/thytabakman-jpg/Reaserch/blob/e71b2d9646711dd80a34d382bdb7ba1f555b07f8/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/Show%20Me%20the%20Math%20System%20Center%20Mathematics%20v1.md#811-orphan_ghost_conflict). Original colour/status and competing generation displays retained as historical claims, not current certification.*

The parent canonical FullMath remains partial:

$$
\boxed{
\color{red}{
FullMath(ORPHAN\_GHOST)
}
}
$$

Recovered directional support mathematics:

$$
\color{green}{
Orphan_J(a)
\iff
Required_J(a)
\land
RealizationSet_J(a)\text{ has no adequate member}
}
$$

$$
\color{green}{
Ghost_J(b)
\iff
Active_J(b)
\land
SupportSet_J(b)\text{ has no adequate member}
}
$$

Dependency-sensitive reopening:

$$
\color{green}{
ReopenSet_J(x)
=
\{x\}
\cup
Dep^{+}_J(x)
}
$$

restricted by result sensitivity.

Directional factorization:

$$
\color{green}{
Orphan
=
Defect(x,FORWARD\_REALIZATION)
}
$$

$$
\color{green}{
Ghost
=
Defect(x,REVERSE\_GROUNDING)
}
$$

Failure claims remain basis-relative because route/domain completeness determines whether absence of support is FAIL or OPEN.

Source Projects/Tool and System Research/ImprovementCore/tool-ecosystem/ORPHAN_GHOST_MTA_RECURSIVE_RUN_002_2026-09-24.md

**Generation 002 refinement (CTIR V6) — Orphan / Ghost.**

#### Orphan / Ghost

[
\color{green}{
AdeqSupport_{J,K,t}(x,d)
\iff
\exists F\subseteq Routes_{J,K,t}(x,d)
[
Compat_J(F)
\land
\bigcup_{r\in F}Sat(r)=Q_{J,t}(x,d)
\land
TerminalValid(F)
]
}
]

[
\color{green}{
Orphan(x)
\iff
Required(x)
\land
Status(x,FORWARD\_REALIZATION)=FAIL
}
]

[
\color{green}{
Ghost(x)
\iff
Active(x)
\land
Status(x,REVERSE\_GROUNDING)=FAIL
}
]

Coverage uncertainty yields OPEN. It does not make the classifier undefined.

**Return to Generation 001.**

<a id="recovered-completeness-and-resolution-boundaries"></a>

### Recovered completeness and resolution boundaries

Historical candidate refinement to the support model; independent semantic qualification and implementation remain OPEN. A complete route catalogue is not a complete obligation basis. Distinguish candidate coverage (every relevant object inspected) from obligation coverage (all required properties and relations represented). For a job J, the inspection universe may be extended from observed objects to Observed ∪ Expected_J, where an independently admitted expectation generator supplies required but uninstantiated objects. A missing expected object can therefore be detected even when no produced artifact is individually orphaned. The generator's coverage remains a separate obligation.

Where delivery is required, define Consumers_J(x) and PropagatedTo_J(x,c). Complete propagation on the admitted consumer basis requires a PASS for every required consumer c; an unverified consumer basis leaves broader completeness OPEN. Receipt of a result is not itself proof of its support.

Where J requires unique authoritative resolution, multiple valid paths are permissible if their resolutions are equivalent under J. Two supported incompatible resolutions constitute a conflict on that basis, not a mere path-count anomaly. Unknown equivalence remains OPEN. Require independent evidence of resolution equivalence and of the relevant path domain before claiming confluence.

Recovery provenance: [transfer-036](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-036), [transfer-037](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-037), [transfer-038](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-038); the pinned entries preserve the original report, line ranges, and source blob. This integrates the distinct candidate semantics, not the historical OrphanScan runtime or a completeness certificate.

## 6. Mathematical justification

Finite enumeration by ascending cardinality, excluding supersets of prior certificates, yields every inclusion-minimal adequate compatible family. Two routes can jointly cover obligations even when neither does alone. No adequate known family does not imply failure if an unknown route could matter or the domain is incomplete. Reachability computes the dependency cone relative to the admitted graph, not undiscovered edges.

## 7. Algorithms and complexity

Normalize and validate routes, reject unknown incompatibility IDs, enumerate combinations of terminal-valid routes up to the explicit route bound, test pairwise compatibility and union coverage, and retain minimal certificates. For n routes and m obligations, worst-case exponential O(2^n(n²+nm)) plus subset-comparison costs; use a hard candidate bound of at most 16 known valid routes. Reachability is O(V+E). Larger valid route sets yield OPEN without pretending exhaustive search.

**Exact pruning in the bounded implementation.** For a nonempty obligation set O, discard routes r with cover(r) ∩ O = ∅: removing such a route from an adequate family preserves compatibility and coverage, so no inclusion-minimal certificate can contain it. If the union of the remaining route coverage does not contain O, no subset can be adequate and enumeration returns no certificates. Otherwise enumerate the remaining routes in their original order with the original minimality and incompatibility tests. The original 16-route admission bound and empty-obligation helper semantics are unchanged. Blank object, job, basis and route identifiers are rejected; they cannot certify support.

Qualification: [exact source](https://github.com/thytabakman-jpg/Personal-Tools/commit/addf16843f8ee47a26427df82a1f29f0cd4d8b1b), [desktop receipt](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47708270435). All 261 regression tests and 20,780 exact ordered-output equivalence cases passed. Three 16/10-route fixtures measured median old/new elapsed times of 0.366 s/0.000020 s (impossible coverage), 0.330 s/0.000044 s (14 irrelevant routes), and 0.00268 s/0.00221 s (dense control). These are workload-specific observations, not universal speed guarantees. Scope remains bounded.

## 8. Execution architecture

Independent synchronous bounded directional invocation. The host freezes job, basis, time, obligation and route meaning, terminal validity, compatibility and result-sensitive edges. Invoke separately for each required or active object. Full support discovery, arbitrary compatibility, supported conflict and iterative re-entry are OPEN; no legacy closure or controller imported.

### Recovered source passage: Reopen rule

*Source: [ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md](https://github.com/thytabakman-jpg/Reaserch/blob/56d742f2a5b0bfbf9b124a3492ebc5693c918883/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/ORPHAN_GHOST_FULL_MATH_001_2026-09-26.md), original section “Reopen rule”. Historical model; not reconciled or adopted by this recovery pass.*

Reopen_J(x,delta)

iff delta invalidates every surviving adequate certificate for x
or changes Q, compatibility, authority, correspondence or admitted route basis in a result-sensitive way.

Dependent results are recomputed through the result-sensitive dependency cone.

## 9. Composition, dependencies and responsibility boundaries
<a id="9-composition-and-dependencies"></a>

Only standard library imports; no other tool dependency. Independent host evidence is required for completeness and terminal validity. The tool reports support evidence and dependent candidates without editing or repairing objects.

### Collective ownership and optional composition

Own directional support and grounding certification; identify missing realization or ungrounded active elements on the declared basis. This differs from Architect's organizational judgment, Root Cause's causal judgment and Repair's correction. Accept obligations and evidence directly from any admissible provider; no prior or subsequent tool invocation is mandated. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

[integrity.py](../../Tools/integrity.py) implements run_integrity, minimal route certificates and reopen_set. It realizes bounded set-cover and reachability, not arbitrary semantic route discovery, supported-conflict adjudication or global integrity.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Integrity/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_malformed_obligation_sets_are_not_certificates` | OPEN — Malformed obligation sets rejected; independent truth of supporting evidence remains open. |
| Integrity/I02 | [§5](#5-mathematical-model) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_joint_and_redundant_certificates` | OPEN — Joint/redundant supports distinguished; domain entailment remains host supplied. |
| Integrity/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_incompatible_and_reopen` | OPEN — Incompatibility and reopening checked; actual dependence and semantic handoff remain open. |
| Integrity/I04 | [§11](#11-verification-and-evidence) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_three_route_certificates_against_powerset_oracle` | OPEN — Finite certificate enumeration checked; external support inventory completeness remains open. |
| Integrity/F01 | [§4](#4-mathematical-foundations) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_malformed_obligation_sets_are_not_certificates` | OPEN — Bounded obligation-set domain is checked; formal support assumptions need historical reconciliation. |
| Integrity/F02 | [§5](#5-mathematical-model) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_joint_and_redundant_certificates` | OPEN — Minimal joint certificate relation tested; generalized support logic remains open. |
| Integrity/F03 | [§6](#6-mathematical-justification) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_three_route_certificates_against_powerset_oracle` | OPEN — Powerset oracle supports finite algorithm; general proof and alternative carrier qualification remain open. |
| Integrity/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_incompatible_and_reopen` | OPEN — Reopening demonstrates changed frame limitations; generalization beyond declared supports remains open. |
| Integrity/V01 | [§3](#3-inputs-outputs-and-state) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_malformed_obligation_sets_are_not_certificates` | OPEN — Malformed support certificate rejected; witness independence remains host supplied. |
| Integrity/V02 | [§11](#11-verification-and-evidence) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_three_route_certificates_against_powerset_oracle` | OPEN — Independent finite oracle run; semantic negative coverage remains open. |
| Integrity/V03 | [§2](#2-success-and-governing-conditions) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_joint_and_redundant_certificates` | OPEN — Bounded certificate coverage checked; global support inventory and closure remain open. |
| Integrity/V04 | [§5](#5-mathematical-model) | `Tools/integrity.py`: `run_integrity, minimal_certificates` | `Tests/test_integrity.py`: `test_incompatible_and_reopen` | OPEN — Incompatible certificates and affected reopen paths checked; cross-basis evidence authenticity remains open. |

## 11. Verification and evidence

**Bounded execution receipt (CPython 3.13.5).** Both existing certificate tests passed. The cross-tool test constructs a support certificate for restoration of all observed declared dependency-inventory edges; completeness is relative to those extracted edges. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt.

[test_integrity.py](../../Tests/test_integrity.py) supplies tests for joint support, incompatible routes, incomplete domain, unknown terminal status, both directional failure labels and transitive reopening. Tests supplied, not yet recorded as executed. Evidence licensing, conflict, coverage and full qualification remain OPEN.

### Typed support and finite certificate qualification

The admitted obligation universe and route coverage now require collections of nonblank string IDs, rather than treating bare text as a collection of characters. Coverage outside the obligation universe is rejected; incompatibility pairs are explicit known route IDs. The dependent graph is snapshotted with validated IDs and collections before computing reachability. This realizes the typed carrier in §4. Terminal validity and completeness remain supplied claims. Exhaustively compared the native certificate search with a separate powerset/minimality oracle for three route IDs, two obligations, every route coverage subset, every incompatibility graph and every tri-state terminal assignment (4^3 × 2^3 × 3^3 = 13,824 cases). All minimal families and complete-frame PASS/FAIL/OPEN decisions agreed. This establishes only the finite pairwise compatibility contract, not arbitrary higher-order support or source validity.

## 12. Limitations, alternatives and open questions
<a id="12-alternatives-and-open-questions"></a>

### Established scope and current limitations

General obligation discovery and complete route evidence remain host-dependent; bounded candidate not fully qualified.

These are claim-relative and current-realization boundaries; unqualified or unrealized functionality is not thereby proven impossible. See §§10–11 for implementation and evidence. 

### Detailed alternatives and open obligations

Investigate hypergraph compatibility, efficient minimal cover enumeration, alternative redundant certificates, obligation generation, explicit supported-conflict semantics and result-sensitive graph validation. Preserve the distinction between unknown completeness and actual absence.

## 13. Sources and provenance

Legacy [Orphan/Ghost CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/orphan-ghost-conflict_CTIR_001_2026-09-26.json) (blob 0cc4e13a5d8212f2128fc3de96a8b5be5f907978) defines directional adequacy, multi-route support, terminal grounding, minimal certificates and reopening. Integrity is the authorized new name. The bounded pairwise-compatible implementation is a new specialization. Source retirement and full research recovery remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).
