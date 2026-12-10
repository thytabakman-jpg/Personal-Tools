"""Verify: claim-relative aggregation of independent obligation witnesses."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Witness:
    obligation: str
    basis: str
    source: str
    status: str

def verify(basis, required, witnesses):
    """Aggregate independent witnesses on one claim basis.

    A stale PASS is not current evidence. Missing or OPEN evidence remains
    OPEN; opposing current PASS and FAIL witnesses produce CONFLICT.
    PASS_RELATIVE covers the admitted obligations, not the whole artifact.
    """
    if isinstance(required,(str,bytes)):
        raise ValueError('invalid claim basis')
    ids=tuple(required)
    if not isinstance(basis,str) or not basis.strip() or not ids or any(not isinstance(i,str) or not i.strip() for i in ids) or len(set(ids))!=len(ids): raise ValueError('invalid claim basis')
    rows={i:[] for i in ids}; stale=[]
    for w in witnesses:
        if not isinstance(w,Witness) or w.obligation not in rows or not w.source.strip() or w.status not in {'PASS','FAIL','OPEN','BLOCKED'}: raise ValueError('invalid witness')
        if w.basis!=basis: stale.append(w)
        else: rows[w.obligation].append(w)
    results={}
    for i,rs in rows.items():
        s={w.status for w in rs}
        results[i]='CONFLICT' if {'PASS','FAIL'}<=s else 'FAIL' if 'FAIL' in s else 'BLOCKED' if 'BLOCKED' in s else 'OPEN' if 'OPEN' in s or not s else 'PASS'
    s=set(results.values())
    status=next((x for x in ('CONFLICT','FAIL','BLOCKED','OPEN') if x in s),'PASS_RELATIVE')
    return {'status':status,'obligations':results,'evidence':{i:tuple(v) for i,v in rows.items()},'stale':tuple(stale)}


def verify_hierarchy(basis, parents, gates, constraints, admitted_deltas, realized_deltas, witnesses):
    """Recover the bounded RecursiveCompiler global-closure judgement.

    Node gates, edge and constraint witnesses, delta identity and fixed-point
    witness are required on one basis. The host owns inventory and witness truth.
    """
    if not isinstance(parents,dict) or not parents or not all(isinstance(n,str) and n and (p is None or isinstance(p,str)) for n,p in parents.items()):
        raise ValueError('invalid hierarchy')
    issues=[]
    roots=[n for n,p in parents.items() if p is None]
    if len(roots)!=1: issues.append('EXACTLY_ONE_ROOT_REQUIRED')
    # A parent chain either terminates, reaches a known classification, or
    # repeats a node in its current path. Every node in that path shares the
    # same cycle-reachability result. Each node is classified at most once.
    cyclic={}
    for n in parents:
        a=n; path=[]; seen=set()
        while a is not None and a in parents and a not in cyclic and a not in seen:
            path.append(a); seen.add(a); a=parents[a]
        reaches_cycle=a in seen or cyclic.get(a,False)
        for node in path: cyclic[node]=reaches_cycle
    for n,p in parents.items():
        if p is not None and p not in parents: issues.append('MISSING_PARENT:'+n)
        if cyclic[n]: issues.append('HIERARCHY_CYCLE:'+n)
    if not isinstance(gates,dict) or set(gates)!=set(parents) or not isinstance(constraints,dict) or not set(constraints)<=set(parents):
        raise ValueError('node obligation inventory mismatch')
    required=[]
    # Length-prefix identity avoids collisions between names containing separators.
    def key(kind,*parts): return kind+''.join(':'+str(len(p))+':'+p for p in parts)
    for n,p in parents.items():
        for kind,items in [('gate',gates[n]),('constraint',constraints.get(n,()))]:
            if isinstance(items,str) or not all(isinstance(x,str) and x for x in items) or len(set(items))!=len(items): raise ValueError('invalid obligation names')
            if kind=='gate' and not items: issues.append('NODE_GATES_MISSING:'+n)
            required.extend(key(kind,n,x) for x in items)
        if p is not None: required.append(key('edge',p,n))
    if not isinstance(admitted_deltas,dict) or not isinstance(realized_deltas,dict) or not all(isinstance(k,str) and k and isinstance(v,str) and v for d in (admitted_deltas,realized_deltas) for k,v in d.items()): raise ValueError('invalid delta identity')
    for d,h in admitted_deltas.items():
        if realized_deltas.get(d)!=h: issues.append('DELTA_MISSING_OR_DRIFT:'+d)
    for d in sorted(realized_deltas.keys()-admitted_deltas.keys()): issues.append('UNADMITTED_DELTA:'+d)
    required.append('fixed-point')
    result=verify(basis,required,witnesses)
    return {'status':'GLOBAL_CLOSED_RELATIVE' if not issues and result['status']=='PASS_RELATIVE' else 'OPEN','issues':issues,'required':required,'witness_result':result,'basis':basis}


@dataclass(frozen=True)
class Residual:
    id: str
    disposition: str
    evidence: tuple = ()
    actions: tuple = ()
    boundary_class: str = ''
    reopen: tuple = ()
    dependencies: tuple = ()


BOUNDARIES = frozenset({'EXTERNAL_CONTROL', 'USER_AUTHORITY', 'EVIDENCE_EXHAUSTED',
                        'HISTORICAL_EVIDENCE_EXHAUSTED', 'CONFLICT_TERMINAL'})


def verify_completion(basis, expected, residuals, witnesses, *, goal_satisfied, expected_outcomes=None):
    """Independently supplied inventory and residual witnesses; never equate a boundary with success.

    Witness IDs are 'inventory' and 'residual:' + residual ID on the same basis.
    The host owns coverage, action discovery, evidence truth and goal satisfaction.
    """
    def text(x): return type(x) is str and bool(x.strip())
    def texts(xs): return type(xs) is tuple and all(text(x) for x in xs)
    if isinstance(expected, (str, bytes)) or type(goal_satisfied) is not bool:
        raise ValueError('invalid completion frame')
    ids = tuple(expected)
    if not all(text(x) for x in ids) or len(set(ids)) != len(ids):
        raise ValueError('invalid residual inventory')
    rows = {}
    for r in residuals:
        if (type(r) is not Residual or r.id not in ids or r.id in rows
                or r.disposition not in {'RESOLVED', 'OPEN', 'BLOCKED', 'CONFLICT'}
                or not all(texts(v) for v in (r.evidence, r.actions, r.reopen, r.dependencies))
                or r.boundary_class not in BOUNDARIES | {''}):
            raise ValueError('invalid residual')
        rows[r.id] = r
    outcomes = () if expected_outcomes is None else tuple(expected_outcomes)
    if expected_outcomes is not None and (isinstance(expected_outcomes, (str, bytes))
            or not outcomes or not all(text(i) for i in outcomes) or len(set(outcomes)) != len(outcomes)):
        raise ValueError('invalid outcome inventory')
    coverage = verify(basis, ('inventory',) + tuple('residual:' + i for i in ids)
                      + tuple('outcome:' + i for i in outcomes), witnesses)
    dispositions = {}
    for i in ids:
        r = rows.get(i)
        covered = coverage['obligations']['residual:' + i] == 'PASS'
        if r is None or not covered or not r.evidence or r.actions:
            dispositions[i] = 'LIVE_OR_UNCERTIFIED'
        elif r.disposition == 'RESOLVED' and not r.boundary_class:
            dispositions[i] = 'RESOLVED'
        elif r.disposition != 'RESOLVED' and r.boundary_class in BOUNDARIES and r.reopen and r.dependencies:
            dispositions[i] = 'CERTIFIED_BOUNDARY'
        else:
            dispositions[i] = 'LIVE_OR_UNCERTIFIED'
    labels = set(dispositions.values())
    if coverage['status'] == 'CONFLICT' or any(rows[i].disposition == 'CONFLICT' for i in rows if dispositions[i] == 'LIVE_OR_UNCERTIFIED'):
        status = 'CONFLICT'
    elif coverage['status'] != 'PASS_RELATIVE' or 'LIVE_OR_UNCERTIFIED' in labels:
        status = 'OPEN'
    elif 'CERTIFIED_BOUNDARY' in labels:
        status = 'BOUNDARY_RELATIVE'
    else:
        status = 'PASS_RELATIVE' if goal_satisfied else 'OPEN'
    return {'status': status, 'goal_satisfied': goal_satisfied, 'residuals': dispositions,
            'coverage': coverage, 'basis': basis, 'records': rows}


def verify_population_change(*, before_basis, after_basis, units, before, after, protections=()):
    """Evaluate matched unit obligations on two distinct bases using native Verify.

    A population gain requires complete matched evidence and no regressions.
    Independent witness truth and inventory completeness remain host-owned.
    """
    if before_basis==after_basis or not isinstance(units,dict) or not units:
        raise ValueError('DISTINCT_BASES_AND_POPULATION_REQUIRED')
    import json
    ids=tuple(json.dumps([u,k],separators=(',',':')) for u,ks in units.items() for k in ks)
    a=verify(before_basis,ids,before); b=verify(after_basis,ids,after)
    gains=[]; regressions=[]; unresolved=[]; failures=[]
    protections=set(protections)
    if protections-set(ids): raise ValueError('UNKNOWN_PROTECTION')
    for i in ids:
        x,y=a['obligations'][i],b['obligations'][i]
        if x=='FAIL' and y=='PASS': gains.append(i)
        if x=='PASS' and y=='FAIL': regressions.append(i)
        if x not in ('PASS','FAIL') or y not in ('PASS','FAIL'): unresolved.append(i)
        if i in protections and y=='FAIL': failures.append(i)
    status='FAIL' if regressions or failures else 'OPEN' if unresolved else 'GAIN_RELATIVE' if gains else 'NO_GAIN'
    return {'status':status,'gains':gains,'regressions':regressions,'unresolved':unresolved,'protection_failures':failures,'before':a,'after':b}


def verify_grounded(goal_result, artifacts, witnesses, *, sources, producer):
    """Source-bound outcome review, distinct from formal witness aggregation."""
    from Core.semantic import check_goal_binding, verify_outcomes
    admission = check_goal_binding(goal_result, sources)
    result = verify_outcomes(admission, artifacts, witnesses, producer=producer)
    if goal_result['status'] != 'CLOSED_RELATIVE':
        result['status'] = 'OPEN'
    return result
