"""Scoped, read-only research discovery composition; no new specialist family."""
from copy import deepcopy
from dataclasses import asdict

from Tools import architect, multiobject, pedagogy, raise_the_ceiling, show_me_the_math
from ICC import icc


def run_research_discovery(*, basis, models, probes, observations=None, owner_claims=(),
                           baseline_probes=None, erasures=0, errors=0,
                           max_calls=6, max_universe=100000, max_work=2000000):
    """Analyze one declared finite research question with native specialist calls.

    models/probes follow Pedagogy's finite probe API. Observations are separately
    supplied exact readings, not hypothetical prediction rows. Owner claims
    follow Architect's OwnershipClaim fields; obligations are target, model:<id>,
    probe:<id>. No scientific authority or publication is granted by this route.
    """
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError('RESEARCH_BASIS_REQUIRED')
    models, probes = deepcopy(models), deepcopy(probes)
    if not isinstance(models, dict) or not isinstance(probes, dict):
        raise ValueError('MODEL_AND_PROBE_MAPPING_REQUIRED')
    if observations is None:
        observations = {}
    if not isinstance(observations, dict) or set(observations) - set(probes):
        raise ValueError('OBSERVATION_OUTSIDE_PROBE_INVENTORY')
    if not all(isinstance(v, str) and v.strip() for v in observations.values()):
        raise ValueError('EXACT_OBSERVATION_LABEL_REQUIRED')
    observations = deepcopy(observations)
    claims = tuple(architect.OwnershipClaim(**row) for row in owner_claims)
    obligations = ('target',) + tuple('model:'+k for k in models) + tuple('probe:'+k for k in probes)
    base = tuple(probes) if baseline_probes is None else tuple(baseline_probes)
    if len(base) != len(set(base)) or set(base) - set(probes):
        raise ValueError('INVALID_BASELINE_PROBES')
    report = {}

    def design():
        return pedagogy.review_discriminating_probes(models=models, probes=probes,
                                                       erasures=erasures, errors=errors)

    def infer():
        # Exact compatibility is a diagnostic, not fault-tolerant inference.
        result = show_me_the_math.infer_finite(tuple(models), observations,
                    lambda model, probe: probes[probe]['observations'][model], identity=lambda x: x)
        result['target_labels'] = tuple(sorted({models[k] for k in result['remaining_ids']}))
        result['interpretation'] = 'Exact observation compatibility only; corrupted readings require separate analysis.'
        return result

    def relate():
        keys = tuple(sorted(probes))
        if len(keys) < 2:
            return {'status':'NOT_APPLICABLE', 'reason':'At least three coordinates are needed for a higher-order relation.'}
        # Each model contributes one point to the relation. The first
        # coordinate is the target; the remaining coordinates are probe readings.
        coordinates = ('target',) + keys
        rows = tuple((models[m],)+tuple(probes[k]['observations'][m] for k in keys) for m in sorted(models))
        # The domain of coordinate i is the projection of this relation onto i.
        domains = tuple(tuple(sorted({row[i] for row in rows}))
                        for i, _ in enumerate(coordinates))
        result = asdict(multiobject.analyze_adaptive_projection_rank(
            domains, rows, max_universe=max_universe, max_work=max_work))
        result['coordinates'] = coordinates
        return result

    def ownership():
        return architect.audit_declared_ownership(basis=basis, obligations=obligations, claims=claims)

    def compare():
        result = report['probe_design']
        required_distance = result['required_pair_distance']
        pairs = tuple((a,b) for a,b,_ in result['pair_distances'])

        def hamming_distance(keys, a, b):
            # Count the selected coordinates on which two models disagree.
            return sum(1 for k in keys
                       if probes[k]['observations'][a] != probes[k]['observations'][b])

        def vector(keys):
            separates = all(hamming_distance(keys, a, b) >= required_distance
                            for a, b in pairs)
            total_cost = sum(probes[k]['cost'] for k in keys)
            probe_count = len(keys)
            # Maximize discrimination, negative cost, and negative probe count.
            return (int(separates), -total_cost, -probe_count)
        frame = raise_the_ceiling.ComparisonBasis(basis,basis,'probe-design',
                      'declared-models','finite-subsets','fault-budget')
        candidates = [{'id':str(i),'frame':frame,'objectives':vector(keys),
                       'protection':{'target_discrimination':True}}
                      for i,keys in enumerate(result['optimal_probe_sets'])]
        comparison = raise_the_ceiling.run_raise_the_ceiling(frame=frame, baseline=vector(base),
                      protections=('target_discrimination',), candidates=candidates,
                      continuation_admission={c['id']:True for c in candidates})
        comparison['baseline_probes'] = base
        comparison['baseline_vector'] = vector(base)
        comparison['candidate_sets'] = {str(i):k for i,k in enumerate(result['optimal_probe_sets'])}
        return comparison

    # Each operation owns its scoped acceptance contract alongside its binding.
    operations = (
        ('probe_design','Pedagogy',design,{'FEASIBLE_IN_MODEL','IMPOSSIBLE_IN_MODEL'}),
        ('exact_inference','Show Me the Math',infer,{'OPEN','EXHAUSTED','UNIQUE_RELATIVE'}),
        ('joint_relation','Multi-Object',relate,{'CLOSED_RELATIVE','NOT_APPLICABLE'}),
        ('source_ownership','Architect',ownership,{'RESOLVED_IN_DECLARATIONS'}),
        ('candidate_gain','Raise the Ceiling',compare,{'GAIN','NO_GAIN_IN_SUPPLIED_SET'}))
    caps = tuple(icc.Capability(name,'research-discovery-v1',name,fn,tool_id=family)
                 for name,family,fn,_ in operations)
    required = tuple(c.name for c in caps)
    accepted_statuses = {name: statuses for name,_,_,statuses in operations}
    def accepted(name, value):
        return value.get('status') in accepted_statuses[name]
    def propose(state, capabilities, receipts):
        attempted = {r.name for r in receipts}
        if 'probe_design' in attempted and 'probe_design' not in report:
            return ()
        # Eligible operations are the registered names minus attempted names.
        # Preserve the controller's capability order when projecting actions.
        unattempted = {c.name for c in capabilities} - attempted
        return tuple(icc.Action(c.name,{}) for c in capabilities if c.name in unattempted)
    def consume(state, receipt):
        report[receipt.name] = receipt.outcome
        if not accepted(receipt.name,receipt.outcome):
            return icc.Delta()
        return icc.Delta(proved=((receipt.name,'bounded native receipt:'+receipt.name),))
    def verify(state, receipts):
        return all(name in report and accepted(name,report[name]) for name in required)
    controller = icc.run('Evaluate the declared research model, not its scientific truth', required,
                         discover=lambda state:caps, propose=propose, consume=consume,
                         verify=verify, min_distinct_tools=5, max_calls=max_calls,
                         evidence_basis=lambda *args:basis,
                         scope_reason='Five scoped specialist operations; not full ICC collaboration')
    return {'basis':basis,'controller':controller,'reports':report,
            'scientific_validity':'OPEN','source_authentication':'OPEN',
            'scholarly_originality':'OPEN','publication_authority':'NOT_GRANTED',
            'limitations':'Host supplies model, predictions, observations and ownership declarations. No autonomous semantic discovery or proof admission.'}
