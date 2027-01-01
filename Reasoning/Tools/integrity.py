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

def _ids(values, error):
    if isinstance(values, (str, bytes, Mapping)):
        raise ValueError(error)
    try:
        values = tuple(values)
    except TypeError as exc:
        raise ValueError(error) from exc
    if any(type(x) is not str or not x.strip() for x in values):
        raise ValueError(error)
    return frozenset(values)


def reopen_set(object_id, dependents):
    if type(object_id) is not str or not object_id.strip() or not isinstance(dependents, Mapping):
        raise ValueError("DEPENDENT_MAPPING_REQUIRED")
    graph = {}
    for key, targets in dependents.items():
        if type(key) is not str or not key.strip():
            raise ValueError("DEPENDENT_ID_REQUIRED")
        graph[key] = _ids(targets, "DEPENDENT_IDS_REQUIRED")
    seen, todo = {object_id}, [object_id]
    while todo:
        for target in graph.get(todo.pop(), ()):
            if target not in seen:
                seen.add(target)
                todo.append(target)
    return frozenset(seen)

def minimal_certificates(obligations, valid, incompatible):
    # For nonempty obligations, an adequate family cannot contain a route
    # that covers none of them and still be inclusion-minimal.
    # A missing obligation in the union rules out every family at once.
    if obligations:
        valid = {key: covers for key, covers in valid.items() if obligations & covers}
        if not obligations <= set().union(*valid.values()):
            return ()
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
    if any(not isinstance(x,str) or not x.strip() for x in (object_id,job,basis)):
        raise ValueError("OBJECT_JOB_BASIS_REQUIRED")
    if direction not in (FORWARD_REALIZATION,REVERSE_GROUNDING):
        raise ValueError("DIRECTION_REQUIRED")
    if completeness is not None and type(completeness) is not bool:
        raise ValueError("TRISTATE_COMPLETENESS_REQUIRED")
    required=_ids(obligations, "OBLIGATION_IDS_REQUIRED")
    if not required:
        raise ValueError("NONEMPTY_OBLIGATIONS_REQUIRED")
    valid, unknown, seen = {}, [], set()
    for route in routes:
        key=route["id"]
        if not isinstance(key,str) or not key.strip() or key in seen:
            raise ValueError("UNIQUE_ROUTE_ID_REQUIRED")
        seen.add(key)
        terminal=route.get("terminal_valid")
        if terminal is not None and type(terminal) is not bool:
            raise ValueError("TRISTATE_TERMINAL_VALIDITY_REQUIRED")
        covered=_ids(route["covers"], "COVERED_OBLIGATION_IDS_REQUIRED")
        if not covered <= required:
            raise ValueError("COVERAGE_OUTSIDE_DECLARED_OBLIGATIONS")
        if terminal is True:
            valid[key]=covered
        elif terminal is None:
            unknown.append(key)
    pairs=tuple(_ids(pair, "INCOMPATIBLE_ROUTE_PAIR_REQUIRED") for pair in incompatible)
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
