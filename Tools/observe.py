"""Observe: capture attributed observations before optional reconciliation."""
from copy import deepcopy

def observe(target, observers, reconcile=None):
    """Trusted callbacks receive independent copies, not the original target."""
    rows=tuple(observers)
    ids=[i for i,_ in rows]
    if len(set(ids))!=len(ids) or any(not isinstance(i,str) or not i.strip() or not callable(f) for i,f in rows):
        raise ValueError('invalid observer inventory')
    captured,errors={},{}
    frozen=deepcopy(target)
    for i,f in rows:
        try:
            captured[i]=deepcopy(f(deepcopy(frozen)))
        except Exception as exc:
            errors[i]=type(exc).__name__
    combined=None
    if rows and not errors and reconcile is not None:
        try:
            combined=deepcopy(reconcile(deepcopy(captured)))
        except Exception as exc:
            errors['reconciliation']=type(exc).__name__
    return {'status':'OPEN' if not rows or errors else 'CAPTURED_RELATIVE',
            'observations':captured,'errors':errors,'reconciled':combined,
            'independence':'COPY_ISOLATION_ONLY'}


def select_coverage_sample(candidates, limit, *, exact_budget=0):
    """Select admitted observation IDs by finite feature coverage, not truth.

    Preserve the shared alphabetical/greedy rule by default. If explicitly
    authorized by a positive exact_budget, enumerate feasible subsets when
    their count fits the budget and replace the default only on strict gain.
    The caller owns feature extraction, identity, evidence admission and validity.
    """
    from collections.abc import Mapping
    if (type(limit) is not int or limit < 0 or not isinstance(candidates, Mapping)
            or type(exact_budget) is not int or exact_budget < 0):
        raise ValueError('invalid sample frame')
    sets = {}
    postings = {}
    for identity, features in candidates.items():
        if type(identity) is not str or not identity or isinstance(features, (str, bytes)):
            raise ValueError('invalid candidate identity or features')
        features = tuple(features)
        if any(type(x) is not str or not x for x in features):
            raise ValueError('invalid feature identity')
        sets[identity] = set(features)
        for x in sets[identity]:
            postings.setdefault(x, []).append(identity)
    ids = sorted(sets)
    limit = min(limit, len(ids))
    baseline = ids[:limit]
    if not limit or limit == len(ids):
        return baseline
    baseline_covered = set().union(*(sets[i] for i in baseline))
    gains = {i: len(sets[i]) for i in ids}
    covered, chosen = set(), set()
    for _ in range(limit):
        best = min((i for i in ids if i not in chosen), key=lambda i: (-gains[i], i))
        chosen.add(best)
        for x in sets[best] - covered:
            covered.add(x)
            for i in postings[x]:
                gains[i] -= 1
    selected = sorted(chosen) if len(covered) > len(baseline_covered) else baseline
    best = max(len(covered), len(baseline_covered))
    if exact_budget:
        from math import comb
        from itertools import combinations
        if comb(len(ids), limit) <= exact_budget:
            for sample in combinations(ids, limit):
                score = len(set().union(*(sets[i] for i in sample)))
                if score > best:
                    selected, best = list(sample), score
    return selected
