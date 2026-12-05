# PD and PDAudit Specification

Version: 1 | Status: initial greenfield design; combined native reference candidate, full qualification OPEN.

## Contents
1. [Identity, purpose and scope](#1-identity-purpose-and-scope)
2. [Success contract and protected behaviour](#2-success-contract-and-protected-behaviour)
3. [Definitions and mathematical foundations](#3-definitions-and-mathematical-foundations)
4. [Inputs, outputs and execution contract](#4-inputs-outputs-and-execution-contract)
5. [Methodology and algorithm](#5-methodology-and-algorithm)
6. [Implementation and dependencies](#6-implementation-and-dependencies)
7. [Verification, counterexamples and benchmarks](#7-verification-counterexamples-and-benchmarks)
8. [Alternative designs, limitations and open questions](#8-alternative-designs-limitations-and-open-questions)
9. [Research and references](#9-research-and-references)

## 1. Identity, purpose and scope

PD identifies result-changing distinctions relative to a fixed, admitted case domain, result map and result equivalence. PDAudit extends the same evaluation with case/representation coverage and audit controls. Maintain one intellectual home and one module with two public operations. PD alone is useful as a mathematical primitive; the current PDAudit necessarily calls PD. No claim that all possible historical variants are equivalent.

## 2. Success contract and protected behaviour

Recover the quotient result classes, fibers, minimal result-sensitive coordinate supports and representation collapse on the declared domain. Preserve OPEN for missing frame or invalid equivalence. Keep raw evaluation distinct from normalization and governance, retain zero-incremental-yield evidence, and do not imply global coverage from a fixed frame. Audit evidence must actually witness its claims.

## 3. Definitions and mathematical foundations

For finite admitted domain A, result map rho and equivalence approx, define result classes A/~ via rho and fibers of the resulting quotient. For representation lambda with coordinate index set I, a pair with inequivalent results witnesses the support D(x,y) = {i in I : lambda(x)_i != lambda(y)_i}. MinSens_lambda is the inclusion-minimal such support family, relative to the fixed frame. The empty support identifies representation collapse (distinct result classes sharing representation). PDAudit_1.1 = <R_T, Fib_rho, {<lambda, MinSens_lambda>}, kappa_A, kappa_Lambda>. Coverage maps remain explicit and separate from the quotient calculation. No claim of universal sensitivity beyond admitted cases.

## 4. Inputs, outputs and execution contract

PD takes cases, rho, approx, named representation callables and optional explicit empty-domain allowance. Returns status, result classes, fibers, minimal sensitive sets, differing-result pairs, collapse and OPEN residue. PDAudit takes the same frame plus optional kappa_cases and kappa_representations providers; returns base results and additional audit fields. Semantic case generation, result meaning and admissibility remain host inputs. Missing coverage callbacks do not establish coverage.

## 5. Methodology and algorithm

Freeze case sequence; snapshot result values; validate reflexivity, symmetry and transitivity of result equivalence over observed values. Partition cases; snapshot each representation; compare differing-result pairs; reduce supports by inclusion rather than enumerate the full coordinate powerset. Detect empty-support collapse separately. PDAudit calls PD once and adds supplied coverage evaluations. Reevaluate when the frame changes; the full configured recurrence remains unqualified.

## 6. Implementation and dependencies

Candidate [Tools/pd.py](../../Tools/pd.py) combines the existing Take-5 native cores in one standard-library module with independent run_pd and run_pd_audit entry points. The audit function reuses PD directly without a second import or duplicate implementation. Other helper operations remain local until a genuine shared consumer is demonstrated. This is reference material for redesign, not a final implementation.

## 7. Verification, counterexamples and benchmarks

Initial [test_pd.py](../../Tests/test_pd.py) covers minimal support, representation collapse, missing cases, invalid equivalence and reuse of PD by PDAudit. Add independent oracle comparisons against brute-force finite supports, mutable-provider and arity tests, malformed inputs, actual coverage evidence, immutable raw results, normalization separation, analytic eligibility and zero-yield accounting, plus configured and fresh-chat execution. Initial tests are not yet a certificate.

## 8. Alternative designs, limitations and open questions

Investigate whether audit controls can be enforced rather than declared as Boolean flags. The existing candidate returns mutable result containers and optional coverage fields; flags are not independent proof. Examine host/provider boundaries, resource bounds for quadratic pair comparison, fixed-frame versus expanded-frame discovery, and whether other tools legitimately reuse PD. Preserve both entry points unless later evidence warrants a change.

## 9. Research and references

Sources: [PD native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd.py), [PDAudit native core](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/pd_audit.py), [four-tool recovery](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/architecture/FOUR_TOOL_STRONG_REALITY_RECOVERY_162_2026-09-27.md), [protected tests](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/tests/test_four_tool_recovery_20260927.py). Existing source evidence is not a full configured qualification of the new module.
