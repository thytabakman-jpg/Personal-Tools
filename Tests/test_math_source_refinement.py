import unittest
from Tools import show_me_the_math as m


class SourceRefinementTests(unittest.TestCase):
    def setUp(self):
        self.relation = m.MathRelation('x+x=2*x', ('integer x',), (m.MathIntegerAxis('x', -10, 10),), ('same output',))
        self.detect = lambda s: (m.MathOpportunity('a', '1', 'arithmetic', ('x',)),)
        self.review = lambda s, c: m.MathReview((1, 1, 0), 'PASS', 'integer identity')
        self.candidate = lambda s: m.MathCandidate(s, self.relation, 'clearer expression')

    def run_case(self, propose, **kwargs):
        return m.refine_source_systematic('a', propose, kwargs.pop('review', self.review),
                               kwargs.pop('compare', lambda *_: True), detect=self.detect, **kwargs)

    def test_detection_and_dependencies(self):
        rows = m.python_opportunities('a = x + x\nb = x * 2\n')
        self.assertEqual(len(rows), 2)
        self.assertEqual(m.related_opportunities(rows[0], rows), (rows[1].id,))

    def test_integer_boundaries_and_budget(self):
        probes = m.boundary_probes(self.relation)
        self.assertEqual({p['x'] for p in probes}, {-10, -9, -1, 0, 1, 9, 10})
        self.assertIsNone(m.boundary_probes(self.relation, limit=1))

    def test_cycle_rejected_and_reinventory(self):
        result = self.run_case(lambda s, _: [self.candidate('b' if s == 'a' else 'a')])
        self.assertEqual(result['source'], 'b')
        self.assertEqual(len(result['revisions']), 1)
        self.assertEqual(result['attempts'][-1]['status'], 'REPEATED_SOURCE')

    def test_alternatives_and_whole_source(self):
        scores = {'b': (1, 0, 0), 'c': (1, 1, 0), 'd': (1, -1, 1)}
        result = self.run_case(lambda s, _: [self.candidate(t) for t in scores] if s == 'a' else [],
                               review=lambda s,c: m.MathReview(scores[c.source], 'PASS', 'review'))
        self.assertEqual(result['source'], 'c')
        self.assertEqual(result['attempts'][2]['status'], 'REJECTED')

    def test_counterexample_and_unknown(self):
        result = self.run_case(lambda *_: [self.candidate('b')], compare=lambda s,c,p: p['x'] != -10)
        self.assertEqual(result['source'], 'a')
        self.assertEqual(result['attempts'][0]['counterexample'], {'x': -10})
        result = self.run_case(lambda *_: [self.candidate('b')], compare=lambda *_: None)
        self.assertEqual(result['source'], 'a')
        self.assertEqual(result['attempts'][0]['status'], 'OPEN')

    def test_exhaustion_does_not_certify(self):
        result = self.run_case(lambda *_: [], max_candidates=0)
        self.assertEqual(result['coverage'], {'a': 'UNREVIEWED'})
        self.assertEqual(result['status'], 'OPEN')

    def test_real_expression_equivalence(self):
        old, new = 'def f(x): return x+x', 'def f(x): return 2*x'
        # Explicit independent arithmetic evaluators; no source execution by engine.
        result = m.refine_source_systematic(old, lambda s,o: [self.candidate(new)] if s == old else [],
                                 self.review, lambda s,c,p: p['x']+p['x'] == 2*p['x'])
        self.assertEqual(result['source'], new)
        self.assertEqual(result['attempts'][0]['probes'], 7)

    def test_repeated_failed_candidate_is_not_retested_on_same_basis(self):
        detect = lambda s: (m.MathOpportunity('a','1','first'), m.MathOpportunity('b','2','second'))
        result = m.refine_source_systematic('a', lambda *_: [self.candidate('b')], self.review,
                                 lambda *_: False, detect=detect)
        self.assertEqual([r['status'] for r in result['attempts']], ['COUNTEREXAMPLE','REPEATED_ATTEMPT'])
        self.assertEqual(result['attempts'][1]['probes'], 0)

    def test_invalid_python_and_open_coverage(self):
        result = m.refine_source_systematic('x+x', lambda *_: [self.candidate('x+')], self.review, lambda *_: True)
        self.assertEqual(result['attempts'][0]['status'], 'INVALID_PYTHON_SYNTAX')
        result = self.run_case(lambda *_: [])
        self.assertEqual(result['coverage']['a'], 'NO_CANDIDATE_OPEN')

    def test_explicit_geometry_and_js_cases(self):
        import math
        r = m.MathRelation('r²=x²+y²', ('finite coordinates',),
                           (m.MathFiniteAxis('x', (-0.0, 0.0, 0.5)),
                            m.MathFiniteAxis('y', (-1.0, 1.0))), ('same radius',))
        cases = m.boundary_probes(r)
        self.assertEqual(len(cases), 6)
        self.assertEqual(math.copysign(1, cases[0]['x']), -1)
        self.assertEqual(math.copysign(1, cases[2]['x']), 1)
        old, new = 'const radius = Math.sqrt(x*x+y*y);', 'const radius = Math.hypot(x,y);'
        result = m.refine_source_systematic(old, lambda s,o: [m.MathCandidate(new,r,'named norm')] if s == old else [],
                 lambda *_: m.MathReview((1,1,0),'PASS','declared finite tolerance'),
                 lambda s,c,p: math.isclose(math.sqrt(p['x']**2+p['y']**2),math.hypot(p['x'],p['y']),rel_tol=1e-15),
                 detect=self.detect)
        self.assertEqual(result['source'],new)
        self.assertEqual(result['attempts'][0]['probes'],6)

    def test_repeated_open_evidence_remains_open(self):
        detect = lambda s: (m.MathOpportunity('a','1','first'), m.MathOpportunity('b','2','second'))
        result = m.refine_source_systematic('a', lambda *_: [self.candidate('b')], self.review,
                                 lambda *_: None, detect=detect)
        self.assertEqual(result['coverage'], {'a':'EVIDENCE_OPEN', 'b':'EVIDENCE_OPEN'})
