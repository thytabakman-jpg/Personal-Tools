# Governing specification: Documentation/Tool Specifications/Root Cause Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Docstring
# 2. Imports and dependencies: Standard library Mapping
# 3. Constants and configuration: Explicit diagnostic frame
# 4. Types and data structures: Hypothesis, observation mappings and ContrastWitness
# 5. Input admission and normalization: Frame and verdict validation
# 6. Mathematical primitives: Prediction comparison
# 7. Derived operations and algorithms: Survivor and root candidate calculation
# 8. Execution and orchestration: run_root_cause
# 9. Result construction and validation: Result dictionary and evidence dispositions
# 10. Public interfaces: ContrastWitness and run_root_cause

"""Bounded evidence-relative root discrimination; not autonomous causal inference."""
from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class ContrastWitness:
    """A supplied experimental claim, not an attestation that it was executed."""

    frame: tuple[str, str, str, str]
    hypothesis: str
    rival: str
    observation: str
    observed: object
    rival_prediction: object
    role: str
    evidence: str
    licensed: bool | None = None

def _tristate(value):
    if value is not None and type(value) is not bool:
        raise ValueError("TRISTATE_VERDICT_REQUIRED")
    return value


def _contrast_results(frame, observations, predictions_by_id, witnesses):
    matched, audit = set(), []
    for w in witnesses:
        if (type(w) is not ContrastWitness or type(w.frame) is not tuple or len(w.frame) != 4
                or any(type(x) is not str or not x.strip() for x in (
                    *w.frame, w.hypothesis, w.rival, w.observation, w.evidence, w.role))
                or w.role not in {"ATTRIBUTION", "COMPENSATION", "OBSERVATION_ONLY"}):
            raise ValueError("INVALID_CONTRAST_WITNESS")
        licensed = _tristate(w.licensed)
        h, r, k = w.hypothesis, w.rival, w.observation
        if w.frame != frame:
            disposition = "FRAME_DRIFT"
        elif h == r or h not in predictions_by_id or r not in predictions_by_id:
            disposition = "CONTRAST_OUTSIDE_HYPOTHESES"
        elif w.role != "ATTRIBUTION":
            disposition = "NONATTRIBUTION_EVIDENCE"
        elif licensed is not True:
            disposition = "UNLICENSED" if licensed is False else "LICENSE_OPEN"
        elif k not in observations or k not in predictions_by_id[h] or k not in predictions_by_id[r]:
            disposition = "MISSING_CONTRAST_PREDICTION_OR_OBSERVATION"
        else:
            actual, predicted, alternative = observations[k], predictions_by_id[h][k], predictions_by_id[r][k]
            if w.observed != actual or w.rival_prediction != alternative:
                disposition = "WITNESS_VALUES_DRIFTED"
            elif predicted != actual or alternative == actual:
                disposition = "DOES_NOT_DISCRIMINATE"
            else:
                disposition = "MATCHED_DECLARED_CONTRAST"
                matched.add((h,r))
        audit.append((w,disposition))
    return matched, tuple(audit)

def run_root_cause(*, failure, contrast, recurrence, root_criterion,
                   observations, hypotheses, coverage=None, contrast_witnesses=None):
    """Evaluate finite hypotheses, optionally requiring witnessed rival contrasts.

    Omit contrast_witnesses for the original host-verdict path. Supplying it
    (even empty) requires a licensed, matching attribution contrast against
    every other declared hypothesis. Global causal assurance stays open.
    """
    frame = (failure,contrast,recurrence,root_criterion)
    if any(not isinstance(x,str) or not x.strip() for x in
           frame):
        raise ValueError("EXPLICIT_DIAGNOSTIC_FRAME_REQUIRED")
    if not isinstance(observations, Mapping) or not observations:
        raise ValueError("ADMITTED_OBSERVATIONS_REQUIRED")
    observations = dict(observations)
    _tristate(coverage)
    predictions_by_id = {}
    surviving, qualified, rejected, unresolved, excluded = [], [], {}, {}, {}
    seen = set()
    for h in hypotheses:
        key = h["id"]
        if not isinstance(key,str) or not key.strip() or key in seen:
            raise ValueError("UNIQUE_HYPOTHESIS_ID_REQUIRED")
        seen.add(key)
        predictions = h.get("predictions", {})
        if not isinstance(predictions,Mapping):
            raise ValueError("PREDICTION_MAPPING_REQUIRED")
        predictions = dict(predictions)
        predictions_by_id[key] = predictions
        causal = _tristate(h.get("causal"))
        root = _tristate(h.get("root"))
        mismatch = tuple(k for k,v in observations.items()
                         if k in predictions and predictions[k] != v)
        if mismatch:
            rejected[key] = mismatch
            continue
        surviving.append(key)
        missing = tuple(k for k in observations if k not in predictions)
        if causal is False or root is False:
            excluded[key] = "CAUSAL_OR_ROOT_CRITERION_FAILED"
        elif missing or causal is not True or root is not True:
            unresolved[key] = {"missing_predictions": missing, "causal":causal, "root":root}
        else:
            qualified.append(key)
    audit = ()
    if contrast_witnesses is not None:
        matched, audit = _contrast_results(frame,observations,predictions_by_id,contrast_witnesses)
        witnessed = []
        for key in qualified:
            rivals = tuple(other for other in predictions_by_id if other != key)
            missing = tuple(other for other in rivals if (key,other) not in matched)
            if missing or not rivals:
                unresolved[key] = {"missing_licensed_contrasts": missing,
                                   "no_declared_rival": not rivals}
            else:
                witnessed.append(key)
        qualified = witnessed
    if len(qualified)>1:
        status = "PLURAL"
    elif len(qualified)==1 and len(surviving)==1 and coverage is True:
        status = "UNIQUE_ROOT_IN_FRAME"
    elif not surviving and coverage is True:
        status = "NO_SUPPORTED_ROOT_IN_FRAME"
    else:
        status = "OPEN"
    return {"status":status, "surviving":tuple(surviving),
            "qualified_roots":tuple(qualified), "contradicted":rejected,
            "excluded_from_roots":excluded, "unresolved":unresolved,
            "hypothesis_coverage":coverage,
            "contrast_basis":"HOST_VERDICTS_ONLY" if contrast_witnesses is None else "DECLARED_RIVAL_CONTRASTS",
            "contrast_witnesses":audit, "causal_assurance":"OPEN"}


