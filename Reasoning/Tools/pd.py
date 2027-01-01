# Governing specification: Documentation/Tool Specifications/PD Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring
# 2. Imports and dependencies: Imports at module start
# 3. Constants and configuration: No separate configuration block; parameters belong to entry points
# 4. Types and data structures: Case/representation mappings and _InvalidEquivalence
# 5. Input admission and normalization: _callable, _fixed_partition and public entry admission
# 6. Mathematical primitives: _fixed_partition, _minimal_sensitive_sets
# 7. Derived operations and algorithms: result_partition, minimal_sensitive_sets; pair/support reduction
# 8. Execution and orchestration: run_pd, run_pd_audit
# 9. Result construction and validation: Result dictionaries and invalid-frame/error branches
# 10. Public interfaces: result_partition, minimal_sensitive_sets, run_pd, run_pd_audit

"""Reference candidate: native fixed-frame PD and PDAudit cores.

PD identifies result-changing distinctions relative to an admitted case set,
result map/equivalence, and one or more explicit coordinate representations.
Unknown or absent semantic bindings remain OPEN.
"""
from __future__ import annotations
from typing import Any, Callable, Mapping
from copy import deepcopy
from itertools import combinations

def _callable(value:Any,name:str)->Callable:
    if not callable(value):
        raise TypeError(f"{name}_CALLABLE_REQUIRED")
    return value

class _InvalidEquivalence(ValueError):
    pass

class _InvalidRepresentation(ValueError):
    pass


def _fixed_partition(cases,rho,approx):
    # Snapshot each result once, including providers that reuse mutable buffers.
    results=tuple(deepcopy(rho(case)) for case in cases)
    groups=[]
    classes=[]
    for i,result in enumerate(results):
        if approx(deepcopy(result),deepcopy(result)) is not True:
            raise _InvalidEquivalence("PD_EQUIVALENCE_REFLEXIVITY_OR_TYPE")
        matched=set()
        for j,prior in enumerate(results[:i]):
            forward=approx(deepcopy(result),deepcopy(prior))
            reverse=approx(deepcopy(prior),deepcopy(result))
            if type(forward) is not bool or type(reverse) is not bool:
                raise _InvalidEquivalence("PD_EQUIVALENCE_BOOLEAN_REQUIRED")
            if forward != reverse:
                raise _InvalidEquivalence("PD_EQUIVALENCE_ASYMMETRIC")
            if forward:
                matched.add(j)
        if matched:
            class_id=classes[min(matched)]
            expected={j for j,c in enumerate(classes) if c==class_id}
            if matched!=expected:
                raise _InvalidEquivalence("PD_EQUIVALENCE_NONTRANSITIVE")
        else:
            class_id=len(groups)
            groups.append({"representative":result,"cases":[]})
        groups[class_id]["cases"].append(cases[i])
        classes.append(class_id)
    return tuple(groups),tuple(classes)


def result_partition(cases,*,rho:Callable,approx:Callable):
    return _fixed_partition(tuple(cases),rho,approx)[0]

def minimal_sensitive_sets(cases,*,rho:Callable,approx:Callable,representation:Callable):
    cases=tuple(cases)
    _,classes=_fixed_partition(cases,rho,approx)
    return _minimal_sensitive_sets(cases,classes,representation)


def _minimal_sensitive_sets(cases,classes,representation):
    values=[deepcopy(tuple(representation(case))) for case in cases]
    if not values:
        return ()
    width=len(values[0])
    if any(len(value)!=width for value in values):
        raise _InvalidRepresentation("PD_REPRESENTATION_ARITY_DRIFT")

    # A differing-result pair witnesses exactly the coordinates on which
    # its representations differ, and every superset of those coordinates.
    # Therefore the minimal witnesses are the inclusion-minimal pair supports;
    # enumerating the entire coordinate powerset is unnecessary.
    supports=set()
    for i, j in combinations(range(len(cases)), 2):
        if classes[i] != classes[j]:
            difference_support = tuple(k for k in range(width) if values[i][k] != values[j][k])
            supports.add(difference_support)
    sensitive=[]
    for support in sorted(supports,key=lambda x:(len(x),x)):
        if not any(set(prev).issubset(support) for prev in sensitive):
            sensitive.append(support)
    return tuple(sensitive)

