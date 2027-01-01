"""Solve: separate proposed problem effects from independently evidenced effects."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Candidate:
    id: str
    effects: frozenset
    preserves: frozenset
    cost: int

@dataclass(frozen=True)
class Receipt:
    candidate: str
    source: str
    effects: frozenset
    preserves: frozenset
    violations: frozenset
    verified: bool

def solve(required, protected, candidates, receipts=()):
    if isinstance(required,(str,bytes)) or isinstance(protected,(str,bytes)):
        raise ValueError('invalid solution frame')
    required,protected=frozenset(required),frozenset(protected)
    if any(not isinstance(x,str) or not x.strip() for x in required|protected):
        raise ValueError('invalid solution frame')
    def labels(values):
        return isinstance(values,(set,frozenset)) and all(isinstance(v,str) and v.strip() for v in values)
    rows=tuple(candidates)
    if (not required or any(not isinstance(c,Candidate) or not isinstance(c.id,str) or not c.id.strip()
            or type(c.cost) is not int or c.cost<0 or not labels(c.effects) or not labels(c.preserves) for c in rows)):
        raise ValueError('invalid solution frame')
    ids={c.id for c in rows}
    if len(ids)!=len(rows):
        raise ValueError('invalid solution frame')
    evidence={i:[] for i in ids}
    for r in receipts:
        if (not isinstance(r,Receipt) or not isinstance(r.candidate,str) or r.candidate not in ids
                or not isinstance(r.source,str) or not r.source.strip() or type(r.verified) is not bool
                or not all(labels(v) for v in (r.effects,r.preserves,r.violations))):
            raise ValueError('invalid receipt')
        evidence[r.candidate].append(r)
    verified=[]; pending=[]; rejected=[]
    for c in rows:
        rs=evidence[c.id]
        if any(r.verified is True and r.violations for r in rs): rejected.append(c.id)
        elif any(r.verified is True and required<=r.effects and protected<=r.preserves for r in rs): verified.append(c)
        elif required<=c.effects and protected<=c.preserves: pending.append(c.id)
        else: rejected.append(c.id)
    minimum_verified_cost = min((c.cost for c in verified), default=None)
    selected = tuple(c.id for c in verified if c.cost == minimum_verified_cost)
    return {'status':'VERIFIED_RELATIVE' if selected else 'OPEN','selected':selected,'verified':tuple(c.id for c in verified),'pending':tuple(pending),'rejected':tuple(rejected)}