def map_mechanism_exposure(*, basis, population, mechanisms, observations):
    """Map declared possible mechanism exposure; correlation is not causal attribution."""
    if not isinstance(basis,str) or not basis.strip():
        raise ValueError('BASIS_REQUIRED')
    ids = tuple(population)
    if not ids or len(set(ids)) != len(ids) or set(mechanisms)-set(ids) or set(observations)-set(ids):
        raise ValueError('INVALID_POPULATION')
    result = {}
    for unit in ids:
        candidates = tuple(mechanisms.get(unit, ()))
        if isinstance(mechanisms.get(unit),str) or len(set(candidates))!=len(candidates) or any(not isinstance(k,str) or not k.strip() for k in candidates):
            raise ValueError('INVALID_MECHANISMS')
        row = observations.get(unit)
        if row is not None and (not isinstance(row,dict) or row.get('state') not in ('opportunity','no_opportunity','open') or not isinstance(row.get('basis'),str)):
            raise ValueError('INVALID_OBSERVATION')
        state = row['state'] if row and row['basis']==basis else 'open'
        for key in candidates:
            result.setdefault(key, {'opportunity':[], 'no_opportunity':[], 'open':[]})[state].append(unit)
    return {'basis':basis,'mechanisms':result,'unmapped':tuple(u for u in ids if not mechanisms.get(u)), 'causality':'OPEN'}


def _ids(values, *, empty=False):
    if isinstance(values, (str, bytes)):
        raise ValueError('IDENTITY_INVENTORY_REQUIRED')
    ids = tuple(values)
    if ((not empty and not ids) or any(type(x) is not str or not x.strip() for x in ids)
            or len(set(ids)) != len(ids)):
        raise ValueError('INVALID_IDENTITY_INVENTORY')
    return ids


def _basis(value):
    if type(value) is not str or not value.strip():
        raise ValueError('BASIS_REQUIRED')
    return value


def audit_rival_discrimination(*, basis, probes, predictions):
    """Identify potential discriminating observations, not executed experiments.

    Missing predictions cannot discriminate. Predictions are supplied, not inferred.
    """
    from itertools import combinations
    _basis(basis)
    probes = _ids(probes)
    if not isinstance(predictions, Mapping):
        raise ValueError('PREDICTION_MAPPING_REQUIRED')
    ids = _ids(predictions)
    if any(not isinstance(row, Mapping) or set(row) - set(probes) for row in predictions.values()):
        raise ValueError('INVALID_PROBE_PREDICTIONS')
    pairs, by_probe = {}, {k: [] for k in probes}
    for a, b in combinations(ids, 2):
        left, right = predictions[a], predictions[b]
        unknown = tuple(k for k in probes if k not in left or k not in right)
        different = tuple(k for k in probes if k in left and k in right and left[k] != right[k])
        same = tuple(k for k in probes if k in left and k in right and left[k] == right[k])
        pairs[(a,b)] = {'different':different, 'same':same, 'unknown':unknown}
        for k in different:
            by_probe[k].append((a,b))
    return {'basis':basis, 'pairs':pairs, 'probe_pairs':{k:tuple(v) for k,v in by_probe.items()},
            'undiscriminated':tuple(p for p,v in pairs.items() if not v['different']),
            'status':'COVERED_IN_PREDICTIONS' if pairs and all(v['different'] for v in pairs.values()) else 'OPEN',
            'causal_assurance':'OPEN'}


