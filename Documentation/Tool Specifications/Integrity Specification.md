# Integrity Specification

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

Integrity (legacy Orphan/Ghost, OrphanScan, Ghost) audits the adequacy of required realizations and grounding of active realizations relative to a job, basis and time. It is a directional support audit, not a generic architecture replacement. Forward-realization defects are legacy orphans; reverse-grounding defects are legacy ghosts.

## 2. Success conditions and invariants

Keep the two directions explicit. Adequate support may require several compatible terminal-grounded routes jointly covering obligations. Return inclusion-minimal certificates, preserve redundant alternatives, distinguish proven failure from incomplete search, classify supported conflict separately, and identify affected result-sensitive dependents. Do not infer validity from a reference's existence.

## 3. Inputs, outputs and state

Inputs: object, direction (FORWARD_REALIZATION or REVERSE_GROUNDING), job/basis identifiers, nonempty obligation set, named routes with covered obligations and tri-state terminal validity, explicit incompatible route pairs, tri-state route-domain completeness and dependent adjacency. A bounded search limit applies. Output: PASS/FAIL/OPEN for that directional query, minimal certificates, defect label where failure is established, and reopen candidates. Conflict between independently supported claims is a separate intended operation; it remains OPEN in the initial kernel.

## 4. Mathematical foundations

Let O be finite obligations, R admitted candidate routes, cover(r) subset O, terminal(r) in {true,false,unknown}, and incompatibility relation I on route pairs. A valid family F subset R contains only terminal-valid routes and no incompatible pair. Pairwise compatibility is the bounded specialization; arbitrary higher-order compatibility is a research obligation. D maps a changed object to its result-sensitive direct dependents.

## 5. Mathematical model

Adeq(F) iff F is valid and union_{r in F} cover(r) contains O. Cert= inclusion-minimal adequate families. PASS if Cert is nonempty; FAIL if none exists and the route domain and relevant validity are complete; otherwise OPEN. Orphan_J(a) iff a is required and forward realization fails. Ghost_J(b) iff b is active and reverse grounding fails. Invocation asserts the relevant required/active status as host input. ReopenSet_J(x)={x} union D⁺(x), using supplied result-sensitive adjacency, for an established defect; potential dependents of unresolved support are likewise reported as candidates, not proven causal impacts.

## 6. Mathematical justification

Finite enumeration by ascending cardinality, excluding supersets of prior certificates, yields every inclusion-minimal adequate compatible family. Two routes can jointly cover obligations even when neither does alone. No adequate known family does not imply failure if an unknown route could matter or the domain is incomplete. Reachability computes the dependency cone relative to the admitted graph, not undiscovered edges.

## 7. Algorithms and complexity

Normalize and validate routes, reject unknown incompatibility IDs, enumerate combinations of terminal-valid routes up to the explicit route bound, test pairwise compatibility and union coverage, and retain minimal certificates. For n routes and m obligations, worst-case exponential O(2^n(n²+nm)) plus subset-comparison costs; use a hard candidate bound of at most 16 known valid routes. Reachability is O(V+E). Larger valid route sets yield OPEN without pretending exhaustive search.

## 8. Execution architecture

Independent synchronous bounded directional invocation. The host freezes job, basis, time, obligation and route meaning, terminal validity, compatibility and result-sensitive edges. Invoke separately for each required or active object. Full support discovery, arbitrary compatibility, supported conflict and iterative re-entry are OPEN; no legacy closure or controller imported.

## 9. Composition and dependencies

Only standard library imports; no other tool dependency. Independent host evidence is required for completeness and terminal validity. The tool reports support evidence and dependent candidates without editing or repairing objects.

## 10. Implementation correspondence

[integrity.py](../../Tools/integrity.py) implements run_integrity, minimal route certificates and reopen_set. It realizes bounded set-cover and reachability, not arbitrary semantic route discovery, supported-conflict adjudication or global integrity.

## 11. Verification and evidence

[test_integrity.py](../../Tests/test_integrity.py) supplies tests for joint support, incompatible routes, incomplete domain, unknown terminal status, both directional failure labels and transitive reopening. Tests supplied, not yet recorded as executed. Evidence licensing, conflict, coverage and full qualification remain OPEN.

## 12. Alternatives and open questions

Investigate hypergraph compatibility, efficient minimal cover enumeration, alternative redundant certificates, obligation generation, explicit supported-conflict semantics and result-sensitive graph validation. Preserve the distinction between unknown completeness and actual absence.

## 13. Sources and provenance

Legacy [Orphan/Ghost CTIR](https://github.com/thytabakman-jpg/Reaserch/blob/2869bacef9978da0397b698f3fbc221a4cb7165b/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/portable-20/ctir/orphan-ghost-conflict_CTIR_001_2026-09-26.json) (blob 0cc4e13a5d8212f2128fc3de96a8b5be5f907978) defines directional adequacy, multi-route support, terminal grounding, minimal certificates and reopening. Integrity is the authorized new name. The bounded pairwise-compatible implementation is a new specialization. Source retirement and full research recovery remain OPEN. [Documentation standard](../Tool%20Documentation%20Standard.md).
