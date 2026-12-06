"""Question: bounded, evidence-grounded selection of worthwhile questions."""
from dataclasses import dataclass
from fractions import Fraction

@dataclass(frozen=True)
class Candidate:
    id: str
    text: str
    benefits: tuple
    burdens: tuple
    evidence: tuple
    blocked: bool = False

def select(candidates):
    """Four benefit and two burden coordinates in [0,1]; preserve ties."""
    rows = tuple(candidates)
    ids = set()
    ready, pending = [], []
    for c in rows:
        if (not isinstance(c, Candidate) or not isinstance(c.id,str) or not c.id.strip()
                or not isinstance(c.text,str) or not c.text.strip() or c.id in ids
                or type(c.blocked) is not bool):
            raise ValueError('invalid or duplicate question')
        ids.add(c.id)
        b, k = tuple(map(Fraction, c.benefits)), tuple(map(Fraction, c.burdens))
        if len(b) != 4 or len(k) != 2 or any(not 0 <= x <= 1 for x in b+k):
            raise ValueError('invalid benefit or burden coordinates')
        if c.blocked or not isinstance(c.evidence,(tuple,list)) or not c.evidence or not all(isinstance(e,str) and e.strip() for e in c.evidence):
            pending.append(c.id)
        else:
            ready.append((c.id,b,tuple(-x for x in k),sum(b)/(1+sum(k))))
    def dominates(a,b):
        x,y=a[1]+a[2],b[1]+b[2]
        return all(i>=j for i,j in zip(x,y)) and x!=y
    frontier=[x for x in ready if not any(dominates(y,x) for y in ready)]
    best=max((x[3] for x in frontier),default=None)
    selected=tuple(x[0] for x in frontier if x[3]==best)
    return {'status':'OPEN' if not selected else 'TIE' if len(selected)>1 else 'SELECTED_RELATIVE',
            'selected':selected,'frontier':tuple(x[0] for x in frontier),'pending':tuple(pending),'worth':best}