def audit_recurrence(*, basis, cases, observations):
    """Preserve recurrence, counterexamples and missing/stale observations by case."""
    _basis(basis)
    cases = _ids(cases)
    if not isinstance(observations, Mapping) or set(observations) - set(cases):
        raise ValueError('INVALID_CASE_OBSERVATIONS')
    groups = {k:[] for k in ('recurred','not_recurred','unknown','missing','stale','unlicensed')}
    for case in cases:
        if case not in observations:
            groups['missing'].append(case); continue
        row = observations[case]
        if not isinstance(row, Mapping):
            raise ValueError('INVALID_CASE_OBSERVATION')
        _basis(row.get('basis')); _basis(row.get('evidence'))
        outcome = _tristate(row.get('failure')); admitted = _tristate(row.get('admitted'))
        category = ('stale' if row['basis'] != basis else 'unlicensed' if admitted is not True
                    else 'unknown' if outcome is None else 'recurred' if outcome else 'not_recurred')
        groups[category].append(case)
    return {'basis':basis, **{k:tuple(v) for k,v in groups.items()},
            'status':'OPEN' if any(groups[k] for k in ('unknown','missing','stale','unlicensed')) else 'CLASSIFIED_RELATIVE',
            'causal_assurance':'OPEN'}


def audit_interventions(*, basis, mechanism, trials, observations):
    """Separate observed removal/recurrence, compensation and attribution eligibility.

    A matched declared trial is a candidate witness, never causal certification.
    """
    _basis(basis); _basis(mechanism)
    trials = _ids(trials)
    if not isinstance(observations, Mapping) or set(observations) - set(trials):
        raise ValueError('INVALID_TRIAL_OBSERVATIONS')
    results = {}
    for trial in trials:
        if trial not in observations:
            results[trial] = 'MISSING'; continue
        row = observations[trial]
        if not isinstance(row, Mapping):
            raise ValueError('INVALID_TRIAL')
        for k in ('basis','evidence','mechanism'):
            _basis(row.get(k))
        role = row.get('role')
        if role not in ('REMOVAL','COMPENSATION','OBSERVATION_ONLY'):
            raise ValueError('INVALID_INTERVENTION_ROLE')
        before, after, comparable, licensed, isolated = (_tristate(row.get(k)) for k in ('before_failure','after_failure','comparable','licensed','isolated'))
        if row['basis'] != basis or row['mechanism'] != mechanism:
            state = 'FRAME_DRIFT'
        elif licensed is not True or comparable is not True or before is not True or after is None:
            state = 'OPEN'
        elif role == 'OBSERVATION_ONLY':
            state = 'OBSERVATION_ONLY'
        elif after:
            state = 'FAILURE_PERSISTED'
        elif role == 'COMPENSATION':
            state = 'COMPENSATION_ONLY'
        elif isolated is not True:
            state = 'RELIEF_WITH_UNRESOLVED_ATTRIBUTION'
        else:
            state = 'DECLARED_REMOVAL_WITNESS'
        results[trial] = state
    return {'basis':basis,'mechanism':mechanism,'trials':results,'causal_assurance':'OPEN'}


def audit_mechanism_sets(*, basis, mechanisms, configurations):
    """Classify minimal failing configurations in an admitted finite truth table.

    Absence of a smaller observed failure is not proof of minimality. Full
    minimality requires every proper subset to have a matched nonfailure witness.
    No monotonicity, untested configuration, or causal conclusion is assumed.
    """
    _basis(basis)
    ids = _ids(mechanisms)
    universe = set(ids)
    states, excluded = {}, []
    for row in configurations:
        if not isinstance(row, Mapping):
            raise ValueError('INVALID_CONFIGURATION')
        active = frozenset(_ids(row.get('active',()),empty=True))
        if not active <= universe:
            raise ValueError('UNKNOWN_MECHANISM')
        _basis(row.get('basis')); _basis(row.get('evidence'))
        result = _tristate(row.get('failure')); admitted = _tristate(row.get('admitted'))
        if row['basis'] != basis or admitted is not True or result is None:
            excluded.append(tuple(sorted(active))); continue
        states.setdefault(active,set()).add(result)
    failing = tuple(k for k,v in states.items() if v == {True})
    passing = tuple(k for k,v in states.items() if v == {False})
    conflicts = tuple(k for k,v in states.items() if len(v)>1)
    minimal = []
    for active in failing:
        smaller_failures = tuple(tuple(sorted(k)) for k in failing if k < active)
        known_passes = sum(k < active for k in passing)
        proper_subset_count = 2 ** len(active) - 1
        state = ('NOT_MINIMAL' if smaller_failures else 'MINIMAL_IN_TABLE' if known_passes == proper_subset_count else 'OPEN')
        minimal.append({'active':tuple(sorted(active)), 'status':state, 'smaller_failures':smaller_failures,
                        'known_nonfailing_subsets':known_passes,'proper_subsets':proper_subset_count})
    return {'basis':basis,'failing_sets':tuple(minimal),'conflicts':tuple(tuple(sorted(k)) for k in conflicts),
            'excluded':tuple(excluded),'status':'CONFLICT' if conflicts else 'CLASSIFIED_RELATIVE' if len(states)==2 ** len(ids) else 'OPEN',
            'causal_assurance':'OPEN'}
