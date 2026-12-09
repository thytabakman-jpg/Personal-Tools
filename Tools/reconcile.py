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


@dataclass(frozen=True)
class Absent:
    """Explicit admitted absence, distinct from omitted evidence."""
    coordinate: str
    source: str
    value = None


def reconcile_revisions(expected, base, revisions):
    """Three-way, coordinate-level candidate; omission is unknown, Absent is explicit.

    Each revision is an explicit full coordinate mapping of Assertions or Absent records on an
    admitted common base. Conflicting changes remain separate; no authority to
    commit, retire sources or authenticate lineage is implied.
    """
    from collections.abc import Mapping
    if isinstance(expected, (str, bytes)) or not isinstance(base, Mapping) or not isinstance(revisions, Mapping):
        raise ValueError('invalid revision frame')
    keys = tuple(expected)
    if not keys or any(type(k) is not str or not k.strip() for k in keys) or len(set(keys)) != len(keys):
        raise ValueError('invalid coordinate inventory')
    if not revisions or any(type(r) is not str or not r.strip() for r in revisions):
        raise ValueError('invalid revision inventory')
    key_set = set(keys)
    def check(mapping):
        if not isinstance(mapping, Mapping) or set(mapping) - key_set:
            raise ValueError('invalid revision coordinates')
        for k, a in mapping.items():
            if (type(a) not in (Assertion, Absent) or a.coordinate != k
                    or type(a.source) is not str or not a.source.strip()
                    or (type(a) is Assertion and (type(a.value) is not str or not a.value.strip()))):
                raise ValueError('invalid revision assertion')
    check(base)
    for m in revisions.values(): check(m)
    state, conflicts, missing, evidence = {}, {}, {}, {}
    for k in keys:
        rows = {r: m[k] for r,m in revisions.items() if k in m}
        evidence[k] = {'base': base.get(k), 'revisions': rows}
        absent = tuple(r for r in revisions if r not in rows)
        if k not in base or absent:
            missing[k] = {'base_missing': k not in base, 'revisions': absent}
        changed = {a.value for a in rows.values() if k not in base or a.value != base[k].value}
        if len(changed) > 1: conflicts[k] = tuple(sorted(changed, key=lambda v: (v is not None, v or "")))
        elif k not in missing: state[k] = next(iter(changed)) if changed else base[k].value
    return {'status': 'CONFLICT' if conflicts else 'OPEN' if missing else 'RECONCILED_RELATIVE',
            'state': state, 'conflicts': conflicts, 'missing': missing, 'evidence': evidence}
