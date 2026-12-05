import unittest
from Tools.root_cause import run_root_cause

class RootCauseTests(unittest.TestCase):
    def run_case(self, hypotheses, coverage=True):
        return run_root_cause(failure="recurring fault",contrast="normal",
            recurrence="fixed fixture",root_criterion="intervention evidence",
            observations={"a":1,"b":2},hypotheses=hypotheses,coverage=coverage)

    def test_unique_root(self):
        h={"id":"h","predictions":{"a":1,"b":2},"causal":True,"root":True}
        r=self.run_case([h,{"id":"rival","predictions":{"a":0}}])
        self.assertEqual(r["status"],"UNIQUE_ROOT_IN_FRAME")
        self.assertEqual(r["contradicted"]["rival"],("a",))
        self.assertEqual(self.run_case([h],None)["status"],"OPEN")
        self.assertEqual(self.run_case([h,{"id":"unknown"}])["status"],"OPEN")
        self.assertEqual(self.run_case([h,dict(h,id="h2")])["status"],"PLURAL")

    def test_observation_not_causation(self):
        r=self.run_case([{"id":"h","predictions":{"a":1,"b":2}}])
        self.assertEqual(r["status"],"OPEN")
        self.assertEqual(r["qualified_roots"],())
