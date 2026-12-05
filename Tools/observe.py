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
