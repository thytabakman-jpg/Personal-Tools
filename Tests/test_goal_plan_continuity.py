import unittest
from dataclasses import replace
from Core.semantic import Source, Span, Claim, Review, Gap, source_basis, verify_outcomes, OutcomeWitness
from Tools.goal import recover_goal_task, recover_goal_grounded
from Tools.plan import (Gate, Criterion, CriterionValue, PlanCandidate, CapabilityClaim,
                        CapabilityKnowledgeSnapshot, EvidenceRecord, AvailabilitySnapshot,
                        RouteAvailability, WorkUnit, RouteAssignment, PlanRequest, FinalPlan,
                        WorkPackage, DependencyAudit, DependencyReview, run_plan_grounded)


class OperationalContinuityTests(unittest.TestCase):
    def setUp(self):
        self.sources = (Source('current', 'Publish changes. No paid execution. Reduce manual work.', coverage='COMPLETE'),
                        Source('prior', 'Release aligned. Existing worker supports publishing. Prefer existing infrastructure.', coverage='COMPLETE'))

    def review(self, sources, reviewer):
        data = {s.id: s for s in sources}
        specs = [('publish', 'OUTCOME', 'current', 'Publish changes.'),
                 ('burden', 'OUTCOME', 'current', 'Reduce manual work.'),
                 ('cost', 'CONSTRAINT', 'current', 'No paid execution.'),
                 ('aligned', 'STATE', 'prior', 'Release aligned.'),
                 ('worker', 'RESOURCE', 'prior', 'Existing worker supports publishing.'),
                 ('reuse', 'PREFERENCE', 'prior', 'Prefer existing infrastructure.')]
        claims = []
        for key, role, source, quote in specs:
            if source in data and data[source].text is not None:
                start = data[source].text.index(quote)
                claims.append(Claim(key, role, quote, (Span(source, start, start+len(quote), quote),)))
        return Review(reviewer, source_basis(sources), ('project', 'Publish changes', 'existing application', 'reduced manual work'),
                      tuple(claims), reviewed_sources=tuple(data))

    def goal(self):
        return recover_goal_grounded(self.sources, (self.review(self.sources, 'a'), self.review(self.sources, 'b')))

    def request(self, goal, *, assigned=True, contextual=True):
        basis = goal['admission']['basis']
        claim = CapabilityClaim('worker-claim', 'COMPUTER', 'existing-worker', ('publish',),
                                'VERIFIED_RELATIVE', ('e1',), ('release',), ('desktop',))
        evidence = EvidenceRecord('e1', 'worker-claim', 'REPRESENTATIVE_WORKLOAD_TEST', 'receipt', 'state', 'release', 'desktop', 'PASS')
        knowledge = CapabilityKnowledgeSnapshot('1', 'commit', (claim,), (evidence,))
        availability = AvailabilitySnapshot('v1', 'state', (RouteAvailability('existing-worker', 'AVAILABLE', True, (), (), ('av',), 'state'),))
        actions = {'context:aligned': 'REUSE_COMPLETED', 'context:worker': 'REUSE', 'context:reuse': 'HONOUR'}
        gates = tuple(Gate(key, 'PASS', (basis,), 'Reviewed source and existing route', actions.get(key, '')) for key in
                      ('outcome:publish', 'outcome:burden', 'constraint:cost', 'context:aligned', 'context:worker', 'context:reuse'))
        if not contextual:
            gates = gates[:2]
        candidate = PlanCandidate('p', 'frame', gates, (CriterionValue('effort', 'PASS', 1, ('e',)),))
        final = FinalPlan('p', 'publish with existing worker', ('publish', 'burden'), (WorkPackage('publish'),),
                          ('operator',), ('existing-worker',), ('published',), ('observed changes',), ('failure',), ('rollback',),
                          'frame', ('verify',), dependency_audit=DependencyAudit('p', 'frame', (
                              DependencyReview('publish', ('review',), coverage='COMPLETE_RELATIVE'),)))
        return PlanRequest(basis, ('publish', 'burden'), 'authorized', 'frame', (candidate,), (Criterion('effort', 'MIN'),),
                           (WorkUnit('p', 'publish', 'publish', 'release', 'desktop', 'state'),),
                           (RouteAssignment('p', 'publish', 'existing-worker'),) if assigned else (), knowledge, availability,
                           candidate_generation_status='COMPLETE_RELATIVE', candidate_generation_evidence=('generation',),
                           information_inventory_status='COMPLETE_RELATIVE', information_inventory_evidence=('inventory',), final_plan=final)

    def test_context_before_both_reviews(self):
        result = recover_goal_task(self.sources[:1], primary_review=lambda s: self.review(s, 'a'),
                                   independent_review=lambda s: self.review(s, 'b'), context_provider=lambda s: self.sources[1:])
        self.assertEqual(result['status'], 'CLOSED_RELATIVE')
        self.assertEqual(result['sources'], self.sources)
        self.assertEqual(result['admission']['claims']['worker'][0], 'RESOURCE')

    def test_context_cannot_overwrite_current_source(self):
        with self.assertRaisesRegex(ValueError, 'CONTEXT_SOURCE_CONFLICT'):
            recover_goal_task(self.sources, primary_review=lambda s: self.review(s, 'a'),
                              independent_review=lambda s: self.review(s, 'b'),
                              context_provider=lambda s: (replace(s[0], text='changed'),))

    def test_retrieval_cannot_rewrite_complete_source(self):
        def review(s, reviewer):
            return replace(self.review(s, reviewer), gaps=(Gap('gap', 'prior', 'recover context', 'RECOVER'),))
        with self.assertRaisesRegex(ValueError, 'RETRIEVAL_CHANGED_COMPLETE_SOURCE'):
            recover_goal_task(self.sources, primary_review=lambda s: review(s, 'a'), independent_review=lambda s: review(s, 'b'),
                              retrieve=lambda s, g: (replace(s[0], text='changed'), s[1]))

    def test_missing_context_and_constraint_cannot_select(self):
        goal = self.goal()
        r = run_plan_grounded(goal, self.request(goal, contextual=False), sources=self.sources)
        self.assertEqual(r['status'], 'OPEN')
        self.assertIn('constraint:cost:OPEN', r['plan'].frontier.assessments[0].reasons)
        self.assertIn('context:worker:OPEN', r['plan'].frontier.assessments[0].reasons)

    def test_stale_positive_disposition_cannot_select(self):
        goal = self.goal(); request = self.request(goal)
        candidate = request.candidates[0]
        gates = tuple(replace(g, evidence_ids=('old',)) if g.gate_id == 'context:worker' else g for g in candidate.gates)
        r = run_plan_grounded(goal, replace(request, candidates=(replace(candidate, gates=gates),)), sources=self.sources)
        self.assertEqual(r['status'], 'OPEN')

    def test_unassigned_existing_route_is_discovered_not_dispatched(self):
        goal = self.goal()
        r = run_plan_grounded(goal, self.request(goal, assigned=False), sources=self.sources)
        self.assertEqual((r['status'], r['next_action']), ('OPEN', 'REPLAN'))
        self.assertEqual([(f.route_id, f.status) for f in r['existing_route_options']], [('existing-worker', 'PASS')])
        self.assertEqual(r['plan'].phases, ())

    def test_unavailable_existing_route_not_certified(self):
        goal = self.goal(); request = self.request(goal, assigned=False)
        availability = replace(request.availability, routes=(replace(request.availability.routes[0], status='UNAVAILABLE'),))
        r = run_plan_grounded(goal, replace(request, availability=availability), sources=self.sources)
        self.assertEqual(r['existing_route_options'][0].status, 'FAIL')
        self.assertIsNone(r['next_action'])

    def test_reviewed_existing_route_can_select(self):
        goal = self.goal()
        self.assertEqual(run_plan_grounded(goal, self.request(goal), sources=self.sources)['status'], 'PLAN_SELECTED_RELATIVE')

    def test_context_not_an_outcome_obligation(self):
        goal = self.goal(); artifact = Source('artifact', 'Observed result', coverage='COMPLETE')
        spans = (Span('artifact', 0, len(artifact.text), artifact.text),)
        witnesses = tuple(OutcomeWitness(k, goal['admission']['basis'], 'reviewer', 'PASS', spans, source_basis((artifact,)))
                          for k in ('publish', 'burden', 'cost'))
        r = verify_outcomes(goal['admission'], (artifact,), witnesses, producer='builder')
        self.assertEqual(r['status'], 'PASS_RELATIVE')
        self.assertEqual(set(r['states']), {'publish', 'burden', 'cost'})

    def test_missing_resource_disposition_reopens_even_with_positive_flag(self):
        goal = self.goal(); request = self.request(goal)
        c = request.candidates[0]
        gates = tuple(replace(g, disposition='') if g.gate_id == 'context:worker' else g for g in c.gates)
        result = run_plan_grounded(goal, replace(request, candidates=(replace(c, gates=gates),)), sources=self.sources)
        self.assertEqual(result['status'], 'OPEN')
        self.assertIn('context:worker:OPEN', result['plan'].frontier.assessments[0].reasons)

    def test_unpermitted_existing_route_not_admitted(self):
        goal = self.goal(); request = self.request(goal, assigned=False)
        availability = replace(request.availability, routes=(replace(request.availability.routes[0], permission=False),))
        result = run_plan_grounded(goal, replace(request, availability=availability), sources=self.sources)
        self.assertEqual(result['existing_route_options'][0].status, 'FAIL')
        self.assertIsNone(result['next_action'])
