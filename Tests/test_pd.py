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
