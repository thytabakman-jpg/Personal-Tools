# Consolidate Specification

## Practical orientation

**Question:** Can redundant material be combined while preserving its role?

**Example:** Identical text in different contexts may have different jobs. Exact units with the same declared role may merge within admitted conditions; relationship-bearing units may remain distinct.

**Native starting points:** `Tools.consolidate.run_consolidate`, `Tools.consolidate.verify_exact_coverage`.

**Inputs:** Exact units, roles, incident edges and optional exact-span witnesses.

**Interpretation boundary:** IMPROVED_IN_EXACT_SCOPE is not global semantic equivalence.

**Transfer exercise:** Why might identical definitions remain separate when one has a consumer relationship?

**Related tools:** Architect examines role distinctions; Verify checks outcome evidence. These are optional routes, not required invocations.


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
A tool for reducing redundant representations and synthesizing complementary information while preserving distinct meaning and necessary relationships.

### 1.2 Purpose and problem
Multiple occurrences of a claim, or overlapping documents, can obscure unique knowledge, authority and dependencies. Consolidation improves information density and coherent ownership, not merely file count.

### 1.3 Governing goal and goal type
For bearer X (an admitted corpus), target T (a more coherent, less redundant representation), interpretation I (declared information, evidence, dependency and ownership basis), and satisfaction relation Sigma, return a justified improved candidate or a faithful unresolved disposition. This is the standing function; each invocation freezes a bounded target.

### 1.4 User and task goal alignment
A single-document synthesis and a multi-file consolidation share a semantic preservation job but have different dependency and mutation obligations.

### 1.5 Roles and responsibilities
Own unit comparison, redundancy disposition, synthesis and preservation accounting. The consumer supplies the target and mutation authority.

### 1.6 Scope and applicability
Text, structured claims and documents with admitted source spans and relationships. Other formats require an explicit representation contract.

### 1.7 Non-goals and ownership boundaries
Do not treat similarity as equivalence, archival history as current authority, or successful consolidation as a truth proof. Do not delete distinct protected information without separate authority.

## 2. Success and governing conditions

### 2.1 Success criteria
At least one meaningful gain in redundancy, organization or accessibility, with no loss of protected content, attribution, qualifications, evidence or functional relationships.

### 2.2 Completion and reopening criteria
All admitted source units and material dependencies have verified dispositions relative to the frozen scope; changed inputs reopen affected comparisons. Unresolved material is retained, not silently excluded.

### 2.3 Constraints
Preserve unique propositions, definitions, quantifiers, logical relations, counterexamples, historical distinctions and provenance.

### 2.4 Invariants and protected capabilities
Every source unit has a surviving representation, justified historical-only witness or explicitly authorized distinct-information removal. Preserve applicable link/anchor behaviour.

### 2.5 Optimization objectives
Reduce redundant representations and unnecessary independent files, minimize navigation burden, improve coherent ownership without scalarizing incomparable gains arbitrarily.

### 2.6 Authority and gates
Separate candidate generation from authorized publication; GO only with supported gain and preserved obligations; otherwise TWEAK, NO-GO or OPEN.

## 3. Inputs, outputs and state

Input: frozen corpus, source unit IDs and spans, context/claim basis, source and target dependencies, intended scope, protection and mutation constraints. Output: consolidated representation, source-to-survivor map, dispositions, unresolved comparisons, dependency changes and scoped verification evidence. State includes classification and comparison frontier, candidate transformations, provenance and rejected edits.

## 4. Mathematical foundations

Let U be the source units and V a candidate representation's units. A unit includes content, contextual interpretation, qualifications, evidence/attribution and relevant relationships. Distinguish equivalence, directional subsumption, partial overlap, contradiction and independence. Semantic comparison requires an admitted relation/witness; exact textual equality is only a candidate when context differs. Under a declared semantics, u subsumed by v means v preserves every protected contribution of u. Unknown comparison stays OPEN.

