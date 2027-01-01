# Governing specification: Documentation/Tool Specifications/Raise the Ceiling Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Docstring
# 2. Imports and dependencies: Standard library Fraction, Mapping and dataclasses
# 3. Constants and configuration: Explicit comparison basis, continuation admission and protections
# 4. Types and data structures: ComparisonBasis, candidate mappings and exact rational vectors
# 5. Input admission and normalization: _vector and run_raise_the_ceiling
# 6. Mathematical primitives: strict_dominates
# 7. Derived operations and algorithms: Finite nondominated frontier
# 8. Execution and orchestration: run_raise_the_ceiling
# 9. Result construction and validation: Typed candidate dispositions and result dictionary
# 10. Public interfaces: ComparisonBasis, strict_dominates, run_raise_the_ceiling

"""Bounded same-frame strict successor and Pareto frontier evaluation."""
from dataclasses import dataclass, fields
from fractions import Fraction
from collections.abc import Mapping

@dataclass(frozen=True)
class ComparisonBasis:
    """Identity of the declared comparison coordinates, not their proof."""

    contract: str
    evidence: str
    jobs: str
    population: str
    continuations: str
    protected_observations: str


def _valid_id(value):
    return type(value) is str and bool(value.strip())


def _continuation_admission(evidence):
    if not isinstance(evidence, Mapping):
        raise ValueError("CONTINUATION_ADMISSION_MAPPING_REQUIRED")
    verdicts = dict(evidence)
    if any(not _valid_id(key) or (value is not None and type(value) is not bool)
           for key, value in verdicts.items()):
        raise ValueError("INVALID_CONTINUATION_ADMISSION")
    return verdicts


def _vector(values):
    result = tuple(Fraction(v) if type(v) in (int, str, Fraction) else
                   _invalid_number() for v in values)
    if not result:
        raise ValueError("NONEMPTY_OBJECTIVES_REQUIRED")
    return result

def _invalid_number():
    raise ValueError("EXACT_RATIONAL_REQUIRED")

def strict_dominates(left, right):
    a, b = _vector(left), _vector(right)
    return _dominates_normalized(a, b)


def _dominates_normalized(a, b):
    if len(a) != len(b):
        raise ValueError("OBJECTIVE_DIMENSION_MISMATCH")
    return all(x >= y for x, y in zip(a, b)) and a != b


def _frontier(accepted, dimensions):
    if not accepted:
        return ()
    # Compare objective vectors, not candidate identities. Equal-vector
    # candidates remain distinct in the returned input-order frontier.
    vectors = set(accepted.values())
    if dimensions == 1:
        maximal = {max(vectors)}
    elif dimensions == 2:
        maximal = set()
        # Descending first coordinate: a new maximal vector must strictly raise the second.
        maximum_second_coordinate = None
        for score in sorted(vectors, reverse=True):
            if maximum_second_coordinate is None or score[1] > maximum_second_coordinate:
                maximal.add(score)
                maximum_second_coordinate = score[1]
    else:
        # In descending lexicographic order, later distinct vectors cannot
        # dominate earlier ones. Any earlier dominated vector has an earlier
        # maximal dominator by transitivity, so retain only maximal witnesses.
        skyline = []
        for v in sorted(vectors, reverse=True):
            if not any(all(a >= b for a, b in zip(w, v)) for w in skyline):
                skyline.append(v)
        maximal = set(skyline)
    return tuple(key for key, score in accepted.items() if score in maximal)


def run_raise_the_ceiling(*, frame, baseline, protections, candidates,
                          continuation_admission=None):
    """Compare finite successors on a shared basis and declared admissibility.

    A structured basis requires explicit supplied tri-state admission evidence;
    its absence cannot silently license a candidate. An opaque legacy frame
    may opt in; otherwise only its prior bounded comparison is performed.
    """
    structured = type(frame) is ComparisonBasis
    if structured:
        if any(not _valid_id(getattr(frame, coordinate.name)) for coordinate in fields(frame)):
            raise ValueError("COMPARISON_BASIS_COORDINATE_REQUIRED")
    elif not isinstance(frame, str) or not frame:
        raise ValueError("FRAME_REQUIRED")
    gated = structured or continuation_admission is not None
    licenses = {} if continuation_admission is None else _continuation_admission(continuation_admission)
    base = _vector(baseline)
    if isinstance(protections, (str, bytes, Mapping)):
        raise ValueError("PROTECTION_ID_COLLECTION_REQUIRED")
    protections = tuple(protections)
    if any(not _valid_id(p) for p in protections):
        raise ValueError("PROTECTION_ID_COLLECTION_REQUIRED")
    required = frozenset(protections)
    accepted, rejected, unresolved = {}, {}, {}
    seen = set()
    generated, licensed = [], []
    for candidate in candidates:
        key = candidate["id"]
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError("UNIQUE_CANDIDATE_ID_REQUIRED")
        seen.add(key)
        generated.append(key)
        if candidate.get("frame") is None:
            unresolved[key] = "FRAME_UNKNOWN"
            continue
        candidate_frame = candidate["frame"]
        if (structured and type(candidate_frame) is not ComparisonBasis) or candidate_frame != frame:
            rejected[key] = "FRAME_DRIFT"
            continue
        if gated:
            license_verdict = licenses.get(key)
            if license_verdict is False:
                rejected[key] = "CONTINUATION_NOT_ADMITTED"
                continue
            if license_verdict is not True:
                unresolved[key] = "CONTINUATION_ADMISSION_OPEN"
                continue
            licensed.append(key)
        if candidate.get("objectives") is None:
            unresolved[key] = "OBJECTIVES_UNKNOWN"
            continue
        score = _vector(candidate["objectives"])
        if not _dominates_normalized(score, base):
            rejected[key] = "NO_STRICT_PARETO_GAIN"
            continue
        evidence = candidate.get("protection", {})
        if not isinstance(evidence, Mapping):
            raise ValueError("PROTECTION_MAPPING_REQUIRED")
        if any(v is not None and type(v) is not bool for v in evidence.values()):
            raise ValueError("TRISTATE_PROTECTION_REQUIRED")
        if any(evidence.get(p) is False for p in required):
            rejected[key] = "PROTECTION_FAILURE"
        elif any(evidence.get(p) is not True for p in required):
            unresolved[key] = "PROTECTION_EVIDENCE_OPEN"
        else:
            accepted[key] = score
    frontier = _frontier(accepted, len(base))
    return {"status": "GAIN" if frontier else "OPEN" if unresolved else "NO_GAIN_IN_SUPPLIED_SET",
            "frontier": frontier, "admissible": tuple(accepted),
            "generated_candidates": tuple(generated),
            "licensed_continuations": tuple(licensed) if gated else None,
            "rejected": rejected, "unresolved": unresolved,
            "global_maximality": "OPEN"}
