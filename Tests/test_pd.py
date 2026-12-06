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
