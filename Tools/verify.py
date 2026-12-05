"""Verify: claim-relative aggregation of independent obligation witnesses."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Witness:
    obligation: str
    basis: str
    source: str
    status: str

def verify(basis, required, witnesses):
    ids=tuple(required)
    if not basis.strip() or not ids or len(set(ids))!=len(ids): raise ValueError('invalid claim basis')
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
    for n,p in parents.items():
        if p is not None and p not in parents: issues.append('MISSING_PARENT:'+n)
        seen=set(); a=n
        while a is not None and a in parents:
            if a in seen: issues.append('HIERARCHY_CYCLE:'+n); break
            seen.add(a); a=parents[a]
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
