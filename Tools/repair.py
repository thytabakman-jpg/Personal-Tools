# Executable responsibility map (logical sections; source order may differ):
# 1. Identity: module docstring and governing specification
# 2. Imports: standard library Mapping
# 3. Configuration: explicit requirements and protections
# 4. Types: text candidates, predicate mappings and result records
# 5. Admission: _checks and run_repair input validation
# 6. Primitives: _evaluate tri-state predicate execution
# 7. Algorithms: defect, regression, protection and gain comparison
# 8. Orchestration: run_repair
# 9. Result: baseline checks, candidate assessments and scoped dispositions
# 10. Public interface: run_repair

"""Bounded candidate repair evaluation; see Repair Specification §§3–8.

Checks execute on immutable text. The host owns their semantics and coverage,
proposes candidates and authorizes any external mutation. No automatic edits.
"""
from collections.abc import Mapping


def _checks(rows):
    if not isinstance(rows, Mapping):
        raise ValueError('CHECK_MAPPING_REQUIRED')
    result = dict(rows)
    if any(not isinstance(k, str) or not k.strip() or not callable(v)
           for k, v in result.items()):
        raise ValueError('INVALID_CHECK')
    return result


def _evaluate(text, checks):
    results = {}
    for key, check in checks.items():
        try:
            value = check(text)
            if value is not True and value is not False and value is not None:
                raise ValueError('EXPECTED_TRUE_FALSE_OR_NONE')
            results[key] = ('PASS' if value is True else 'FAIL' if value is False else 'OPEN', None)
        except Exception as exc:
            results[key] = ('BLOCKED', type(exc).__name__)
    return results


def run_repair(original, candidates, requirements, protections=()):
    """Evaluate supplied text candidates against executed predicate checks.

    requirements: id -> text predicate. protections: subset of requirement IDs
    that must pass on both states. Retain every non-regressing strict gain;
    unknown evidence is never accepted as preservation or defect correction.
    """
    checks = _checks(requirements)
    if not isinstance(original, str) or not checks or not isinstance(candidates, Mapping):
        raise ValueError('INVALID_REPAIR_FRAME')
    candidates = dict(candidates)
    if any(not isinstance(k, str) or not k.strip() or not isinstance(v, str)
           for k, v in candidates.items()):
        raise ValueError('INVALID_CANDIDATE')
    if isinstance(protections, str):
        raise ValueError('INVALID_PROTECTIONS')
    protected = frozenset(protections)
    if not protected <= checks.keys():
        raise ValueError('UNKNOWN_PROTECTION')
    before = _evaluate(original, checks)
    defects = tuple(k for k, v in before.items() if v[0] == 'FAIL')
    assessments, accepted = {}, []
    for key, text in candidates.items():
        after = _evaluate(text, checks)
        resolved = tuple(k for k in defects if after[k][0] == 'PASS')
        regressions = tuple(k for k in checks if before[k][0] == 'PASS' and after[k][0] == 'FAIL')
        unknown = tuple(k for k in checks if before[k][0] in ('OPEN', 'BLOCKED')
                        or after[k][0] in ('OPEN', 'BLOCKED'))
        protection_failures = tuple(k for k in checks if k in protected and
                                    'FAIL' in (before[k][0], after[k][0]))
        if regressions or protection_failures:
            status = 'REJECTED'
        elif unknown:
            status = 'OPEN'
        elif resolved:
            status = 'VERIFIED_GAIN_IN_FRAME'
            accepted.append(key)
        else:
            status = 'NO_GAIN'
        assessments[key] = {'status': status, 'checks': after, 'resolved': resolved,
                            'regressions': regressions, 'unknown': unknown,
                            'protection_failures': protection_failures}
    if accepted:
        status = 'VERIFIED_GAIN_IN_FRAME'
    elif all(v[0] == 'PASS' for v in before.values()):
        status = 'NO_DEFECT_IN_FRAME'
    else:
        status = 'OPEN'
    return {'status': status, 'original': original, 'before': before, 'defects': defects,
            'accepted': tuple(accepted), 'proposals': candidates, 'assessments': assessments,
            'global_status': 'OPEN'}
