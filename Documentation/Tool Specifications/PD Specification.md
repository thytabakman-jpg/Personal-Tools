# PD and PDAudit Specification

Version: 2.1 | Status: initial greenfield design; combined native reference candidate, full qualification OPEN.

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

PD identifies result-changing distinctions relative to a fixed, admitted case domain, result map and result equivalence. PDAudit extends the same evaluation with case/representation coverage and audit controls. Maintain one intellectual home and one module with two public operations. PD alone is useful as a mathematical primitive; the current PDAudit necessarily calls PD. No claim that all possible historical variants are equivalent.

## 2. Success conditions and invariants

Recover the quotient result classes, fibers, minimal result-sensitive coordinate supports and representation collapse on the declared domain. Preserve OPEN for missing frame or invalid equivalence. Keep raw evaluation distinct from normalization and governance, retain zero-incremental-yield evidence, and do not imply global coverage from a fixed frame. Audit evidence must actually witness its claims.

## 3. Inputs, outputs and state

PD takes cases, rho, approx, named representation callables and optional explicit empty-domain allowance. Returns status, result classes, fibers, minimal sensitive sets, differing-result pairs, collapse and OPEN residue. PDAudit takes the same frame plus optional kappa_cases and kappa_representations providers; returns base results and additional audit fields. Semantic case generation, result meaning and admissibility remain host inputs. Missing coverage callbacks do not establish coverage.

## 4. Mathematical foundations

The model assumes a finite admitted case domain A, result map rho, equivalence approx and representation lambda with coordinate index set I. Equivalence is validated over observed result values. Coverage maps are separate from the fixed-frame quotient.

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

## 6. Mathematical justification

A support is minimal by inclusion, not necessarily cardinality. An empty support witnesses representation collapse. These follow from the definitions in §5; an independent general correctness proof and oracle comparison remain qualification obligations, not established results.

## 7. Algorithms and complexity

Freeze case sequence; snapshot result values; validate reflexivity, symmetry and transitivity of result equivalence over observed values. Partition cases; snapshot each representation; compare differing-result pairs; reduce supports by inclusion rather than enumerate the full coordinate powerset. Detect empty-support collapse separately. PDAudit calls PD once and adds supplied coverage evaluations. Reevaluate when the frame changes; the full configured recurrence remains unqualified.

Pair comparison may be quadratic in case count; representation and equivalence-provider costs, validation and support reduction require separate accounting. No measured performance bound is asserted.

## 8. Execution architecture

Freeze the declared frame; PDAudit calls PD once and adds supplied coverage evaluations. Reevaluate on a changed frame. Full configured recurrence remains unqualified.

## 9. Composition and dependencies

PD and PDAudit share a module and base calculation. The host supplies semantic cases, result meaning, admissibility and optional audit providers. Other tool consumers remain candidates for investigation; no shared Core primitive is assumed.

## 10. Implementation correspondence

Candidate [Tools/pd.py](../../Tools/pd.py) combines the existing Take-5 native cores in one standard-library module with independent run_pd and run_pd_audit entry points. The audit function reuses PD directly without a second import or duplicate implementation. Other helper operations remain local until a genuine shared consumer is demonstrated. This is reference material for redesign, not a final implementation.

`result_partition` realizes fixed-frame partitioning, `minimal_sensitive_sets` realizes support reduction, and `run_pd` / `run_pd_audit` expose the two operations.

## 11. Verification and evidence

Initial [test_pd.py](../../Tests/test_pd.py) covers minimal support, representation collapse, missing cases, invalid equivalence and reuse of PD by PDAudit. Add independent oracle comparisons against brute-force finite supports, mutable-provider and arity tests, malformed inputs, actual coverage evidence, immutable raw results, normalization separation, analytic eligibility and zero-yield accounting, plus configured and fresh-chat execution. Initial tests are not yet a certificate.

## 12. Alternatives and open questions

Investigate whether audit controls can be enforced rather than declared as Boolean flags. The existing candidate returns mutable result containers and optional coverage fields; flags are not independent proof. Examine host/provider boundaries, resource bounds for quadratic pair comparison, fixed-frame versus expanded-frame discovery, and whether other tools legitimately reuse PD. Preserve both entry points unless later evidence warrants a change.

## 13. Sources and provenance

Sources: [PD native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd.py), [PDAudit native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd_audit.py), [four-tool recovery](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/FOUR_TOOL_STRONG_REALITY_RECOVERY_162_2026-09-27.md), [protected tests](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/tests/test_four_tool_recovery_20260927.py). Existing source evidence is not a full configured qualification of the new module.
