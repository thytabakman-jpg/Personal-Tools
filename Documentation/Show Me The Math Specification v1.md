# Show Me The Math Specification

Version: 1 | Status: initial greenfield design; predecessor reference candidate; full qualification OPEN.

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
Show Me The Math is a foundational development tool for discovering, reconstructing, expressing and validating the mathematics needed to realize the intended behaviour of a target object or tool. Its goal is to make that mathematics explicit, portable and suitable for implementation independently of hidden conversation or repository knowledge. The predecessor classified the phrase as a request contract; this repository gives the capability its own tool family. PD is a reference example of a well-formalized computation, not a mandatory dependency.

## 2. Success contract and protected behaviour
Recover the governing mathematical objects, definitions, assumptions, operations, dependencies and success predicates. Distinguish recovered mathematics, proposed formalizations, verified results and unresolved research. Recursively account for every load-bearing dependency. Preserve the target's protected behaviour; do not presume that a currently semantic operation is inherently impossible to formalize. Never treat a familiar name, a prose label or a claimed test result as evidence of mathematical completeness. Full success requires independently supported definition closure, obligation closure, available realization and protected equivalence. Relative success records verified progress and residuals.

## 3. Definitions and mathematical foundations
Let X be the target, P a proposed mathematical package and E the execution environment. Let R be the load-bearing root symbols and D(s) the explicitly declared dependencies of symbol s. The dependency closure is the least fixed point L = μS.(R ∪ ⋃_{s∈S} D(s)). For finite graphs, repeated expansion terminates after all reachable symbols have been visited. Every member of L must be defined or be an explicitly typed primitive with a verified provider. Dependency closure is necessary but not sufficient: cyclic definitions, inconsistent axioms and incomplete semantics need separate validity checks.

The predecessor completion condition is C = Δ ∧ Ω ∧ Φ ∧ Ξ, where Δ is definition closure, Ω is closure of kind-specific obligations, Φ is actual realization availability, and Ξ is protected equivalence under explicitly defined observations and constraints. Missing evidence leaves an obligation unresolved; an explicit justified non-applicability witness can discharge an inapplicable obligation. The ideal completion predicate is not equivalent to the current script's structural GREEN result.

## 4. Inputs, outputs and execution contract
Inputs: target purpose and protected behaviour, available research and evidence, candidate mathematical package (roots, definitions, dependencies, typed primitives, obligations, realization and equivalence evidence), and the intended environment. Outputs: reconstructed mathematics, dependency closure, assumptions, justified obligations, counterexamples, residuals, and evidence-qualified completion status. Host reasoning currently proposes and interprets mathematical formulations; Python evaluates explicitly represented computable contracts. This is an implementation boundary, not a proof of impossibility of further formalization.

## 5. Methodology and algorithm
Establish target purpose and protected constraints (GOAL where useful). Identify candidate mathematical objects and governing relations; recursively expand all load-bearing definitions. Evaluate competing formalizations against requirements, test validity and counterexamples, and resolve or explicitly retain gaps. Check actual providers and executable realization. Compare behaviour with the target on declared observations; distinguish finite empirical evidence from proof. Repeat when material residuals remain and report relative closure when progress stops. Never infer completeness from mere absence of reported gaps.

## 6. Implementation and dependencies
Tools/show_me_the_math.py initially preserves the standalone predecessor implementation as a research candidate, not the ideal algorithm. It uses standard-library Python and exposes load_bearing_closure, assess and show_me_the_math. No Core or other tool import is necessary for this candidate. Its provider flags and evidence fields are caller-supplied; its GREEN means structural checks passed, not independent mathematical verification. The greenfield replacement must separate evidence collection, formalization, validation and projection and avoid adding common functionality to Core without demonstrating shared use.

## 7. Verification, counterexamples and benchmarks
Test transitive closure, missing transitive definitions, unavailable primitives, unknown object kinds, missing obligations, invalid non-applicability witnesses, cycles and malformed inputs. Test false positive claims of realization and equivalence and deliberately incomplete root declarations. Verify actual realizers and comparison evidence separately. Test on PD, GOAL, Architect, MultiObject and Show Me The Math itself; include isolated standard-library execution and ordinary ChatGPT use. Establish meaningful coverage before qualification. Initial tests are not comprehensive; new repository execution verification remains open.

## 8. Alternative designs, limitations and open questions
Compare structural checking, symbolic proof assistance, search-based candidate discovery and hybrid research workflows. Determine which mathematical discovery and validation operations can be formalized and implemented, rather than assuming a permanent semantic boundary. Research how to establish root completeness, consistent recursive definitions, proof obligations, evidence validity, and behavioural equivalence. The predecessor does not autonomously discover equations or independently execute the equivalence tests it lists. A structurally complete but false package is a known risk. Do not use the candidate as a certificate for the other tools.

## 9. Research and references
- [Take-5 recovery anchor](https://github.com/thytabakman-jpg/Take-5/blob/main/integration/CURRENT_SHOW_ME_THE_MATH.md): original portability contract, closure predicate, self-application and host-routing boundary.
- [Take-5 standalone implementation](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/show_me_the_math_portable.py): executable predecessor; source blob f61c0930f2af984aad1352ae6df7f57af01edcaf.
- [PD specification](PD%20Specification%20v1.md): reference example of mathematical formalization.
- [Tool Documentation Standard](Tool%20Documentation%20Standard%20v1.md): governing organizational standard.
