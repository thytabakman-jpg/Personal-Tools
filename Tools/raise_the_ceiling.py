# Governing specification: Documentation/Tool Specifications/Raise the Ceiling Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Docstring
# 2. Imports and dependencies: Standard library Fraction and Mapping
# 3. Constants and configuration: Explicit frame and protections
# 4. Types and data structures: Candidate mappings and exact rational vectors
# 5. Input admission and normalization: _vector and run_raise_the_ceiling
# 6. Mathematical primitives: strict_dominates
# 7. Derived operations and algorithms: Finite nondominated frontier
# 8. Execution and orchestration: run_raise_the_ceiling
# 9. Result construction and validation: Typed candidate dispositions and result dictionary
# 10. Public interfaces: strict_dominates, run_raise_the_ceiling

"""Bounded same-frame strict successor and Pareto frontier evaluation."""
from fractions import Fraction
from collections.abc import Mapping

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
    if len(a) != len(b):
        raise ValueError("OBJECTIVE_DIMENSION_MISMATCH")
    return all(x >= y for x, y in zip(a, b)) and any(x > y for x, y in zip(a, b))

def run_raise_the_ceiling(*, frame, baseline, protections, candidates):
    if not isinstance(frame, str) or not frame:
        raise ValueError("FRAME_REQUIRED")
    base = _vector(baseline)
    required = frozenset(protections)
    accepted, rejected, unresolved = {}, {}, {}
    seen = set()
    for candidate in candidates:
        key = candidate["id"]
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError("UNIQUE_CANDIDATE_ID_REQUIRED")
        seen.add(key)
        if candidate.get("frame") is None:
            unresolved[key] = "FRAME_UNKNOWN"
            continue
        if candidate["frame"] != frame:
            rejected[key] = "FRAME_DRIFT"
            continue
        if candidate.get("objectives") is None:
            unresolved[key] = "OBJECTIVES_UNKNOWN"
            continue
        score = _vector(candidate["objectives"])
        if not strict_dominates(score, base):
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
    frontier = tuple(k for k, score in accepted.items()
                     if not any(strict_dominates(other, score)
                                for other in accepted.values()))
    return {"status": "GAIN" if frontier else "OPEN" if unresolved else "NO_GAIN_IN_SUPPLIED_SET",
            "frontier": frontier, "admissible": tuple(accepted),
            "rejected": rejected, "unresolved": unresolved,
            "global_maximality": "OPEN"}