## 5. Mathematical model

Candidate information preservation relation P_K(u,V) holds when the admitted target representations jointly preserve all protected contributions of u on basis K. Require ∀u∈U: P_K(u,V) or a justified alternative disposition with its evidence. A many-to-one map is valid for redundant occurrences; one-to-many is valid for decomposition. Preserve relation edges via mapped endpoints or a reviewed, justified disposition. Define the admissible set A_K of candidates meeting protections and authority; seek nondominated gain over the declared objective dimensions. Distinguish current content, historical witness, and explicitly authorized loss; the last is not preservation. This is a candidate formalization, not a complete semantic decision procedure.

<a id="task-relative-compression-safety"></a>

**Task-relative semantic safety (candidate application).** When a consolidation can be represented as a total map q:X→Q of admitted states or interpretations, freeze the protected job H independently of the candidate. Use the [shared task-quotient mathematics](https://github.com/thytabakman-jpg/Reaserch/blob/677400157c45d4699b2654f2bda3c01720b4deab/Projects/Mathematics%20and%20Formal%20Methods/Core%20System%20Mathematics/math/TASK_RELATIVE_SEMANTIC_DETERMINACY_AND_COMPRESSION_SAFETY.md#3-e2--compression-safety), with its declared equivalence relation ~_H on X: safety requires ker(q) ⊆ ~_H, or equivalently that the protected quotient factors through q on its actual image. Equal text or a shared label does not establish that relation. A missing admitted interpretation is a coverage gap, not a determinate meaning: semantic determinacy additionally requires a nonempty meaning set lying in one protected class. For successive compression stages, verify the endpoint composition; individual earlier safety does not establish downstream safety. Preserve provenance, relevant dependencies and any other protected distinctions not represented by the declared equivalence. This is a conditional model for admitted quotient-like consolidation, not a replacement for general many-to-many synthesis or a claim of autonomous semantic classification. The cross-project mathematical owner remains the linked source; native qualification of this application remains OPEN.

**Bounded exact text certificate.** For source snapshot \(B\) and candidate snapshot \(A\), each supplied witness \((s,i,j,t,p,q)\) names admitted IDs and nonempty, in-range, half-open text intervals with \(B[s][i:j] = A[t][p:q]\). For each source, the source intervals must partition \([0,|B[s]|)\): each code point appears exactly once, including whitespace. An empty text has the empty partition, not evidence that an empty file's identity survived. A target interval can witness multiple source occurrences or a source can split across targets. This proves exact text coverage only. Equal text at a different authority, context, or relationship may still be an invalid migration. New target material is not adjudicated by this certificate.

<a id="recovered-compact-representation-boundary"></a>

### Recovered compact representation boundary

A compact representation can be admitted for a protected job only if it preserves every required coordinate directly, or deterministically rehydrates every required coordinate from a pinned authoritative base before result-sensitive use. Otherwise it remains a non-authoritative summary. Exact reconstruction is evidence of textual identity, not evidence that semantic context, provenance, relationships or authority were preserved; those remain independently assessed. The exact-delta operation in [Repair](Repair%20Specification.md#7-algorithms-and-complexity) is a bounded reconstruction mechanism, not a general semantic certificate.

Recovery provenance: [transfer-024](https://github.com/thytabakman-jpg/Reaserch/blob/8d1e8a4da4f0fdc35bb2d231a76935a33f684344/Tool%20Research%20Transfer%20v1.md#transfer-024); historical candidate, not native qualification.

## 6. Mathematical justification

If u and v are equivalent under every protected context and all provenance and dependencies survive, replacing two representations by one preserves the declared information obligations. Counterexample: identical text with distinct referents, dates or authority may not be interchangeable. Partial overlap does not establish subsumption. A local gain does not prove global minimality or absence of unobserved loss. Formalize and challenge equivalence and decomposition witnesses further before native qualification.

## 7. Algorithms and complexity

Candidate workflow: freeze and decompose; classify; group exact matches; screen semantic candidates; compare within and across classes; combine supported material; reconcile conflicts without forcing resolution; map dependencies; verify preservation. Exact grouping by a digest can be linear in text length with hash-table assumptions; pairwise semantic candidate comparison can require O(n²) comparisons. Provider cost and search completeness remain open. Unclassified understood content goes to Other, unresolved classification remains distinct.

## 8. Execution architecture

Independent bounded operation over supplied information. Maintain frozen snapshot, candidate and source-to-survivor mapping. For material edits evaluate protected obligations before acceptance; verify after publication when external mutation is separately authorized. Historical Compile's eleven-stage procedure is evidence for workflow design, not a mandatory native controller. Preserve immutable history when retiring redundant files.

## 9. Composition, dependencies and responsibility boundaries

Goal supplies target/protection clarification; Architect supplies structure and ownership analysis; Multi-Object can inspect interactions; Show Me The Math can expose formal structures; Repair addresses defects beyond redundancy; Raise the Ceiling can evaluate supported improvements. These are optional semantic collaborators, not realized imports. Core only receives independently demonstrated common operations. Repository mutation is a separate authorized consumer responsibility.

### Collective ownership and optional composition

Own redundancy disposition and information synthesis with preservation accounting. Organization and defect checks may inform a consolidation without transferring Architect's general organizational judgment or Repair's defect-correction authority. An admissible corpus, protection basis and equivalence evidence may be provided directly. No prescribed tool sequence or reduction in file count is a necessary goal. See the [collective boundary rule](../Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition).

## 10. Implementation correspondence

Standard-library Python 3.10+; [Tools/consolidate.py](../../Tools/consolidate.py) exposes `run_consolidate(units, edges=())`, `Unit` and `Edge`. For a finite admitted unit sequence, group by the exact tuple (text, declared interpretation key, ordered qualifications). Each group without incident declared edges selects its first member and unions provenance in first-occurrence order; every original unit and its survivor mapping is retained. Groups with incident edges remain intact because quotienting may change protected relationships. All declared edges retain their original endpoints. The result is a proposal, not authorization or a semantic equivalence verdict. Hash grouping is expected linear in the total representation and provenance size; unobserved relations, subsumption, semantic synthesis and source retirement remain OPEN.

The separate pure function `verify_exact_coverage(before, after, witnesses)` checks explicit `ExactSpanWitness` records; it does not generate or select target spans. It reports invalid positions, text mismatches, gaps and overlaps. It snapshots both ID-to-text mappings before inspecting witnesses and binds its receipt to their SHA-256 digests (sorted ID/text pairs encoded as ASCII-escaped compact JSON). The digests pin the supplied text, not repository identity or provenance authority. Valid spans and interval partitions are checked independently. Cost includes linear snapshot serialization, the total length of compared slices, and sorting the witnesses per source. The receipt leaves semantic and dependency status OPEN and is not a publication or retirement gate.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. The existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Consolidate/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_admission`, `test_checks_exact_targets_and_binds_current_snapshot` | OPEN — Admitted units and exact target identity checked; semantic equivalence evidence remains open. |
| Consolidate/I02 | [§5](#5-mathematical-model) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_exact_and_provenance` | OPEN — Exact groups preserve provenance; complementary semantic synthesis remains open. |
| Consolidate/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_context_qualification_and_edges` | OPEN — Context and edges constrain grouping; broader dependency-provider semantics remain open. |
| Consolidate/I04 | [§11](#11-verification-and-evidence) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_partition_matches_position_count_oracle` | OPEN — Finite exact coverage checked by oracle; semantic completeness remains open. |
| Consolidate/T01 | [§7](#7-algorithms-and-complexity) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_every_three_unit_key_and_incident_edge_case` | OPEN — Bounded grouping with incident edges tested; semantic merge candidate generation remains open. |
| Consolidate/T02 | [§5](#5-mathematical-model) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_exact_coverage_across_multiple_destinations_and_sources`, `test_does_not_double_count_or_accept_unadmitted_frames` | OPEN — Exact source coverage and no double counting tested; meaning preservation remains open. |
| Consolidate/T03 | [§2](#2-success-and-governing-conditions) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_exact_and_provenance` | OPEN — Exact redundancy reduction with provenance checked; compare synthesis quality and semantic gain. |
| Consolidate/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/consolidate.py`: `run_consolidate, verify_exact_coverage` | `Tests/test_consolidate.py`: `test_checks_exact_targets_and_binds_current_snapshot` | OPEN — Exact verification binds target snapshot; source retirement and external mutation remain separately authorized. |
| Consolidate/F-quotient | [§5](#task-relative-compression-safety) | OPEN — conditional quotient application; no autonomous semantic provider | OPEN — prove admitted protected relation and test domain application | OPEN — shared theorem conditional; native and domain qualification remain open. |

## 11. Verification and evidence

The bounded certificate has executable checks for omissions, overlaps, stale/malformed target evidence, Unicode offsets and multiple source occurrences sharing a single exact target representation. An exhaustive small interval oracle checks the partition condition independently by counting witnesses per position.

**Bounded execution receipt (CPython 3.13.5).** Three focused tests and cross-tool execution passed: three observed import occurrences become two unique inventory edges with original provenance retained. This is an inventory transformation, not deletion of necessary source imports. See [integrated tests](../../Tests/test_integration.py) and the [scope and evidence](../README.md#integrated-bounded-execution-receipt). Earlier unexecuted acceptance obligations below remain outstanding where not covered by this receipt.

Three focused tests in [Tests/test_consolidate.py](../../Tests/test_consolidate.py) passed on the exact bounded implementation in ordinary Python: preservation map and provenance, context/qualification/edge distinctions, and invalid input. Full qualification is OPEN. Required tests: identical content with distinct contexts, equivalent content with independent provenance, asymmetric subsumption, partial overlap, contradiction, protected qualifications, one-to-many mapping, invalid dependency removal and preservation of unresolved units. Verify all source spans and functional relationships; assess real document cases against independent review.

### Exact grouping bound and finite qualification

For the frozen exact representation partition, let G be its groups and B the groups containing any incident edge endpoint. Under the current conservative group-protection policy, the minimum survivor count is Σ_{g∈B}|g| + |G∖B|: each protected group stays intact and every unprotected nonempty group needs at least one representative. The native first-member proposal attains that bound with a complete source map, unioned provenance and unchanged edges. This is minimal only under the specified grouping/protection policy, not general semantic consolidation. Independently enumerated 4^3 possible three-unit key assignments and 2^3 possible directed-edge subsets on the three selected pairs, 512 cases; survivor mappings, counts, provenance and edge retention all agreed with the oracle.

## 12. Limitations, alternatives and open questions

OPEN: complete research recovery, formal information equivalence, partial-order comparison and witness contracts, algorithm selection, performance, representation limits, dependency coverage and native verification. Full semantic equality is not presumed computable from text alone; this is a limitation of current evidence, not a theorem of impossibility.

## 13. Sources and provenance

- [Compile Prompt](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/Compile%20Prompt.md), especially §§4–10: decompile, layer, deduplicate, synthesize, architect, dependency and preservation verification.
- [Decompiler](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/compile_decompiler.mjs), [dependency analysis](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/compile_dependencies.mjs), [preservation verifier](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/compile_verify.mjs): historical implementation evidence for the distinct source-partition, dependency-audit and review gates, not required runtime dependencies. The native exact certificate uses Python code-point offsets, checks exact slices only and is not an interoperable verifier of JavaScript UTF-16 receipts.
- [Repair Specification](Repair%20Specification.md), [documentation standard](../Tool%20Documentation%20Standard.md).
