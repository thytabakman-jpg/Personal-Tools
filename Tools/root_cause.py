# Governing specification: Documentation/Tool Specifications/Root Cause Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Docstring
# 2. Imports and dependencies: Standard library Mapping
# 3. Constants and configuration: Explicit diagnostic frame
# 4. Types and data structures: Hypothesis and observation mappings
# 5. Input admission and normalization: Frame and verdict validation
# 6. Mathematical primitives: Prediction comparison
# 7. Derived operations and algorithms: Survivor and root candidate calculation
# 8. Execution and orchestration: run_root_cause
# 9. Result construction and validation: Result dictionary and evidence dispositions
# 10. Public interfaces: run_root_cause

"""Bounded evidence-relative root discrimination; not autonomous causal inference."""
from collections.abc import Mapping

def _tristate(value):
    if value is not None and type(value) is not bool:
        raise ValueError("TRISTATE_VERDICT_REQUIRED")
    return value

def run_root_cause(*, failure, contrast, recurrence, root_criterion,
                   observations, hypotheses, coverage=None):
    if any(not isinstance(x,str) or not x for x in
           (failure, contrast, recurrence, root_criterion)):
        raise ValueError("EXPLICIT_DIAGNOSTIC_FRAME_REQUIRED")
    if not isinstance(observations, Mapping) or not observations:
        raise ValueError("ADMITTED_OBSERVATIONS_REQUIRED")
    _tristate(coverage)
    surviving, qualified, rejected, unresolved, excluded = [], [], {}, {}, {}
    seen = set()
    for h in hypotheses:
        key = h["id"]
        if not isinstance(key,str) or not key or key in seen:
            raise ValueError("UNIQUE_HYPOTHESIS_ID_REQUIRED")
        seen.add(key)
        predictions = h.get("predictions", {})
        if not isinstance(predictions,Mapping):
            raise ValueError("PREDICTION_MAPPING_REQUIRED")
        causal = _tristate(h.get("causal"))
        root = _tristate(h.get("root"))
        mismatch = tuple(k for k,v in observations.items()
                         if k in predictions and predictions[k] != v)
        if mismatch:
            rejected[key] = mismatch
            continue
        surviving.append(key)
        missing = tuple(k for k in observations if k not in predictions)
        if causal is False or root is False:
            excluded[key] = "CAUSAL_OR_ROOT_CRITERION_FAILED"
        elif missing or causal is not True or root is not True:
            unresolved[key] = {"missing_predictions": missing, "causal":causal, "root":root}
        else:
            qualified.append(key)
    if len(qualified)>1:
        status = "PLURAL"
    elif len(qualified)==1 and len(surviving)==1 and coverage is True:
        status = "UNIQUE_ROOT_IN_FRAME"
    elif not surviving and coverage is True:
        status = "NO_SUPPORTED_ROOT_IN_FRAME"
    else:
        status = "OPEN"
    return {"status":status, "surviving":tuple(surviving),
            "qualified_roots":tuple(qualified), "contradicted":rejected,
            "excluded_from_roots":excluded, "unresolved":unresolved,
            "hypothesis_coverage":coverage}
