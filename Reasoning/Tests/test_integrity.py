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


class ExhaustiveCertificateTests(unittest.TestCase):
    run_case = IntegrityTests.run_case
    def test_malformed_obligation_sets_are_not_certificates(self):
        for obligations, covers in (("ab", ("a", "b")), (("a", "b"), "ab"),
                                    (("a",), ("a", "outside")), (("a",), (True,))):
            with self.assertRaises(ValueError):
                self.run_case([{"id":"r", "covers":covers, "terminal_valid":True}],
                              obligations=obligations)
        with self.assertRaises(ValueError):
            self.run_case([], dependents={"x":"abc"})

    def test_three_route_certificates_against_powerset_oracle(self):
        from itertools import product, combinations
        ids = ("r", "s", "t")
        sets = [frozenset(d for d, flag in zip(("a", "b"), flags) if flag)
                for flags in product((False, True), repeat=2)]
        families = [frozenset(c) for n in range(4) for c in combinations(ids, n)]
        pairs = tuple(combinations(ids, 2))
        for covers in product(sets, repeat=3):
            for flags in product((False, True), repeat=3):
                incompatible = tuple(p for p, flag in zip(pairs, flags) if flag)
                for verdicts in product((False, None, True), repeat=3):
                    rows = [{"id":r, "covers":c, "terminal_valid":v}
                            for r,c,v in zip(ids,covers,verdicts)]
                    adequate = {f for f in families if all(verdicts[ids.index(r)] is True for r in f)
                                and all(not set(p) <= f for p in incompatible)
                                and all(any(d in covers[ids.index(r)] for r in f) for d in ("a", "b"))}
                    expected = {f for f in adequate if not any(g < f for g in adequate)}
                    actual = self.run_case(rows, incompatible=incompatible)
                    self.assertEqual(set(actual["certificates"]), expected)
                    self.assertEqual(actual["status"], "PASS" if expected else "OPEN" if None in verdicts else "FAIL")


class CertificatePruningTests(unittest.TestCase):
    def test_impossible_union_needs_no_subset_enumeration(self):
        from unittest.mock import patch
        from Tools import integrity
        with patch.object(integrity,"combinations",side_effect=AssertionError("unnecessary enumeration")):
            self.assertEqual(integrity.minimal_certificates({"a","b"},
                {str(i):{"a"} for i in range(16)},()),())

    def test_empty_support_never_enters_nonempty_minimal_certificate(self):
        from Tools.integrity import minimal_certificates
        valid={"unused":{"irrelevant"},"a":{"a"},"b":{"b"},"all":{"a","b"}}
        self.assertEqual(minimal_certificates({"a","b"},valid,()),
                         (frozenset({"all"}),frozenset({"a","b"})))
        self.assertEqual(minimal_certificates(set(),valid,()),
                         tuple(frozenset({k}) for k in valid))

    def test_blank_identity_does_not_certify_support(self):
        routes=[{"id":"r","covers":["a","b"],"terminal_valid":True}]
        frame=dict(object_id="x",direction=FORWARD_REALIZATION,job="j",basis="b",
                   obligations=["a","b"],routes=routes,completeness=True)
        for field in ("object_id","job","basis"):
            with self.assertRaisesRegex(ValueError,"OBJECT_JOB_BASIS_REQUIRED"):
                run_integrity(**dict(frame,**{field:" "}))
        with self.assertRaisesRegex(ValueError,"UNIQUE_ROUTE_ID_REQUIRED"):
            run_integrity(**dict(frame,routes=[dict(routes[0],id=" ")]))
