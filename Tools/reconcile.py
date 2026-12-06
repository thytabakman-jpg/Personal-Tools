"""Reconcile: preserve conflicts between admitted attributed state assertions."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Assertion:
    coordinate: str
    value: str
    source: str

def reconcile(expected, prior, incoming):
    if isinstance(expected,(str,bytes)):
        raise ValueError('invalid coordinate inventory')
    keys=tuple(expected)
    if not keys or any(not isinstance(k,str) or not k.strip() for k in keys) or len(set(keys))!=len(keys): raise ValueError('invalid coordinate inventory')
    rows={k:[] for k in keys}
    for a in tuple(prior)+tuple(incoming):
        if not isinstance(a,Assertion) or not isinstance(a.coordinate,str) or a.coordinate not in rows or not all(isinstance(v,str) and v.strip() for v in (a.value,a.source)): raise ValueError('invalid assertion')
        rows[a.coordinate].append(a)
    state={}; conflicts={}; missing=[]
    for k,rs in rows.items():
        values=tuple(dict.fromkeys(a.value for a in rs))
        if not values: missing.append(k)
        elif len(values)==1: state[k]=values[0]
        else: conflicts[k]=values
    return {'status':'CONFLICT' if conflicts else 'OPEN' if missing else 'RECONCILED_RELATIVE','state':state,'conflicts':conflicts,'missing':tuple(missing),'evidence':{k:tuple(v) for k,v in rows.items()}}
