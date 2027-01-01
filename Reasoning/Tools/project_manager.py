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
    rows=tuple(work)
    def identity(value): return isinstance(value,str) and bool(value.strip())
    dependencies={}
    for w in rows:
        if (not isinstance(w,Work) or not identity(w.id) or w.id in dependencies
                or not isinstance(w.status,str) or w.status not in {'OPEN','DONE','BLOCKED'}
                or type(w.mutation) is not bool or not isinstance(w.authority,str)
                or not isinstance(w.evidence,str) or isinstance(w.dependencies,(str,bytes))):
            raise ValueError('invalid work inventory')
        try: declared=tuple(w.dependencies)
        except TypeError as exc: raise ValueError('invalid dependency inventory') from exc
        if any(not identity(d) for d in declared): raise ValueError('invalid dependency inventory')
        dependencies[w.id]=declared
    done={w.id for w in rows if w.status=='DONE' and w.evidence.strip()}
    ready=[]; blocked={}
    for w in rows:
        if w.id in done: continue
        reasons=[]
        if w.status=='DONE': reasons.append('MISSING_COMPLETION_EVIDENCE')
        if w.status=='BLOCKED': reasons.append('DECLARED_BLOCKED')
        reasons.extend('DEPENDENCY:'+d for d in dependencies[w.id] if d not in done)
        if w.mutation and not w.authority.strip(): reasons.append('AUTHORITY')
        if reasons: blocked[w.id]=tuple(reasons)
        else: ready.append(w.id)
    return {'status':'COMPLETE_RELATIVE' if rows and len(done)==len(rows) else 'OPEN','ready':tuple(ready),'blocked':blocked,'done':tuple(w.id for w in rows if w.id in done)}
