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
            total_benefit, total_burden = sum(b), sum(k)
            worth = total_benefit / (1 + total_burden)
            ready.append((c.id, b, tuple(-x for x in k), worth))
    def dominates(a,b):
        x,y=a[1]+a[2],b[1]+b[2]
        return all(i>=j for i,j in zip(x,y)) and x!=y
    frontier=[x for x in ready if not any(dominates(y,x) for y in ready)]
    best_worth = max((x[3] for x in frontier), default=None)
    selected = tuple(x[0] for x in frontier if x[3] == best_worth)
    return {'status':'OPEN' if not selected else 'TIE' if len(selected)>1 else 'SELECTED_RELATIVE',
            'selected':selected,'frontier':tuple(x[0] for x in frontier),'pending':tuple(pending),'worth':best_worth}


DECISION_COORDINATES = ('policy', 'admissibility', 'representation', 'reachable_work', 'completion', 'protected_result')


def decision_footprint(*, basis, alternatives, complete=False):
    """Compare host-declared admissible resolutions on one frozen decision basis.

    alternatives maps resolution IDs to coordinate mappings of (value, evidence)
    nonblank strings; absent coordinates mean unknown, never invariant.
    complete is a host declaration about the alternative universe, not a proof.
    """
    def text(x): return type(x) is str and bool(x.strip())
    if not text(basis) or type(complete) is not bool or not isinstance(alternatives, dict) or not alternatives:
        raise ValueError('INVALID_DECISION_FRAME')
    for key, row in alternatives.items():
        if not text(key) or not isinstance(row, dict) or set(row) - set(DECISION_COORDINATES):
            raise ValueError('INVALID_RESOLUTION')
        if any(type(v) not in (tuple, list) or len(v) != 2 or not all(text(x) for x in v) for v in row.values()):
            raise ValueError('INVALID_PREDICTION_WITNESS')
    report = {}
    for coordinate in DECISION_COORDINATES:
        known = {k: tuple(row[coordinate]) for k, row in alternatives.items() if coordinate in row}
        unknown = tuple(k for k in alternatives if k not in known)
        first = next(iter(known), None)
        other = next((k for k in known if known[k][0] != known[first][0]), None)
        status = ('DIFFERS_IN_MODEL' if other is not None else
                  'INVARIANT_IN_MODEL' if complete and not unknown else 'OPEN')
        report[coordinate] = {'status': status, 'witness_pair': (first, other) if other is not None else (),
                              'known': known, 'unknown': unknown}
    footprint = tuple(k for k, r in report.items() if r['status'] == 'DIFFERS_IN_MODEL')
    unresolved = tuple(k for k, r in report.items() if r['status'] == 'OPEN')
    return {'basis': basis, 'status': 'MATERIAL_IN_MODEL' if footprint else 'OPEN' if unresolved else 'INVARIANT_IN_MODEL',
            'footprint': footprint, 'unresolved': unresolved, 'coordinates': report,
            'complete_declared': complete, 'limitation': 'Predictions, admissibility and universe coverage are host-supplied; no semantic or causal proof.'}
