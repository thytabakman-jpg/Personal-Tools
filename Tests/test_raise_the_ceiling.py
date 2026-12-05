import unittest
from Tools.raise_the_ceiling import run_raise_the_ceiling, strict_dominates

class RaiseTheCeilingTests(unittest.TestCase):
    def test_frontier_and_protection(self):
        def c(key, scores, evidence=True, frame="job"):
            return {"id": key, "frame": frame, "objectives": scores,
                    "protection": {"accuracy": evidence}}
        r = run_raise_the_ceiling(frame="job", baseline=[0,0], protections=["accuracy"],
            candidates=[c("a",[2,1]),c("b",[1,2]),c("c",[1,1]),
                        c("d",[9,9],False),c("e",[8,8],None),c("f",[9,9],True,"other")])
        self.assertEqual(r["frontier"], ("a","b"))
        self.assertEqual(r["rejected"]["d"], "PROTECTION_FAILURE")
        self.assertEqual(r["rejected"]["f"], "FRAME_DRIFT")
        self.assertIn("e",r["unresolved"])
        self.assertEqual(r["global_maximality"],"OPEN")

    def test_exact_and_no_gain(self):
        self.assertTrue(strict_dominates(["1/3",2],["1/4",2]))
        self.assertFalse(strict_dominates([1,1],[1,1]))
        r=run_raise_the_ceiling(frame="job",baseline=[1],protections=[],candidates=[])
        self.assertEqual(r["status"],"NO_GAIN_IN_SUPPLIED_SET")