def run_pd(
    cases,
    *,
    rho:Callable,
    approx:Callable,
    representations:Mapping[str,Callable],
    allow_empty_domain:bool=False,
)->dict[str,Any]:
    """Recover quotient result classes, fibers, and representation-relative MinSens."""
    cases=tuple(cases)
    if not cases and allow_empty_domain is not True:
        return {"status":"OPEN","blocker":"PD_CASE_DOMAIN_REQUIRED","result":None}
    rho=_callable(rho,"PD_RHO")
    approx=_callable(approx,"PD_APPROX")
    if not isinstance(representations,Mapping) or not representations:
        return {"status":"OPEN","blocker":"PD_REPRESENTATION_REQUIRED","result":None}

    reps={}
    for name,fn in representations.items():
        key=str(name)
        if key in reps:
            return {"status":"OPEN","blocker":"PD_REPRESENTATION_ID_COLLISION:"+key,"result":None}
        reps[key]=_callable(fn,f"PD_REPRESENTATION_{name}")

    try:
        groups,classes=_fixed_partition(cases,rho,approx)
    except _InvalidEquivalence as exc:
        return {"status":"OPEN","blocker":str(exc),"result":None}
    minimal={}
    for name,fn in reps.items():
        try:
            minimal[name]=_minimal_sensitive_sets(cases,classes,fn)
        except _InvalidRepresentation as exc:
            return {"status":"OPEN","blocker":str(exc)+":"+name,"result":None}
    delta=tuple(
        (left,cases[j])
        for i,left in enumerate(cases)
        for j in range(i+1,len(cases))
        if classes[i]!=classes[j]
    )
    collapse=tuple(name for name,sets in minimal.items() if () in sets)

    result={
        "result_classes":tuple(group["representative"] for group in groups),
        "fibers":tuple(tuple(group["cases"]) for group in groups),
        "minimal_sensitive":minimal,
        "pair_difference_relation":delta,
        "representation_collapse":collapse,
        "OPEN":(),
    }
    return {"status":"RELATIVE_CLOSE","result":result}


# PDAudit: reuse the same PD engine; preserve the separate public operation.
def run_pd_audit(
    cases,
    *,
    rho:Callable,
    approx:Callable,
    representations:Mapping[str,Callable],
    kappa_cases:Callable|None=None,
    kappa_representations:Callable|None=None,
)->dict[str,Any]:
    """PDAudit_1.1=<R_T,Fib_rho,{lambda,MinSens_lambda},kappa_A,kappa_Lambda>."""
    cases=tuple(cases)
    base=run_pd(cases,rho=rho,approx=approx,representations=representations)
    if base["status"]!="RELATIVE_CLOSE":
        return base
    result=dict(base["result"])
    if kappa_cases is not None and not callable(kappa_cases):
        raise TypeError("PDAUDIT_KAPPA_A_CALLABLE_REQUIRED")
    if kappa_representations is not None and not callable(kappa_representations):
        raise TypeError("PDAUDIT_KAPPA_LAMBDA_CALLABLE_REQUIRED")

    result.update({
        "kappa_A":None if kappa_cases is None else kappa_cases(cases),
        "kappa_Lambda":None if kappa_representations is None else kappa_representations(representations),
        "raw_output_immutable":True,
        "normalization_separate":True,
        "analytic_eligibility_separate_from_governance":True,
        "zero_incremental_yield_visible":True,
    })
    return {"status":"RELATIVE_CLOSE","result":result}


def minimal_determining_sets(cases, *, rho: Callable, approx: Callable,
                             representation: Callable):
    """Return inclusion-minimal coordinate sets determining result class.

    This is a separate fixed-frame operation: unlike MinSens, every
    determining set must hit every support of an inequivalent-result pair.
    A collapsed representation admits no determining set; a constant result
    admits the empty determining set. An absent domain is not admitted.
    The worst-case output can be exponential in the number of coordinates.
    Existing PD and PDAudit interfaces are unchanged.
    """
    cases = tuple(cases)
    if not cases:
        raise ValueError("PD_CASE_DOMAIN_REQUIRED")
    supports = minimal_sensitive_sets(cases, rho=rho, approx=approx,
                                      representation=representation)
    frontier = {frozenset()}
    for support in supports:
        if not support:
            return ()
        edge = frozenset(support)
        candidates = {h for h in frontier if h & edge}
        candidates.update(h | {i} for h in frontier if not h & edge for i in edge)
        minimal = set()
        for h in sorted(candidates, key=lambda x: (len(x), tuple(sorted(x)))):
            if not any(m <= h for m in minimal):
                minimal.add(h)
        frontier = minimal
    return tuple(sorted((tuple(sorted(h)) for h in frontier),
                        key=lambda x: (len(x), x)))
