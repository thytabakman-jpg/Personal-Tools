# Governing specification: Documentation/Tool Specifications/Integrity Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Docstring
# 2. Imports and dependencies: Standard library combinations and Mapping
# 3. Constants and configuration: Direction labels and route bound
# 4. Types and data structures: Route mappings and certificate tuples
# 5. Input admission and normalization: run_integrity input checks
# 6. Mathematical primitives: Coverage, incompatibility and reachability
# 7. Derived operations and algorithms: minimal_certificates
# 8. Execution and orchestration: run_integrity
# 9. Result construction and validation: Directional status and reopen candidates
# 10. Public interfaces: run_integrity, reopen_set

"""Bounded directional support integrity with minimal compatible certificates."""
from itertools import combinations
from collections.abc import Mapping

FORWARD_REALIZATION = "FORWARD_REALIZATION"
REVERSE_GROUNDING = "REVERSE_GROUNDING"
MAX_VALID_ROUTES = 16

def reopen_set(object_id, dependents):
    seen, todo = {object_id}, [object_id]
    while todo:
        for target in dependents.get(todo.pop(), ()):
            if target not in seen:
                seen.add(target)
                todo.append(target)
    return frozenset(seen)

def minimal_certificates(obligations, valid, incompatible):
    certificates = []
    for size in range(1,len(valid)+1):
        for group in combinations(valid,size):
            keys = frozenset(group)
            if any(prior <= keys for prior in certificates):
                continue
            if any(pair <= keys for pair in incompatible):
                continue
            covered = set().union(*(valid[k] for k in group))
            if obligations <= covered:
                certificates.append(keys)
    return tuple(certificates)

def run_integrity(*, object_id, direction, job, basis, obligations, routes,
                  incompatible=(), completeness=None, dependents=None):
    if any(not isinstance(x,str) or not x for x in (object_id,job,basis)):
        raise ValueError("OBJECT_JOB_BASIS_REQUIRED")
    if direction not in (FORWARD_REALIZATION,REVERSE_GROUNDING):
        raise ValueError("DIRECTION_REQUIRED")
    if completeness is not None and type(completeness) is not bool:
        raise ValueError("TRISTATE_COMPLETENESS_REQUIRED")
    required=frozenset(obligations)
    if not required:
        raise ValueError("NONEMPTY_OBLIGATIONS_REQUIRED")
    valid, unknown, seen = {}, [], set()
    for route in routes:
        key=route["id"]
        if not isinstance(key,str) or not key or key in seen:
            raise ValueError("UNIQUE_ROUTE_ID_REQUIRED")
        seen.add(key)
        terminal=route.get("terminal_valid")
        if terminal is not None and type(terminal) is not bool:
            raise ValueError("TRISTATE_TERMINAL_VALIDITY_REQUIRED")
        covered=frozenset(route["covers"])
        if terminal is True:
            valid[key]=covered
        elif terminal is None:
            unknown.append(key)
    pairs=tuple(frozenset(pair) for pair in incompatible)
    if any(len(pair)!=2 or not pair <= seen for pair in pairs):
        raise ValueError("KNOWN_DISTINCT_ROUTE_PAIR_REQUIRED")
    if dependents is None:
        dependents={}
    if not isinstance(dependents, Mapping):
        raise ValueError("DEPENDENT_MAPPING_REQUIRED")
    bounded=len(valid)<=MAX_VALID_ROUTES
    certificates=minimal_certificates(required,valid,pairs) if bounded else ()
    if certificates:
        status="PASS"
    elif bounded and completeness is True and not unknown:
        status="FAIL"
    else:
        status="OPEN"
    defect=None
    if status=="FAIL":
        defect="ORPHAN" if direction==FORWARD_REALIZATION else "GHOST"
    return {"status":status,"direction":direction,"defect":defect,
            "certificates":certificates,"unknown_routes":tuple(unknown),
            "certificate_search_completed":bounded,
            "reopen_candidates":reopen_set(object_id,dependents) if status!="PASS" else frozenset(),
            "supported_conflict":"OPEN"}
