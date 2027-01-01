import unittest
from Tools.pd import run_pd, run_pd_audit


class PDTests(unittest.TestCase):
    def setUp(self):
        self.cases = ((0, 0), (1, 0), (1, 1))
        self.frame = dict(rho=lambda x: x[0], approx=lambda a, b: a == b,
                          representations={"identity": lambda x: x})

    def test_minimal_support(self):
        out = run_pd(self.cases, **self.frame)
        self.assertEqual(out["status"], "RELATIVE_CLOSE")
        self.assertEqual(out["result"]["minimal_sensitive"]["identity"], ((0,),))

    def test_representation_collapse(self):
        frame = dict(self.frame, representations={"collapsed": lambda x: (0,)})
        out = run_pd(self.cases, **frame)
        self.assertEqual(out["result"]["minimal_sensitive"]["collapsed"], ((),))
        self.assertEqual(out["result"]["representation_collapse"], ("collapsed",))

    def test_empty_domain_open(self):
        self.assertEqual(run_pd((), **self.frame)["status"], "OPEN")

    def test_invalid_equivalence_open(self):
        frame = dict(self.frame, approx=lambda a, b: a <= b)
        self.assertEqual(run_pd(self.cases, **frame)["status"], "OPEN")

    def test_audit_preserves_base_result_and_coverage(self):
        base = run_pd(self.cases, **self.frame)
        audit = run_pd_audit(self.cases, **self.frame,
                             kappa_cases=len, kappa_representations=len)
        self.assertEqual(audit["status"], base["status"])
        for key, value in base["result"].items():
            self.assertEqual(audit["result"][key], value)
        self.assertEqual(audit["result"]["kappa_A"], 3)
        self.assertEqual(audit["result"]["kappa_Lambda"], 1)

    def test_audit_missing_domain_open(self):
        self.assertEqual(run_pd_audit((), **self.frame)["status"], "OPEN")


class RepresentationAdmissionTests(unittest.TestCase):
    def test_inconsistent_coordinate_frame_is_typed_open(self):
        from Tools.pd import minimal_sensitive_sets
        for cases in ((0,1),(1,0),(0,1,2)):
            for invalid in (lambda x: (0,)*x,lambda x: (0,) if x==0 else (1,2)):
                frame=dict(rho=lambda x:x,approx=lambda a,b:a==b,
                           representations={"valid":lambda x:(x,),"drifting":invalid})
                for operation in (run_pd,run_pd_audit):
                    self.assertEqual(operation(cases,**frame),{"status":"OPEN",
                        "blocker":"PD_REPRESENTATION_ARITY_DRIFT:drifting","result":None})
                with self.assertRaisesRegex(ValueError,"PD_REPRESENTATION_ARITY_DRIFT"):
                    minimal_sensitive_sets(cases,rho=frame["rho"],approx=frame["approx"],representation=invalid)

    def test_provider_exception_is_not_mislabelled_as_frame_failure(self):
        def provider(x):
            raise ValueError("provider failed")
        with self.assertRaisesRegex(ValueError,"provider failed"):
            run_pd((0,1),rho=lambda x:x,approx=lambda a,b:a==b,
                   representations={"provider":provider})


class GlobalDeterminationTests(unittest.TestCase):
    def test_distinguish_local_support_from_global_determination(self):
        from Tools.pd import minimal_sensitive_sets, minimal_determining_sets
        from itertools import product
        cases = tuple(product((0, 1), repeat=2))
        args = dict(rho=lambda x: x[0] ^ x[1], approx=lambda a, b: a == b,
                    representation=lambda x: x)
        self.assertEqual(minimal_sensitive_sets(cases, **args), ((0,), (1,)))
        self.assertEqual(minimal_determining_sets(cases, **args), ((0, 1),))

    def test_empty_constant_collapse_and_multiple_minima(self):
        from Tools.pd import minimal_determining_sets
        args = dict(rho=lambda x: x, approx=lambda a, b: a == b,
                    representation=lambda x: (x, x))
        self.assertEqual(minimal_determining_sets((0, 1), **args), ((0,), (1,)))
        self.assertEqual(minimal_determining_sets((0, 1), **dict(args, rho=lambda x: 0)), ((),))
        self.assertEqual(minimal_determining_sets((0, 1), **dict(args, representation=lambda x: (0,))), ())
        with self.assertRaisesRegex(ValueError, 'PD_CASE_DOMAIN_REQUIRED'):
            minimal_determining_sets((), **args)

    def test_all_boolean_functions_against_direct_coordinate_oracle(self):
        from Tools.pd import minimal_determining_sets
        from itertools import product, combinations
        cases = tuple(product((0, 1), repeat=3))
        reps = (lambda x: x, lambda x: (x[0], x[0] ^ x[1], x[2]),
                lambda x: (x[0], x[0]), lambda x: ())
        for rep in reps:
            encoded = {x: rep(x) for x in cases}
            n = len(encoded[cases[0]])
            subsets = [s for k in range(n + 1) for s in combinations(range(n), k)]
            for bits in product((0, 1), repeat=len(cases)):
                results = dict(zip(cases, bits))
                valid = []
                for s in subsets:
                    if all(results[x] == results[y] for x, y in combinations(cases, 2)
                           if all(encoded[x][i] == encoded[y][i] for i in s)):
                        if not any(set(t) < set(s) for t in valid):
                            valid.append(s)
                actual = minimal_determining_sets(cases, rho=results.__getitem__,
                                                  approx=lambda a, b: a == b,
                                                  representation=rep)
                self.assertEqual(actual, tuple(valid))

    def test_invalid_equivalence_and_representation(self):
        from Tools.pd import minimal_determining_sets
        with self.assertRaisesRegex(ValueError, 'PD_EQUIVALENCE_ASYMMETRIC'):
            minimal_determining_sets((0, 1), rho=lambda x: x, approx=lambda a, b: a <= b,
                                     representation=lambda x: (x,))
        with self.assertRaisesRegex(ValueError, 'PD_REPRESENTATION_ARITY_DRIFT'):
            minimal_determining_sets((0, 1), rho=lambda x: x, approx=lambda a, b: a == b,
                                     representation=lambda x: (x,) * x)
