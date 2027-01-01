import unittest
from Tools import show_me_the_math as sm


class FiniteHypothesisInferenceTests(unittest.TestCase):
    def test_filters_candidates_without_claiming_more_than_the_finite_evidence(self):
        from types import SimpleNamespace
        candidates = (
            SimpleNamespace(id='a', predictions={'context': 'yes'}),
            SimpleNamespace(id='b', predictions={'context': 'no'}),
            SimpleNamespace(id='c', predictions={}),
        )
        result = sm.infer_finite(candidates, {'context': 'yes'},
                                 lambda candidate, key: candidate.predictions.get(key),
                                 identity=lambda candidate: candidate.id)
        self.assertEqual(result['status'], 'OPEN')
        self.assertEqual(result['remaining_ids'], ('a', 'c'))
        self.assertEqual(result['eliminated'][0][0], 'b')
        self.assertEqual(result['unresolved'], (('c', ('context',)),))

    def test_unique_relative_requires_observed_and_predicted_evidence(self):
        from types import SimpleNamespace
        candidates = (SimpleNamespace(id='a', predictions={'x': 'match'}),
                      SimpleNamespace(id='b', predictions={'x': 'other'}))
        result = sm.infer_finite(candidates, {'x': 'match'},
                                 lambda candidate, key: candidate.predictions.get(key),
                                 identity=lambda candidate: candidate.id)
        self.assertEqual((result['status'], result['remaining_ids']), ('UNIQUE_RELATIVE', ('a',)))
        empty = sm.infer_finite(candidates[:1], {},
                                lambda candidate, key: candidate.predictions.get(key),
                                identity=lambda candidate: candidate.id)
        self.assertEqual(empty['status'], 'OPEN')

    def test_no_consistent_candidate_and_invalid_identities(self):
        from types import SimpleNamespace
        candidates = (SimpleNamespace(id='a', predictions={'x': 'no'}),)
        result = sm.infer_finite(candidates, {'x': 'yes'},
                                 lambda candidate, key: candidate.predictions.get(key),
                                 identity=lambda candidate: candidate.id)
        self.assertEqual((result['status'], result['remaining']), ('EXHAUSTED', ()))
        with self.assertRaisesRegex(ValueError, 'IDENTITIES_INVALID'):
            sm.infer_finite((candidates[0], candidates[0]), {'x': 'yes'},
                            lambda candidate, key: candidate.predictions.get(key),
                            identity=lambda candidate: candidate.id)


class DiscoveryTests(unittest.TestCase):
    domain = tuple(range(-3, 4))
    coeffs = tuple(range(-2, 3))

    def discover(self, f, **kwargs):
        return sm.discover_polynomial({x: f(x) for x in self.domain}, self.domain,
                                      max_degree=2, coefficients=self.coeffs,
                                      initial_contexts=(0,), **kwargs)

    def test_all_125_targets_against_independent_polynomial_oracle(self):
        from itertools import product
        worst = 0
        for a, b, c in product(self.coeffs, repeat=3):
            r = self.discover(lambda x: a+b*x+c*x*x)
            self.assertEqual((r.status, r.candidate), ('VERIFIED', (a,b,c)))
            self.assertEqual(r.remaining, ((a,b,c),))
            worst = max(worst, len(r.counterexamples))
        self.assertLessEqual(worst, 2)

    def test_outside_family_and_budget(self):
        r = self.discover(lambda x: x**3)
        self.assertEqual((r.status, r.remaining), ('EXHAUSTED', ()))
        self.assertEqual(self.discover(lambda x: x*x+1, max_proposals=0).status, 'OPEN')

    def test_partial_observations_and_nonidentifiability(self):
        r = sm.discover_polynomial({0:1}, self.domain, max_degree=2, coefficients=self.coeffs)
        self.assertEqual((r.status, len(r.remaining), r.candidate), ('OPEN', 25, None))
        r = sm.discover_polynomial({0:1}, (0,), max_degree=2, coefficients=self.coeffs)
        self.assertEqual((r.status, len(r.remaining)), ('VERIFIED', 25))
        r = sm.discover_polynomial({0:99}, self.domain, max_degree=2, coefficients=self.coeffs)
        self.assertEqual(r.status, 'EXHAUSTED')

    def test_generic_and_minimax(self):
        candidates = ((0,), (1,), (2,))
        def evaluate(p, x): return p[0]*x
        self.assertEqual(sm.minimax_query(candidates, (0,1,2), evaluate), (1,1))
        self.assertIsNone(sm.minimax_query(candidates, (0,), evaluate))
        r = sm.discover_finite(candidates, (0,1), {0:0,1:2}, evaluate)
        self.assertEqual((r.status, r.candidate), ('VERIFIED', (2,)))

    def test_evaluator_cannot_replace_frozen_observations(self):
        observations = {0: 0, 1: 1}
        def evaluate(p, x):
            observations[1] = 2
            return p[0] * x
        r = sm.discover_finite(((1,), (2,)), (0, 1), observations, evaluate)
        self.assertEqual((r.status, r.candidate, r.remaining),
                         ('VERIFIED', (1,), ((1,),)))
        self.assertEqual(dict(r.observed), {0: 0, 1: 1})
        self.assertEqual(observations[1], 2)

    def test_validation_and_error_propagation(self):
        for bad in ({False:1}, {0:True}, {7:1}):
            with self.assertRaises(ValueError):
                sm.discover_finite(((0,),), (0,), bad, sm.evaluate_polynomial)
        with self.assertRaises(ValueError):
            sm.discover_finite(((0,),), (), {}, sm.evaluate_polynomial)
        with self.assertRaises(ValueError):
            sm.polynomial_candidates(100, self.coeffs)
        with self.assertRaises(ValueError):
            sm.polynomial_candidates(2, self.coeffs, max_candidates=124)
        with self.assertRaises(ValueError):
            sm.discover_finite(((0,),), (0,), {0:0}, lambda p,x: False)
        with self.assertRaises(RuntimeError):
            def fail(p,x): raise RuntimeError('not evidence')
            sm.discover_finite(((0,),), (0,), {0:0}, fail)
        with self.assertRaises(ValueError):
            self.discover(lambda x:x, max_proposals=-1)


