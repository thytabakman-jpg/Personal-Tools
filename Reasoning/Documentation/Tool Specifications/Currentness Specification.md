# Currentness Specification

## Practical orientation

**Question:** Is the artifact or its dependency evidence still current?

**Example:** A source changing from r1 to r2 invalidates a consumer recording r1, not necessarily an unrelated consumer. PATCH proposes a route.

**Native starting points:** `Tools.currentness.assess`, `Tools.currentness.assess_dependencies`, `Tools.currentness.assess_manifest`.

**Inputs:** Built and latest Basis records, dependency inventory and declared delta.

**Interpretation boundary:** CURRENT is identity comparison, not quality certification. Missing partial-inventory entries are not deletions.

**Transfer exercise:** If an artifact matches its latest revision but its witness is old, what is current?

**Related tools:** Verify assesses witnesses; Pedagogy maps affected objects. These are optional routes, not required invocations.


Version: 1.3 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Assess whether a built object's identified generation and content remain current on an admitted basis. This is an independently callable information tool. It owns this judgment, not another tool's governing job.

## 2. Success and governing conditions
Return a relative, evidence-attributed result on the declared scope or explicit unresolved disposition. Preserve missing evidence and competing alternatives. No external mutation.

## 3. Inputs, outputs and state
Built and latest Basis records, supplied delta, preservation, patchability, supersession and dependent IDs; typed disposition with receipts.

## 4. Mathematical foundations
Finite declared inputs; evidence and semantics supplied by admitted host providers.

## 5. Mathematical model
Compare identity first. Incomplete or mismatching identity is OPEN. With no delta, CURRENT requires exact generation and content agreement. Admitted supersession, failed preservation or supported patchability yield SUPERSEDED, REPLACE or PATCH respectively.

Disposition flags are typed: superseded must be a boolean; preserved and patchable must be booleans or None (unknown). Malformed flags result in OPEN rather than a positive classification, even when the two bases agree. This bounded check does not establish the truth of supplied flags.

Delta and dependent inventories are explicit collections of nonblank strings; scalar text or bytes are rejected before classification, preserving multicharacter IDs and change descriptions.

### Declared dependency currentness

assess_dependencies(required, latest) compares each consumer's nonempty map of dependency IDs to admitted Basis records with a latest identity-to-Basis map. Each record must match its key and supply nonblank generation, content and evidence. For consumer c with declared dependency domain D_c, define S_c={d∈D_c∩dom(latest): (generation,content)_required ≠ (generation,content)_latest} and M_c=D_c minus dom(latest). Return STALE if S_c is nonempty; otherwise OPEN if M_c is nonempty; otherwise CURRENT. Retain both sets even when STALE. Evidence attributes the comparison but a changed attribution alone is not a generation/content change. The result classifies declared dependencies only; a structural link is not proof of dependency, and omitted consumers are not inferred current. The host determines reopening, repair and any transitive effects.

## 6. Mathematical justification
Equality is necessary for an unchanged-basis claim under this bounded model; unequal bases without a delta stay OPEN. Linear in supplied delta and dependent list.

## 7. Algorithms and complexity
The bounded algorithm is specified in sections 5 and 6; malformed inputs are rejected where checked. No claim of exhaustive semantic discovery.

## 8. Execution architecture
Standard library only. Direct callable in ordinary Python. No mandatory controller or Core dependency.

## 9. Composition, dependencies and responsibility boundaries
Host supplies admitted identity, latest basis, delta and flags; no live retrieval, automatic patch, authenticity validation or dependency discovery. Contradictory supplied evidence needs independent resolution. Optional collaboration does not transfer ownership or require a fixed sequence.

## 10. Implementation correspondence
[Native implementation](../../Tools/currentness.py) realizes the bounded model, not every historical configured obligation.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Currentness/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_identity` | OPEN — Identity mismatch remains OPEN; actual current basis and evidence authenticity remain host supplied. |
| Currentness/I02 | [§5](#5-mathematical-model) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_current`, `test_patch`, `test_replace` | OPEN — Declared current, patch and replacement dispositions tested; actual delta accuracy and preservation remain open. |
| Currentness/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_missing_delta` | OPEN — Missing delta prevents CURRENT claim; conflicting supplied facts and provider handoff need resolution. |
| Currentness/I04 | [§11](#11-verification-and-evidence) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_missing_delta`, `test_identity` | OPEN — Missing delta and mismatched identity covered; complete affected-consumer discovery remains open. |
| Currentness/V01 | [§3](#3-inputs-outputs-and-state) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_identity` | OPEN — Basis identity check witnessed; independently sourced generation and preservation evidence remain required. |
| Currentness/V02 | [§11](#11-verification-and-evidence) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_replace`, `test_missing_delta` | OPEN — Negative currentness cases tested; independently verified real update receipts remain open. |
| Currentness/V03 | [§2](#2-success-and-governing-conditions) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_current` | OPEN — Equality in admitted no-delta frame witnessed; broader closure and full change-impact coverage remain open. |
| Currentness/V04 | [§5](#5-mathematical-model) | `Tools/currentness.py`: `Basis, assess` | `Tests/test_currentness.py`: `test_missing_delta`, `test_identity` | OPEN — Unknown delta and wrong identity remain OPEN; contradictory evidence handling needs independent review. |

## 11. Verification and evidence

Revision 1.2: two added tests in Tests/test_currentness.py establish selective stale/current/open classification, preservation of missing evidence alongside stale dependencies, and rejection of mismatched identity. Both failed on the old implementation because the API was absent; candidate full scoped suite passed 227/227 (221 prior methods). Candidate implementation blob b285395ea096e22477efecfd9e63f7b572491c3d and test blob bfda77d134619f273b06e0171df50548aec6bd23. The dependency classifier is independent and adds no import of another tool. See [ICC bounded qualification](../../ICC/ICC%20Specification.md#11-verification-and-evidence); no automatic reopening or exhaustive dependency discovery established.


[Focused tests](../../Tests/test_currentness.py): 5 passed locally within the 111-test suite on verified v1.7 Python source plus this batch. Coverage: same basis, missing delta, patch, replace, identity mismatch. Source identity verified before publication. Full qualification remains OPEN.

## 12. Limitations, alternatives and open questions
Host supplies admitted identity, latest basis, delta and flags; no live retrieval, automatic patch, authenticity validation or dependency discovery. Contradictory supplied evidence needs independent resolution. Further historical recovery, comparative evaluation and broader input validation remain open.

## 13. Sources and provenance
[Take-5 predecessor](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/currentness_audit.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not a claim of exact historical equivalence.

## Bounded continuity refinement — Manifest coverage and currentness

`assess_manifest(built, latest, *, built_complete=False, latest_complete=False, required_latest=())` compares attributed path-to-Basis inventories. ADDED/REMOVED require declared completeness of the opposite inventory; CHANGED compares content identity, GENERATION_ONLY compares generation identity, and UNCHANGED means both match. Missing required latest paths remain explicit even when both inventories omit them. Known change yields STALE; CURRENT requires two complete inventories without change or missing required paths; otherwise OPEN. Retrieval, completeness attestation, source authenticity and publication are external.

Native regression evidence: [continuity resource tests](../../Tests/test_continuity_resource.py) and [individual ICC refinement tests](../../Tests/test_continuity_icc.py). The combined scoped suite returned 437/437 in ordinary Python. This extension preserves the existing standalone interfaces. Full semantic, host integration and fresh-conversation qualification remain OPEN; source integration does not imply runtime refresh.
