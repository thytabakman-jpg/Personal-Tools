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
