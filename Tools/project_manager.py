"""Project Manager: observer-only work frontier on a declared dependency graph."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Work:
    id: str
    dependencies: tuple=()
    status: str='OPEN'
    mutation: bool=False
    authority: str=''
    evidence: str=''

def frontier(work):
    rows=tuple(work); index={w.id:w for w in rows}
    if len(index)!=len(rows) or any(not w.id or w.status not in {'OPEN','DONE','BLOCKED'} for w in rows): raise ValueError('invalid work inventory')
    done={w.id for w in rows if w.status=='DONE' and w.evidence.strip()}
    ready=[]; blocked={}
    for w in rows:
        if w.id in done: continue
        reasons=[]
        if w.status=='DONE': reasons.append('MISSING_COMPLETION_EVIDENCE')
        if w.status=='BLOCKED': reasons.append('DECLARED_BLOCKED')
        reasons.extend('DEPENDENCY:'+d for d in w.dependencies if d not in done)
        if w.mutation and not w.authority.strip(): reasons.append('AUTHORITY')
        if reasons: blocked[w.id]=tuple(reasons)
        else: ready.append(w.id)
    return {'status':'COMPLETE_RELATIVE' if rows and len(done)==len(rows) else 'OPEN','ready':tuple(ready),'blocked':blocked,'done':tuple(w.id for w in rows if w.id in done)}
