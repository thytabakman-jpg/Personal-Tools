# Governing specification: Documentation/Tool Specifications/Show Me The Math Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring
# 2. Imports and dependencies: Imports at module start
# 3. Constants and configuration: Kind/obligation constants, surface constants and self-package configuration
# 4. Types and data structures: Assessment, DiscoveryResult, SourceReplacement/Review/Attempt, package/environment mappings
# 5. Input admission and normalization: _integers, _candidates, _predict and structural admission checks
# 6. Mathematical primitives: load_bearing_closure, evaluate_polynomial
# 7. Derived operations and algorithms: Structural diagnostics, polynomial_candidates, minimax_query, discover_finite
# 8. Execution and orchestration: discover_finite, discover_polynomial, refine_source, structural assessment; self-test path
# 9. Result construction and validation: Assessment/DiscoveryResult, assess, surface projections and output statuses
# 10. Public interfaces: show_me_the_math, assess, discover_finite, discover_polynomial, infer_finite, minimax_query, assess_render_trace, refine_source

"""Bounded mathematical discovery and predecessor structural diagnostics.

The legacy assessment reports structural checks only, not mathematical validity,
actual provider availability or protected equivalence. Discovery verification is
limited to the explicit finite domain and trusted observations.
See Documentation/Tool Specifications/Show Me The Math Specification.md for the ideal design.

Standalone portable realization of SHOW_ME_THE_MATH.

This file has no Take-5 imports.  Copying this single file to a fresh machine
with CPython 3.12+ is sufficient to execute its self-assessment.

Mathematical core:

    LB(P,X) = mu S . (Roots(P,X) union Union_{s in S} Dependencies_P(s))

    Closed(P,X,E)
      = DefinitionClosed(P,X,E)
        and ObligationClosed(P,Kind(X))
        and RealizerAvailable(P,E)
        and ProtectedEquivalent(Instantiate(P,E), X)

    SMTM(P,X,E)
      = GREEN                         when Closed(P,X,E)
        RED(Residuals(P,X,E))         otherwise

Obligations are indexed by mathematical-object kind.  A request contract is not
forced to pretend to be a configured tool.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any, Mapping
import json
import sys

REQUEST_CONTRACT="REQUEST_CONTRACT"
TOOL="TOOL"
RELATION="RELATION"
EQUATION="EQUATION"
DATA_SCHEMA="DATA_SCHEMA"

UNIVERSAL_FIELDS=(
    "object_id",
    "kind",
    "signature",
    "definitions",
    "load_bearing_symbols",
    "runtime_primitives",
    "obligations",
    "protected_behavior",
    "equivalence_tests",
    "realizer",
    "environment_contract",
)

KIND_REQUIREMENTS={
    REQUEST_CONTRACT:("recognition","evaluation","projection"),
    TOOL:("run_spec","initialization","execution","persistence"),
    RELATION:("domain","codomain","graph"),
    EQUATION:("variables","domain","equality_semantics"),
    DATA_SCHEMA:("carrier","validation"),
}

SATISFIED="SATISFIED"
NOT_APPLICABLE="NOT_APPLICABLE"


@dataclass(frozen=True)
class Assessment:
    structural_complete: bool
    status: str
    missing_fields: tuple[str,...]
    unresolved_symbols: tuple[str,...]
    unavailable_primitives: tuple[str,...]
    unsatisfied_obligations: tuple[str,...]
    realizer_errors: tuple[str,...]
    equivalence_errors: tuple[str,...]
    definition_errors: tuple[str,...] = ()

    @property
    def complete(self)->bool:
        """The legacy checker cannot establish full completion."""
        return False

    def payload(self)->dict[str,Any]:
        return {**asdict(self), "complete": self.complete}


def _symbol_sequence(value):
    return isinstance(value, (list, tuple)) and all(
        isinstance(x, str) and bool(x.strip()) for x in value)


def _declared_graph(package):
    """Return finite reachable symbols and declaration errors, not semantic proof."""
    roots = package.get("load_bearing_symbols", ())
    definitions = package.get("definitions", {})
    errors = set()
    if not _symbol_sequence(roots):
        errors.add("ROOTS_INVALID")
        roots = ()
    if not isinstance(definitions, Mapping):
        errors.add("DEFINITIONS_INVALID")
        definitions = {}
    reached = set(roots)
    frontier = list(dict.fromkeys(roots))
    while frontier:
        symbol = frontier.pop()
        if symbol not in definitions:
            continue
        row = definitions[symbol]
        if not isinstance(row, Mapping):
            errors.add("DEFINITION_INVALID:" + symbol)
            continue
        deps = row.get("dependencies")
        if not _symbol_sequence(deps):
            errors.add("DEPENDENCIES_INVALID:" + symbol)
            continue
        for dependency in deps:
            if dependency not in reached:
                reached.add(dependency)
                frontier.append(dependency)
    return tuple(sorted(reached)), tuple(sorted(errors))


def load_bearing_closure(package:Mapping[str,Any])->tuple[str,...]:
    symbols, errors = _declared_graph(package)
    if errors:
        raise ValueError(";".join(errors))
    return symbols


def _primitive_available(environment:Mapping[str,Any], name:str, spec:Mapping[str,Any])->bool:
    if not spec.get("typed_contract"):
        return False
    required=str(spec.get("provider",""))
    providers=environment.get("providers",{})
    return bool(required and isinstance(providers,Mapping) and providers.get(required))


def _obligation_closed(package:Mapping[str,Any])->tuple[str,...]:
    kind=str(package.get("kind",""))
    required=KIND_REQUIREMENTS.get(kind)
    if required is None:
        return ("UNKNOWN_OBJECT_KIND",)
    obligations=package.get("obligations",{})
    if not isinstance(obligations,Mapping):
        return tuple(required)
    open_items=[]
    for name in required:
        row=obligations.get(name)
        if not isinstance(row,Mapping):
            open_items.append(name)
            continue
        status = row.get("status")
        if status == SATISFIED:
            continue
        witness = row.get("witness")
        discharged = (status == NOT_APPLICABLE
                      and isinstance(witness, str) and bool(witness.strip()))
        if not discharged:
            open_items.append(name)
    return tuple(open_items)


def _realizer_errors(package:Mapping[str,Any], environment:Mapping[str,Any])->tuple[str,...]:
    row=package.get("realizer",{})
    if not isinstance(row,Mapping):
        return ("REALIZER_MISSING",)
    if row.get("kind")!="PYTHON_STDLIB_MODULE":
        return ("REALIZER_KIND_UNSUPPORTED",)
    min_version=row.get("min_python",(3,12))
    if (not isinstance(min_version,(tuple,list)) or len(min_version)!=2
            or any(type(part) is not int or part<0 for part in min_version)):
        return ("REALIZER_MIN_PYTHON_INVALID",)
    if tuple(sys.version_info[:2]) < tuple(min_version):
        return ("PYTHON_VERSION_TOO_OLD",)
    if not row.get("embedded"):
        return ("REALIZER_NOT_EMBEDDED",)
    if not environment.get("self_file_present",False):
        return ("SELF_FILE_NOT_PRESENT",)
    return ()


def assess(package:Mapping[str,Any], environment:Mapping[str,Any])->Assessment:
    missing=tuple(k for k in UNIVERSAL_FIELDS if k not in package)

    definitions=package.get("definitions",{})
    primitives=package.get("runtime_primitives",{})
    unresolved=[]
    unavailable=[]
    symbols, definition_errors = _declared_graph(package)
    for symbol in symbols:
        if isinstance(definitions,Mapping) and symbol in definitions:
            continue
        spec=primitives.get(symbol) if isinstance(primitives,Mapping) else None
        if isinstance(spec,Mapping):
            if not _primitive_available(environment,symbol,spec):
                unavailable.append(symbol)
            continue
        unresolved.append(symbol)

    obligations=_obligation_closed(package)
    realizer_errors=_realizer_errors(package,environment)

    equivalence_errors=()
    if not package.get("protected_behavior"):
        equivalence_errors+=("PROTECTED_BEHAVIOR_MISSING",)
    if not package.get("equivalence_tests"):
        equivalence_errors+=("EQUIVALENCE_TESTS_MISSING",)

    complete=not (
        missing or unresolved or unavailable or obligations
        or realizer_errors or equivalence_errors or definition_errors
    )
    return Assessment(
        structural_complete=complete,
        status="STRUCTURAL_PASS" if complete else "STRUCTURAL_FAIL",
        missing_fields=tuple(sorted(missing)),
        unresolved_symbols=tuple(sorted(set(unresolved))),
        unavailable_primitives=tuple(sorted(set(unavailable))),
        unsatisfied_obligations=tuple(sorted(set(obligations))),
        realizer_errors=tuple(sorted(set(realizer_errors))),
        equivalence_errors=tuple(sorted(set(equivalence_errors))),
        definition_errors=definition_errors,
    )



# Canonical closed display normal form.
# These glyphs are constants/sets, not free variables:
# Σ = SHOW_ME_THE_MATH characteristic map
# Δ = definition-closed region
# Ω = obligation-closed region
# Φ = realizer-available region
# Ξ = portable-equivalent region
SURFACE_EQUATION="Σ=𝟙_{Δ∩Ω∩Φ∩Ξ}"
SURFACE_CONSTANTS=frozenset({"Σ","Δ","Ω","Φ","Ξ"})
SURFACE_OPERATORS=frozenset({"=","𝟙","_","{","}","∩"})


def surface_components(
    package:Mapping[str,Any],
    environment:Mapping[str,Any],
)->dict[str,bool]:
    # Legacy declaration checks only; not verified characteristic regions.
    assessment=assess(package,environment)
    definition_closed=not (
        assessment.missing_fields
        or assessment.unresolved_symbols
        or assessment.unavailable_primitives
        or assessment.definition_errors
    )
    obligation_closed=not assessment.unsatisfied_obligations
    realizer_available=not assessment.realizer_errors
    portable_equivalent=not assessment.equivalence_errors
    return {
        "Δ":definition_closed,
        "Ω":obligation_closed,
        "Φ":realizer_available,
        "Ξ":portable_equivalent,
    }


def structural_surface_value(package:Mapping[str,Any], environment:Mapping[str,Any])->int:
    return int(all(surface_components(package,environment).values()))


def surface_value(package:Mapping[str,Any], environment:Mapping[str,Any])->None:
    """Full characteristic membership cannot be decided by declarations alone."""
    return None


def show_me_the_math(package:Mapping[str,Any], environment:Mapping[str,Any])->dict[str,Any]:
    result=assess(package,environment)
    return {
        "status":result.status,
        "complete":result.complete,
        "structural_complete":result.structural_complete,
        "verification_scope":"STRUCTURAL_DECLARATIONS_ONLY",
        "math":{
            "surface":SURFACE_EQUATION,
            "load_bearing_closure":"LB(P,X)=mu S.(Roots(P,X) union Union_{s in S} Dependencies_P(s))",
            "completion":"Closed(P,X,E)=DefinitionClosed and ObligationClosed and RealizerAvailable and ProtectedEquivalent",
            "operator":"SMTM(P,X,E)=GREEN iff Closed(P,X,E), else RED(Residuals(P,X,E))",
        },
        "assessment":result.payload(),
    }


SELF_ENVIRONMENT={
    "providers":{
        "CPYTHON_STDLIB_3_12":True,
    },
    "self_file_present":True,
}


SELF_PACKAGE={
    "object_id":"TAKE5:SHOW_ME_THE_MATH:002",
    "kind":REQUEST_CONTRACT,
    "signature":"SMTM : Package x FormalObject x Environment -> {GREEN} union {RED(Residuals)}",
    "definitions":{
        "SHOW_ME_THE_MATH":{"dependencies":["ShowMathComplete","Residuals"]},
        "ShowMathComplete":{"dependencies":["LoadBearingClosure","DefinitionClosed","ObligationClosed","RealizerAvailable","ProtectedEquivalent"]},
        "Residuals":{"dependencies":["LoadBearingClosure","ObligationClosed"]},
        "LoadBearingClosure":{"dependencies":["finite_set","mapping_lookup","fixed_point_iteration"]},
        "DefinitionClosed":{"dependencies":["finite_set","mapping_lookup","boolean_logic"]},
        "ObligationClosed":{"dependencies":["finite_set","mapping_lookup","boolean_logic"]},
        "RealizerAvailable":{"dependencies":["mapping_lookup","boolean_logic","python_execution"]},
        "ProtectedEquivalent":{"dependencies":["finite_set","equality","boolean_logic"]},
    },
    "load_bearing_symbols":["SHOW_ME_THE_MATH"],
    "runtime_primitives":{
        "finite_set":{"typed_contract":"Finite[A] operations","provider":"CPYTHON_STDLIB_3_12"},
        "mapping_lookup":{"typed_contract":"Map[K,V] x K -> V union {missing}","provider":"CPYTHON_STDLIB_3_12"},
        "fixed_point_iteration":{"typed_contract":"Finite closure iteration until no new member","provider":"CPYTHON_STDLIB_3_12"},
        "boolean_logic":{"typed_contract":"Bool x Bool -> Bool","provider":"CPYTHON_STDLIB_3_12"},
        "equality":{"typed_contract":"A x A -> Bool","provider":"CPYTHON_STDLIB_3_12"},
        "python_execution":{"typed_contract":"CPython 3.12+ executes this embedded stdlib-only module","provider":"CPYTHON_STDLIB_3_12"},
    },
    "obligations":{
        "recognition":{"status":SATISFIED,"witness":"phrase matcher/request dispatch can select this contract"},
        "evaluation":{"status":SATISFIED,"witness":"assess(package,environment) computes fail-closed recursive closure"},
        "projection":{"status":SATISFIED,"witness":"show_me_the_math returns math plus GREEN/RED residual assessment"},
        "persistence":{"status":NOT_APPLICABLE,"witness":"request evaluation is stateless; persistence belongs to the target object when load-bearing"},
        "tool_run_spec":{"status":NOT_APPLICABLE,"witness":"this object is a request contract, not a configured tool"},
    },
    "protected_behavior":(
        "fail_closed_on_hidden_load_bearing_symbol",
        "fresh_environment_no_conversation_dependency",
        "fresh_environment_no_repository_dependency",
        "kind_indexed_obligations",
        "mathematics_first_projection",
    ),
    "equivalence_tests":(
        "self_assessment_green",
        "hidden_dependency_turns_red",
        "missing_kind_obligation_turns_red",
        "isolated_single_file_execution_passes",
    ),
    "realizer":{
        "kind":"PYTHON_STDLIB_MODULE",
        "entrypoint":"show_me_the_math",
        "embedded":True,
        "min_python":(3,12),
    },
    "environment_contract":{
        "required_provider":"CPYTHON_STDLIB_3_12",
        "repository_required":False,
        "conversation_history_required":False,
    },
}


def self_assess()->Assessment:
    return assess(SELF_PACKAGE,SELF_ENVIRONMENT)


def _self_test()->int:
    result=self_assess()
    if not result.structural_complete:
        print(json.dumps(result.payload(),indent=2,sort_keys=True))
        return 1

    broken=dict(SELF_PACKAGE)
    defs={k:dict(v) for k,v in SELF_PACKAGE["definitions"].items()}
    defs["SHOW_ME_THE_MATH"]={"dependencies":["HIDDEN_UNKNOWN"]}
    broken["definitions"]=defs
    negative=assess(broken,SELF_ENVIRONMENT)
    if negative.structural_complete or "HIDDEN_UNKNOWN" not in negative.unresolved_symbols:
        return 2

    print(json.dumps(show_me_the_math(SELF_PACKAGE,SELF_ENVIRONMENT),indent=2,sort_keys=True))
    return 0


# Bounded discovery: exact integer observations and immutable integer tuples.
@dataclass(frozen=True)
class DiscoveryResult:
    status: str
    candidate: tuple[int, ...] | None
    remaining: tuple[tuple[int, ...], ...]
    domain: tuple[int, ...]
    observed: tuple[tuple[int, int], ...]
    counterexamples: tuple[tuple[int, int], ...]
    proposals: int
    reason: str


def _integers(values, label):
    if not isinstance(values, (tuple, list)) or any(type(v) is not int for v in values):
        raise ValueError(f'{label}: expected a finite list or tuple of integers')
    return tuple(dict.fromkeys(values))


def _candidates(values):
    if not isinstance(values, (tuple, list)):
        raise ValueError('candidates: expected a finite list or tuple')
    if any(not isinstance(p, tuple) or any(type(v) is not int for v in p) for p in values):
        raise ValueError('candidates: expected integer tuples')
    return tuple(dict.fromkeys(values))


def _predict(evaluate, p, x):
    y = evaluate(p, x)
    if type(y) is not int:
        raise ValueError('evaluation must return an exact integer')
    return y


def discover_finite(candidates, domain, observations, evaluate, *, initial_contexts=(), max_proposals=None):
    """Find one finite-domain witness; never certify unseen observations.

    The finite candidate language and ordered domain are explicit. The caller
    supplies trusted exact observations and a trusted deterministic evaluator.
    No supplied code strings are evaluated. VERIFIED means agreement with the
    entire supplied finite domain, not recovery of a unique mechanism.
    Invalid inputs and evaluator errors propagate rather than exclude candidates.
    """
    space = _candidates(candidates)
    points = _integers(domain, 'domain')
    if not points:
        raise ValueError('domain must be nonempty')
    if not callable(evaluate) or not isinstance(observations, Mapping):
        raise ValueError('trusted evaluator and observation mapping required')
    # Validate and evaluate against one evidence snapshot. A caller-visible
    # mapping must not be re-read after the evaluator has started.
    observations = dict(observations)
    point_set = set(points)
    if any(type(x) is not int or type(y) is not int or x not in point_set
           for x, y in observations.items()):
        raise ValueError('observations must be exact integers within the domain')
    initial = _integers(initial_contexts, 'initial_contexts')
    if not set(initial) <= observations.keys():
        raise ValueError('initial contexts require observations')
    if max_proposals is not None and (type(max_proposals) is not int or max_proposals < 0):
        raise ValueError('max_proposals must be a nonnegative integer or None')
    used = {x: observations[x] for x in initial}
    counterexamples = []
    proposals = 0

    def result(status, reason, candidate=None):
        return DiscoveryResult(status, candidate, space, points, tuple(used.items()),
                               tuple(counterexamples), proposals, reason)

    def filter_space(space, evidence):
        return tuple(p for p in space if all(_predict(evaluate, p, x) == y
                                             for x, y in evidence.items()))

    space = filter_space(space, used)
    # Incomplete observations can eliminate candidates but cannot verify the domain.
    if not point_set <= observations.keys():
        used.update(observations)
        space = filter_space(space, used)
        return result('OPEN' if space else 'EXHAUSTED',
                      'MISSING_DOMAIN_OBSERVATIONS' if space else 'NO_CONSISTENT_CANDIDATE')
    while space:
        if max_proposals is not None and proposals >= max_proposals:
            return result('OPEN', 'PROPOSAL_BUDGET_EXHAUSTED')
        p = space[0]
        proposals += 1
        mismatch = next((x for x in points
                         if _predict(evaluate, p, x) != observations[x]), None)
        if mismatch is None:
            used.update((x, observations[x]) for x in points)
            space = filter_space(space, used)
            if p not in space:
                raise ValueError('inconsistent evaluator: verified candidate no longer agrees')
            return result('VERIFIED', 'EXHAUSTIVE_FINITE_DOMAIN_AGREEMENT', p)

        y = observations[mismatch]
        used[mismatch] = y
        counterexamples.append((mismatch, y))
        smaller = filter_space(space, {mismatch: y})
        if p in smaller:
            raise ValueError('inconsistent evaluator: counterexample did not reject candidate')
        space = smaller
    return result('EXHAUSTED', 'NO_CONSISTENT_CANDIDATE')


def infer_finite(candidates, observations, predict, *, identity):
    """Filter finite semantic hypotheses against explicit observations.

    predict(candidate, observation_id) returns the candidate's predicted
    string value or None when it makes no prediction. UNIQUE_RELATIVE means
    one candidate remains in this declared finite language and every supplied
    observation was predicted; it is not proof that the candidate is true.
    """
    from copy import deepcopy
    from collections.abc import Mapping
    rows = tuple(candidates)
    if not rows or not isinstance(observations, Mapping) or not callable(predict) or not callable(identity):
        raise ValueError('FINITE_HYPOTHESIS_INPUTS_REQUIRED')
    snapshot = dict(observations)
    if any(not isinstance(k, str) or not k.strip() or not isinstance(v, str)
           for k, v in snapshot.items()):
        raise ValueError('FINITE_HYPOTHESIS_OBSERVATIONS_INVALID')
    ids = tuple(identity(deepcopy(candidate)) for candidate in rows)
    if any(not isinstance(value, str) or not value.strip() for value in ids) or len(set(ids)) != len(ids):
        raise ValueError('FINITE_HYPOTHESIS_IDENTITIES_INVALID')
    remaining, remaining_ids, eliminated, unresolved = [], [], [], []
    for candidate, candidate_id in zip(rows, ids):
        mismatches, unknown = [], []
        for observation_id, observed in snapshot.items():
            predicted = predict(deepcopy(candidate), observation_id)
            if predicted is None:
                unknown.append(observation_id)
            elif not isinstance(predicted, str):
                raise ValueError('FINITE_HYPOTHESIS_PREDICTION_INVALID')
            elif predicted != observed:
                mismatches.append((observation_id, predicted, observed))
        if mismatches:
            eliminated.append((candidate_id, tuple(mismatches)))
        else:
            remaining.append(candidate)
            remaining_ids.append(candidate_id)
            if unknown:
                unresolved.append((candidate_id, tuple(unknown)))
    if not remaining:
        status = 'EXHAUSTED'
    elif len(remaining) == 1 and snapshot and not unresolved:
        status = 'UNIQUE_RELATIVE'
    else:
        status = 'OPEN'
    return {
        'status': status,
        'remaining': tuple(remaining),
        'remaining_ids': tuple(remaining_ids),
        'eliminated': tuple(eliminated),
        'unresolved': tuple(unresolved),
        'observation_ids': tuple(snapshot),
        'candidate_count': len(rows),
    }


def evaluate_polynomial(coefficients, x):
    """Exact integer Horner evaluation; coefficient order is constant first."""
    if type(x) is not int or not isinstance(coefficients, tuple) or any(type(c) is not int for c in coefficients):
        raise ValueError('integer coefficient tuple and integer input required')
    y = 0
    for c in reversed(coefficients):
        y = y * x + c
    return y


def polynomial_candidates(max_degree, coefficients, *, max_candidates=100_000):
    """Generate a finite coefficient-box language, rejecting oversized requests."""
    from itertools import product
    if type(max_degree) is not int or max_degree < 0:
        raise ValueError('max_degree must be a nonnegative integer')
    if type(max_candidates) is not int or max_candidates < 1:
        raise ValueError('max_candidates must be a positive integer')
    coeffs = _integers(coefficients, 'coefficients')
    if not coeffs or 0 not in coeffs:
        raise ValueError('coefficient set must contain zero')
    # A coefficient box C^w contains |C|^w tuples and w|C|^w slots.
    width = max_degree + 1
    choices = len(coeffs)
    # If choices >= 2, width >= bit_length(budget) implies
    # choices**width >= 2**width > budget. Reject before exponentiation.
    if width > max_candidates or (choices >= 2 and width >= max_candidates.bit_length()):
        raise ValueError('candidate budget exceeded')
    count = choices ** width
    slots = width * count
    if count > max_candidates or slots > 16 * max_candidates:
        raise ValueError('candidate budget exceeded')
    def rank(p):
        support_size = sum(c != 0 for c in p)
        l1_norm = sum(map(abs, p))
        return support_size, l1_norm, p

    return tuple(sorted(product(coeffs, repeat=width), key=rank))


def discover_polynomial(observations, domain, *, max_degree, coefficients,
                        initial_contexts=(), max_candidates=100_000, max_proposals=None):
    """Discover a polynomial in a declared finite language and finite domain."""
    candidates = polynomial_candidates(max_degree, coefficients, max_candidates=max_candidates)
    return discover_finite(candidates, domain, observations, evaluate_polynomial,
                           initial_contexts=initial_contexts, max_proposals=max_proposals)


def minimax_query(candidates, queries, evaluate):
    """Minimize max_y |{p in space: evaluate(p, x) = y}| over splitting queries.

    Return (query, largest bucket), retaining input order on ties.
    None means no permitted query splits the space.
    """
    from collections import Counter
    space = _candidates(candidates)
    points = _integers(queries, 'queries')
    if not callable(evaluate):
        raise ValueError('trusted evaluator required')
    population = len(space)
    if population < 2:
        return None
    best = None
    for x in points:
        outcome_sizes = Counter(_predict(evaluate, p, x) for p in space)
        worst_remaining = max(outcome_sizes.values())
        if worst_remaining < population and (best is None or worst_remaining < best[1]):
            best = (x, worst_remaining)
    return best


def assess_render_trace(*, basis, expected, observations, upper_bounds):
    """Check finite rendered measurements against caller-selected upper bounds.

    A missing frame or stale measurement cannot earn a pass. This does not
    infer continuous motion, aesthetic quality or measurement truth.
    """
    from math import isfinite
    ids=tuple(expected)
    if not isinstance(basis, str) or not basis.strip() or not ids:
        raise ValueError('INVALID_TRACE_SCOPE')
    expected_frames = set(ids)
    if (len(expected_frames) != len(ids)
            or not set(observations) <= expected_frames or not upper_bounds):
        raise ValueError('INVALID_TRACE_SCOPE')
    def number(x): return type(x) in (int,float) and isfinite(x)
    if any(not number(v) for v in upper_bounds.values()):
        raise ValueError('INVALID_BOUND')
    rows={}
    for frame in ids:
        row=observations.get(frame,{})
        values=row.get('metrics',{}) if row.get('basis')==basis else {}
        measurements = {}
        for metric, bound in upper_bounds.items():
            if metric not in values or not number(values[metric]):
                measurements[metric] = 'OPEN'
            else:
                measurements[metric] = 'PASS' if values[metric] <= bound else 'FAIL'
        rows[frame] = measurements
    states = {state for row in rows.values() for state in row.values()}
    if 'FAIL' in states:
        status = 'FAIL'
    elif 'OPEN' in states:
        status = 'OPEN'
    else:
        status = 'PASS_RELATIVE'
    return {'basis': basis, 'status': status, 'frames': rows, 'scope': len(ids)}


# Optional host-assisted source refinement. No repository or tool dependency.
@dataclass(frozen=True)
class SourceReplacement:
    location: str
    source: str
    relation: str
    clarity_reason: str


@dataclass(frozen=True)
class SourceReview:
    clarity: str
    preservation: str
    evidence: str


@dataclass(frozen=True)
class SourceAttempt:
    basis_sha256: str
    replacement: SourceReplacement
    review: SourceReview
    accepted: bool


def refine_source(source, propose, review, *, max_attempts):
    """Iterate over mathematical source replacements on a bounded snapshot.

    propose(current_source, attempts) returns a SourceReplacement or None.
    review(current_source, replacement) returns SourceReview: clarity is
    IMPROVED/NOT_IMPROVED/OPEN and preservation is PASS/FAIL/OPEN.
    Both are trusted host judgments on the supplied scope, not native proofs.
    The mathematical relation and reasons remain available for later review.
    Failed/open proposals leave the current source unchanged. Each accepted
    proposal becomes the next research basis. No repository writes occur.
    """
    if not isinstance(source, str) or not callable(propose) or not callable(review):
        raise ValueError('SOURCE_REFINEMENT_INPUTS_REQUIRED')
    if type(max_attempts) is not int or max_attempts < 0:
        raise ValueError('SOURCE_REFINEMENT_BUDGET_INVALID')

    def nonempty_text(value):
        return isinstance(value, str) and bool(value.strip())

    from hashlib import sha256

    current = source
    attempts = []
    for _ in range(max_attempts):
        replacement = propose(current, tuple(attempts))
        if replacement is None:
            reason = 'NO_FURTHER_PROPOSAL'
            break
        if (type(replacement) is not SourceReplacement
                or not isinstance(replacement.source, str)
                or not all(nonempty_text(v) for v in (
                    replacement.location, replacement.relation, replacement.clarity_reason))):
            raise ValueError('SOURCE_REPLACEMENT_INVALID')
        if replacement.source == current:
            assessment = SourceReview('NOT_IMPROVED', 'OPEN', 'Source is unchanged.')
        else:
            assessment = review(current, replacement)
            if (type(assessment) is not SourceReview
                    or assessment.clarity not in ('IMPROVED', 'NOT_IMPROVED', 'OPEN')
                    or assessment.preservation not in ('PASS', 'FAIL', 'OPEN')
                    or not nonempty_text(assessment.evidence)):
                raise ValueError('SOURCE_REVIEW_INVALID')
        accepted = assessment.clarity == 'IMPROVED' and assessment.preservation == 'PASS'
        basis_sha256 = sha256(current.encode("utf-8", errors="surrogatepass")).hexdigest()
        attempts.append(SourceAttempt(basis_sha256, replacement, assessment, accepted))
        if accepted:
            current = replacement.source
    else:
        reason = 'ATTEMPT_BUDGET_EXHAUSTED'
    return {
        'status': 'OPEN',
        'reason': reason,
        'source': current,
        'attempts': tuple(attempts),
        'accepted_count': sum(a.accepted for a in attempts),
        'verification_scope': 'HOST_REVIEWED_SOURCE_REPLACEMENTS_ONLY',
    }


def refine_file(path, propose, review, *, max_attempts=20):
    """Run the iterative mathematical-clarity capability on a UTF-8 source file.

    The host selects the least transparent remaining portion of the latest
    accepted source, derives a mathematical relationship, and tests its
    replacement. Keep investigating distinct opportunities within this file;
    a single accepted replacement is not a stopping condition. Return the
    accepted source and its initial byte identity for authorized integration.
    No writes occur here; the host must check the file's current identity.
    """
    from hashlib import sha256
    from pathlib import Path

    target = Path(path)
    original = target.read_bytes()
    source = original.decode('utf-8')
    result = refine_source(source, propose, review, max_attempts=max_attempts)
    return {**result, 'path': str(target),
            'original_sha256': sha256(original).hexdigest(),
            'currentness': 'CURRENT' if target.read_bytes() == original else 'STALE'}


# Systematic source refinement (additive host-assisted capability).
import ast
from hashlib import sha256
from itertools import product
from pathlib import Path
from math import isfinite


@dataclass(frozen=True)
class MathOpportunity:
    id: str
    location: str
    reason: str
    symbols: tuple[str, ...] = ()


@dataclass(frozen=True)
class MathIntegerAxis:
    name: str
    lower: int
    upper: int


@dataclass(frozen=True)
class MathFiniteAxis:
    """Explicit typed scalar cases, including noninteger boundary witnesses."""
    name: str
    values: tuple[int | float | str | bool | None, ...]


@dataclass(frozen=True)
class MathRelation:
    equation: str
    assumptions: tuple[str, ...]
    axes: tuple[MathIntegerAxis | MathFiniteAxis, ...]
    obligations: tuple[str, ...]


@dataclass(frozen=True)
class MathCandidate:
    source: str
    relation: MathRelation
    rationale: str


@dataclass(frozen=True)
class MathReview:
    # Relative to the complete current source: local, contextual, organization.
    clarity: tuple[int, int, int]
    preservation: str
    evidence: str


def _refinement_digest(source):
    return sha256(source.encode('utf-8', errors='surrogatepass')).hexdigest()


def _refinement_text(value):
    return isinstance(value, str) and bool(value.strip())


def python_opportunities(source):
    """Deterministic structural hints, not a completeness or clarity verdict."""
    tree = ast.parse(source)
    result = []
    kinds = (ast.BinOp, ast.BoolOp, ast.Compare, ast.IfExp, ast.For,
             ast.While, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    for node in ast.walk(tree):
        if isinstance(node, kinds):
            location = f'{node.lineno}:{node.col_offset}-{node.end_lineno}:{node.end_col_offset}'
            symbols = tuple(sorted({n.id for n in ast.walk(node) if isinstance(n, ast.Name)}))
            result.append((sum(1 for _ in ast.walk(node)), MathOpportunity(
                f'{type(node).__name__}:{location}', location, type(node).__name__, symbols)))
    return tuple(o for _, o in sorted(result, key=lambda row: (-row[0], row[1].id)))


def related_opportunities(opportunity, inventory):
    """Conservative symbol-overlap hints; no claim of semantic dependencies."""
    names = set(opportunity.symbols)
    return tuple(o.id for o in inventory if o.id != opportunity.id and names.intersection(o.symbols))


def boundary_probes(relation, *, limit=256):
    """Integer boundary probes and explicit finite scalar cases; never silently truncate."""
    if (not isinstance(relation, MathRelation) or not _refinement_text(relation.equation)
            or not isinstance(relation.assumptions, tuple)
            or not all(_refinement_text(a) for a in relation.assumptions)
            or not isinstance(relation.obligations, tuple) or not relation.obligations
            or not all(_refinement_text(o) for o in relation.obligations)
            or not isinstance(relation.axes, tuple) or not relation.axes
            or type(limit) is not int or limit < 1):
        raise ValueError('INVALID_RELATION_OR_PROBE_LIMIT')
    names, values = [], []
    count = 1
    for axis in relation.axes:
        if not isinstance(axis, (MathIntegerAxis, MathFiniteAxis)) or not _refinement_text(axis.name) or axis.name in names:
            raise ValueError('INVALID_PROBE_AXIS')
        if isinstance(axis, MathIntegerAxis):
            if type(axis.lower) is not int or type(axis.upper) is not int or axis.lower > axis.upper:
                raise ValueError('INVALID_INTEGER_AXIS')
            lo, hi = axis.lower, axis.upper
            points = tuple(sorted({x for x in (lo, lo+1, -1, 0, 1, (lo+hi)//2, hi-1, hi) if lo <= x <= hi}))
        else:
            points = axis.values
            if (not isinstance(points, tuple) or not points or
                    any(type(v) not in (int, float, str, bool, type(None)) or
                        (type(v) is float and not isfinite(v)) for v in points)):
                raise ValueError('INVALID_FINITE_AXIS')
            # Preserve type distinctions and signed zero.
            if len({(type(v), repr(v)) for v in points}) != len(points):
                raise ValueError('DUPLICATE_FINITE_CASE')
        count *= len(points)
        if count > limit:
            return None
        names.append(axis.name)
        values.append(points)
    return tuple(dict(zip(names, row)) for row in product(*values))


def refine_source_systematic(source, propose, review, compare, *, detect=python_opportunities,
                  max_candidates=100, max_probes=256):
    """Reinventory accepted revisions, compare alternatives, retain open coverage.

    detect(source) supplies ordered MathOpportunity records. propose(source, opportunity)
    supplies a finite iterable of MathCandidate alternatives. review(source, candidate)
    returns MathReview on the whole source. compare(source, candidate, probe) returns
    True/False/None for protected observations on the declared input; it is a
    trusted host adapter, not a proof. All callbacks must be bounded and reliable.
    No source writes occur. A finite detector is never global exhaustion evidence.
    """
    if (not isinstance(source, str) or not all(callable(x) for x in (detect, propose, review, compare))
            or type(max_candidates) is not int or max_candidates < 0
            or type(max_probes) is not int or max_probes < 1):
        raise ValueError('INVALID_REFINEMENT_INPUT')
    current = source
    seen = {_refinement_digest(current)}
    attempts, revisions = [], []
    remaining = max_candidates
    while True:
        basis = _refinement_digest(current)
        inventory = tuple(detect(current))
        if (any(not isinstance(o, MathOpportunity) or not all(_refinement_text(v) for v in (o.id, o.location, o.reason))
                or not isinstance(o.symbols, tuple) or not all(_refinement_text(s) for s in o.symbols) for o in inventory)
                or len({o.id for o in inventory}) != len(inventory)):
            raise ValueError('INVALID_OPPORTUNITY_INVENTORY')
        coverage = {o.id: 'UNREVIEWED' for o in inventory}
        changed = False
        tried = {}
        for opportunity in inventory:
            if remaining == 0:
                break
            eligible = []
            start = len(attempts)
            complete = True
            for candidate in propose(current, opportunity):
                if remaining == 0:
                    complete = False
                    break
                remaining -= 1
                if not isinstance(candidate, MathCandidate) or not isinstance(candidate.source, str) or not _refinement_text(candidate.rationale):
                    raise ValueError('INVALID_CANDIDATE')
                target = _refinement_digest(candidate.source)
                row = {'basis': basis, 'opportunity': opportunity.id, 'target': target,
                       'candidate': candidate, 'status': 'OPEN', 'review': None, 'probes': 0, 'observations': []}
                attempts.append(row)
                if target in seen:
                    row['status'] = 'REPEATED_SOURCE'
                    continue
                probes = boundary_probes(candidate.relation, limit=max_probes)
                # repr preserves finite-axis type and signed-zero distinctions.
                key = (target, repr(candidate.relation))
                if key in tried:
                    row.update(status='REPEATED_ATTEMPT', prior_status=tried[key]['status'])
                    continue
                tried[key] = row
                if detect is python_opportunities:
                    try:
                        ast.parse(candidate.source)
                    except SyntaxError:
                        row['status'] = 'INVALID_PYTHON_SYNTAX'
                        continue
                if probes is None:
                    row['status'] = 'PROBE_BUDGET_OPEN'
                    continue
                verdict = review(current, candidate)
                if (not isinstance(verdict, MathReview) or not isinstance(verdict.clarity, tuple)
                        or len(verdict.clarity) != 3 or any(type(x) is not int or x not in (-1, 0, 1) for x in verdict.clarity)
                        or verdict.preservation not in ('PASS', 'FAIL', 'OPEN') or not _refinement_text(verdict.evidence)):
                    raise ValueError('INVALID_REVIEW')
                row['review'] = verdict
                if verdict.preservation == 'FAIL' or min(verdict.clarity) < 0 or max(verdict.clarity) == 0:
                    row['status'] = 'REJECTED'
                    continue
                open_probe = False
                for probe in probes:
                    match = compare(current, candidate, dict(probe))
                    row['probes'] += 1
                    row['observations'].append((probe, match))
                    if match is False:
                        row.update(status='COUNTEREXAMPLE', counterexample=probe)
                        break
                    if match is None:
                        open_probe = True
                    elif match is not True:
                        raise ValueError('INVALID_COMPARISON_VERDICT')
                else:
                    if not open_probe and verdict.preservation == 'PASS':
                        row['status'] = 'ELIGIBLE'
                        eligible.append(row)
            states = {r.get('prior_status', r['status']) for r in attempts[start:]}
            coverage[opportunity.id] = ('BUDGET_OPEN' if not complete else
                                        'NO_CANDIDATE_OPEN' if not states else
                                        'EVIDENCE_OPEN' if states & {'OPEN', 'PROBE_BUDGET_OPEN'} else
                                        'CANDIDATES_REVIEWED_RELATIVE')
            if eligible:
                # Pareto comparison on relative whole-source review coordinates.
                def dominates(a, b):
                    x, y = a['review'].clarity, b['review'].clarity
                    return x != y and all(i >= j for i, j in zip(x, y))
                frontier = [a for a in eligible if not any(dominates(b, a) for b in eligible)]
                chosen = frontier[0]  # Stable tie policy; all alternatives retained.
                chosen['status'] = 'ACCEPTED'
                current = chosen['candidate'].source
                seen.add(chosen['target'])
                revisions.append({'basis': basis, 'target': chosen['target'], 'opportunity': opportunity.id,
                                  'frontier': tuple(a['target'] for a in frontier),
                                  'related': related_opportunities(opportunity, inventory), 'coverage': coverage.copy()})
                changed = True
                break  # Every prior review is stale, including unrelated hints.
        if not changed:
            return {'status': 'OPEN', 'reason': 'CANDIDATE_BUDGET' if remaining == 0 else 'DETECTOR_PASS_ENDED',
                    'source': current, 'basis': basis, 'attempts': tuple(attempts), 'revisions': tuple(revisions),
                    'coverage': coverage, 'remaining_candidates': remaining,
                    'verification_scope': 'HOST_REVIEW_AND_FINITE_PROBES'}


def refine_file_systematic(path, propose, review, compare, **options):
    """Return a candidate and currentness witness without writing the file."""
    target = Path(path)
    original = target.read_bytes()
    result = refine_source_systematic(original.decode('utf-8'), propose, review, compare, **options)
    return {**result, 'path': str(target), 'original_sha256': sha256(original).hexdigest(),
            'currentness': 'CURRENT' if target.read_bytes() == original else 'STALE'}


if __name__=="__main__":
    raise SystemExit(_self_test())