if __name__ == '__main__':
    unittest.main()


class StructuralAdmissionTests(unittest.TestCase):
    def test_malformed_declarations_do_not_pass(self):
        from copy import deepcopy
        for bad in (None, "abc", {"dependencies": "abc"}, {"dependencies": [1]}, {}):
            p = deepcopy(sm.SELF_PACKAGE)
            p["definitions"]["SHOW_ME_THE_MATH"] = bad
            result = sm.assess(p, sm.SELF_ENVIRONMENT)
            self.assertFalse(result.structural_complete)
            self.assertFalse(result.complete)
            self.assertTrue(result.definition_errors)
            with self.assertRaises(ValueError):
                sm.load_bearing_closure(p)
        for roots in (None, "abc", [1]):
            p = deepcopy(sm.SELF_PACKAGE)
            p["load_bearing_symbols"] = roots
            self.assertIn("ROOTS_INVALID", sm.assess(p, sm.SELF_ENVIRONMENT).definition_errors)
        self.assertIsNone(sm.surface_value(sm.SELF_PACKAGE, sm.SELF_ENVIRONMENT))

    def test_graph_closure_against_independent_oracle(self):
        from itertools import product
        nodes = ("a", "b", "c")
        for edges in product((False, True), repeat=9):
            reach = [[i == j or edges[3*i+j] for j in range(3)] for i in range(3)]
            for k in range(3):
                for i in range(3):
                    for j in range(3):
                        reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
            definitions = {n: {"dependencies": [m for j,m in enumerate(nodes) if edges[3*i+j]]}
                           for i,n in enumerate(nodes)}
            for roots in product((False, True), repeat=3):
                expected = tuple(n for j,n in enumerate(nodes) if any(roots[i] and reach[i][j] for i in range(3)))
                self.assertEqual(sm.load_bearing_closure({"definitions": definitions,
                    "load_bearing_symbols": [n for i,n in enumerate(nodes) if roots[i]]}), expected)


class RealizerDeclarationTests(unittest.TestCase):
    def test_invalid_minimum_version_is_structural_failure(self):
        from copy import deepcopy
        for bad in (None, "3.12", (), (3,), (3,12,1), (-1,0), (True,0), ("3",12), {}):
            with self.subTest(version=bad):
                p=deepcopy(sm.SELF_PACKAGE)
                p["realizer"]["min_python"]=bad
                r=sm.assess(p,sm.SELF_ENVIRONMENT)
                self.assertFalse(r.structural_complete)
                self.assertIn("REALIZER_MIN_PYTHON_INVALID",r.realizer_errors)
        for valid in ((3,0),[3,0]):
            p=deepcopy(sm.SELF_PACKAGE)
            p["realizer"]["min_python"]=valid
            self.assertTrue(sm.assess(p,sm.SELF_ENVIRONMENT).structural_complete)

    def test_not_applicable_requires_nonempty_text_witness(self):
        from copy import deepcopy
        for witness in (None,False,0,[],{},1,"","  ","justified scope"):
            with self.subTest(witness=witness):
                p=deepcopy(sm.SELF_PACKAGE)
                p["realizer"]["min_python"]=(3,0)
                p["obligations"]["recognition"]={"status":sm.NOT_APPLICABLE,"witness":witness}
                r=sm.assess(p,sm.SELF_ENVIRONMENT)
                self.assertEqual(r.structural_complete,witness=="justified scope")
                self.assertEqual("recognition" in r.unsatisfied_obligations,witness!="justified scope")


