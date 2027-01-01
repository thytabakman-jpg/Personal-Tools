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
    # Marginal gain of candidate i is |S_i \ covered|. Reverse postings maintain it.
    marginal_gain = {i: len(sets[i]) for i in ids}
    covered, chosen = set(), set()
    for _ in range(limit):
        best = min((i for i in ids if i not in chosen), key=lambda i: (-marginal_gain[i], i))
        chosen.add(best)
        for x in sets[best] - covered:
            covered.add(x)
            for i in postings[x]:
                marginal_gain[i] -= 1
    greedy_coverage, baseline_coverage = len(covered), len(baseline_covered)
    selected = sorted(chosen) if greedy_coverage > baseline_coverage else baseline
    best_coverage = max(greedy_coverage, baseline_coverage)
    if exact_budget:
        from math import comb
        from itertools import combinations
        if comb(len(ids), limit) <= exact_budget:
            for sample in combinations(ids, limit):
                coverage = len(set().union(*(sets[i] for i in sample)))
                if coverage > best_coverage:
                    selected, best_coverage = list(sample), coverage
    return selected


def observe_execution(target, observers, *, basis, workload, environment, require_scope=False):
    """Scope host-supplied observations to a matched workload and evidence basis.

    Each callback returns a mapping with receipt_id, outcome and optional
    measurements. This captures evidence, not proof of its authenticity.
    Duplicate receipts are kept visible but cannot count twice.
    """
    from collections.abc import Mapping
    if any(type(x) is not str or not x.strip() for x in (basis, workload, environment)):
        raise ValueError('execution observation scope required')
    if type(require_scope) is not bool:
        raise ValueError("boolean scope policy required")
    r = observe(target, observers)
    seen, duplicates, invalid, conflicts = {}, [], [], set()
    for key, value in r['observations'].items():
        if (not isinstance(value, Mapping) or type(value.get('receipt_id')) is not str
                or not value['receipt_id'].strip() or value.get('outcome') not in ('PASS','FAIL','OPEN','BLOCKED')
                or any((require_scope or k in value) and value.get(k) != v for k,v in (('basis',basis),('workload',workload),('environment',environment)))):
            invalid.append(key); continue
        rid = value['receipt_id']
        if rid in seen:
            duplicates.append(key)
            if seen[rid] != value['outcome']: conflicts.add(rid)
        else: seen[rid] = value['outcome']
    return {**r, 'status':'OPEN' if invalid or duplicates else r['status'],
            'scope': (basis, workload, environment), 'invalid':tuple(invalid),
            'duplicate_receipts':tuple(duplicates), 'conflicting_receipts':tuple(sorted(conflicts)),
            'unique_receipt_count':len(seen)}
