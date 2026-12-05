import unittest
from Tools.integrity import run_integrity, FORWARD_REALIZATION, REVERSE_GROUNDING

class IntegrityTests(unittest.TestCase):
    def run_case(self, routes, **options):
        args=dict(object_id="x",direction=FORWARD_REALIZATION,job="j",basis="b",
            obligations=["a","b"],routes=routes,completeness=True)
        args.update(options)
        return run_integrity(**args)

    def test_joint_and_redundant_certificates(self):
        routes=[{"id":"a","covers":["a"],"terminal_valid":True},
                {"id":"b","covers":["b"],"terminal_valid":True},
                {"id":"c","covers":["a","b"],"terminal_valid":True}]
        r=self.run_case(routes)
        self.assertEqual(set(r["certificates"]),{frozenset(["c"]),frozenset(["a","b"])})
        self.assertEqual(r["status"],"PASS")

    def test_incompatible_and_reopen(self):
        routes=[{"id":"a","covers":["a"],"terminal_valid":True},
                {"id":"b","covers":["b"],"terminal_valid":True}]
        r=self.run_case(routes,incompatible=[("a","b")],dependents={"x":["y"],"y":["z"],"z":["x"]})
        self.assertEqual(r["defect"],"ORPHAN")
        self.assertEqual(r["reopen_candidates"],frozenset(["x","y","z"]))
        self.assertEqual(self.run_case([],direction=REVERSE_GROUNDING)["defect"],"GHOST")
        self.assertEqual(self.run_case([],completeness=None)["status"],"OPEN")
        self.assertEqual(self.run_case([{"id":"a","covers":["a","b"],"terminal_valid":None}])["status"],"OPEN")