class SourceRefinementTests(unittest.TestCase):
    def test_iterates_on_latest_accepted_source_and_retains_negative_evidence(self):
        states = []
        replacements = (
            sm.SourceReplacement('first', 'b', 'b = a', 'explicit relationship'),
            sm.SourceReplacement('second', 'c', 'c = b', 'explicit relationship'),
            sm.SourceReplacement('third', 'd', 'd = b', 'explicit relationship'),
            sm.SourceReplacement('fourth', 'e', 'e = d', 'explicit relationship'),
        )
        reviews = iter((
            sm.SourceReview('IMPROVED', 'PASS', 'bounded equivalence witness'),
            sm.SourceReview('IMPROVED', 'FAIL', 'counterexample'),
            sm.SourceReview('IMPROVED', 'PASS', 'second equivalence witness'),
            sm.SourceReview('OPEN', 'PASS', 'clarity not established'),
        ))
        def propose(current, attempts):
            states.append(current)
            return replacements[len(attempts)] if len(attempts) < len(replacements) else None
        result = sm.refine_source('a', propose, lambda current, p: next(reviews), max_attempts=6)
        self.assertEqual(states, ['a', 'b', 'b', 'd', 'd'])
        self.assertEqual((result['source'], result['accepted_count'], result['status'],
                          result['reason']), ('d', 2, 'OPEN', 'NO_FURTHER_PROPOSAL'))
        self.assertEqual([a.accepted for a in result['attempts']], [True, False, True, False])
        self.assertEqual(result['attempts'][1].review.evidence, 'counterexample')
        from hashlib import sha256
        self.assertEqual([a.basis_sha256 for a in result['attempts']],
                         [sha256(s.encode()).hexdigest() for s in ('a', 'b', 'b', 'd')])

    def test_budget_unchanged_source_and_invalid_review(self):
        def propose(current, attempts):
            return sm.SourceReplacement('line', current, 'identity', 'no change')
        def forbidden(*args):
            self.fail('unchanged source needs no review')
        result = sm.refine_source('a', propose, forbidden, max_attempts=2)
        self.assertEqual((result['accepted_count'], result['reason']),
                         (0, 'ATTEMPT_BUDGET_EXHAUSTED'))
        self.assertEqual(len(result['attempts']), 2)
        self.assertEqual(sm.refine_source('a', forbidden, forbidden, max_attempts=0)['source'], 'a')
        with self.assertRaises(ValueError):
            sm.refine_source('a', propose, forbidden, max_attempts=True)
        with self.assertRaises(ValueError):
            sm.refine_source('a', lambda *_: sm.SourceReplacement('line', 'b', 'a=b', 'clearer'),
                             lambda *_: sm.SourceReview('IMPROVED', 'PASS', ''), max_attempts=1)

    def test_coefficient_box_matches_independent_count_and_slot_limits(self):
        from itertools import product
        for budget, width, size in product(range(1, 25), range(1, 8), range(1, 5)):
            coeffs = tuple(range(size))
            count = size ** width
            allowed = width <= budget and count <= budget and width * count <= 16 * budget
            if allowed:
                self.assertEqual(len(sm.polynomial_candidates(width-1, coeffs, max_candidates=budget)), count)
            else:
                with self.assertRaisesRegex(ValueError, 'candidate budget exceeded'):
                    sm.polynomial_candidates(width-1, coeffs, max_candidates=budget)


class FileRefinementTests(unittest.TestCase):
    def test_multiple_replacements_and_read_only_file_identity(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from hashlib import sha256
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / 'source.js'
            original = b'a\r\nb\r\n'
            p.write_bytes(original)
            def propose(current, attempts):
                if not attempts:
                    return sm.SourceReplacement('a', current.replace('a', 'x'), 'x=a', 'direct')
                if len(attempts) == 1:
                    self.assertEqual(current, 'x\r\nb\r\n')
                    return sm.SourceReplacement('b', current.replace('b', 'y'), 'y=b', 'direct')
                return None
            result = sm.refine_file(p, propose, lambda *_: sm.SourceReview('IMPROVED', 'PASS', 'witness'))
            self.assertEqual(result['accepted_count'], 2)
            self.assertEqual(result['source'], 'x\r\ny\r\n')
            self.assertEqual(result['original_sha256'], sha256(original).hexdigest())
            self.assertEqual(result['currentness'], 'CURRENT')
            self.assertEqual(p.read_bytes(), original)

    def test_stale_during_review_stays_visible(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / 'source.py'
            p.write_text('original')
            def propose(current, attempts):
                p.write_text('external edit')
                return None
            result = sm.refine_file(p, propose, lambda *_: self.fail('no proposal'))
            self.assertEqual(result['currentness'], 'STALE')
            self.assertEqual(p.read_text(), 'external edit')
