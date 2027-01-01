import unittest
from dataclasses import fields, replace
from itertools import product
from Tools.raise_the_ceiling import ComparisonBasis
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


class ComparisonBasisTests(unittest.TestCase):
    basis = ComparisonBasis("contract", "snapshot", "job", "scope", "routes", "output")

    def run_rows(self, rows, verdicts=None):
        return run_raise_the_ceiling(frame=self.basis, baseline=(0, 0),
            protections=("accuracy",), candidates=rows, continuation_admission=verdicts)

    def candidate(self, key, score, *, frame=None, protection=True):
        return {"id": key, "frame": self.basis if frame is None else frame,
                "objectives": score, "protection": {"accuracy": protection}}

    def test_each_basis_coordinate_matters(self):
        for c in fields(self.basis):
            result = self.run_rows(
                [self.candidate("x", (9, 9), frame=replace(self.basis, **{c.name: "changed"}))],
                {"x": True})
            self.assertEqual(result["rejected"], {"x": "FRAME_DRIFT"})
            self.assertEqual(result["licensed_continuations"], ())

    def test_generation_license_and_valid_improvements_are_separate(self):
        rows = [self.candidate("good", (1, 1)), self.candidate("denied", (99, 99)),
                self.candidate("unknown", object()), self.candidate("loses", (2, 2), protection=False),
                self.candidate("no-gain", (0, 0))]
        result = self.run_rows(rows, {"good": True, "denied": False, "loses": True, "no-gain": True})
        self.assertEqual(result["generated_candidates"], ("good", "denied", "unknown", "loses", "no-gain"))
        self.assertEqual(result["licensed_continuations"], ("good", "loses", "no-gain"))
        self.assertEqual(result["frontier"], ("good",))
        self.assertEqual(result["admissible"], ("good",))
        self.assertEqual(result["unresolved"], {"unknown": "CONTINUATION_ADMISSION_OPEN"})
        self.assertEqual(result["rejected"]["denied"], "CONTINUATION_NOT_ADMITTED")
        self.assertEqual(result["rejected"]["loses"], "PROTECTION_FAILURE")

    def test_structured_basis_cannot_silently_skip_gate(self):
        result = self.run_rows([self.candidate("x", (9, 9))])
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["frontier"], ())
        self.assertEqual(result["unresolved"], {"x": "CONTINUATION_ADMISSION_OPEN"})
        with self.assertRaisesRegex(ValueError, "INVALID_CONTINUATION_ADMISSION"):
            self.run_rows([], {"x": 1})

    def test_skyline_matches_enumeration_of_sorted_admitted_points(self):
        # Independent 2D skyline oracle: process descending x, keeping rows
        # with maximal y for that x only when y exceeds every larger x group.
        points = {"a": (4, 1), "b": (2, 4), "c": (2, 4), "d": (1, 3), "e": (1, 5)}
        rows = [self.candidate(k, point) for k, point in points.items()]
        for values in product((False, None, True), repeat=len(points)):
            permits = dict(zip(points, values))
            active = {k: c for k, c in points.items() if permits[k] is True}
            highest = -1
            expected = set()
            for x in sorted({c[0] for c in active.values()}, reverse=True):
                group = {k: y for k, (px, y) in active.items() if px == x}
                limit = max(group.values())
                if limit > highest:
                    expected.update(k for k, y in group.items() if y == limit)
                    highest = limit
            actual = self.run_rows(rows, permits)
            self.assertEqual(set(actual["frontier"]), expected, permits)
            self.assertEqual(actual["global_maximality"], "OPEN")


class ExhaustiveFrontierTests(unittest.TestCase):
    def test_all_subsets_of_nine_grid_points(self):
        points = tuple(product(range(3), repeat=2))
        for flags in product((False, True), repeat=9):
            chosen = {str(i):p for i,(p,f) in enumerate(zip(points,flags)) if f and p != (0,0)}
            expected = set()
            for x in {p[0] for p in chosen.values()}:
                level = {k:p[1] for k,p in chosen.items() if p[0] == x}
                highest = max(level.values())
                if all(p[1] < highest for p in chosen.values() if p[0] > x):
                    expected.update(k for k,y in level.items() if y == highest)
            r = run_raise_the_ceiling(frame="job", baseline=(0,0), protections=(), candidates=[
                {"id":str(i), "frame":"job", "objectives":p} for i,(p,f) in enumerate(zip(points,flags)) if f])
            self.assertEqual(set(r["frontier"]), expected)
            self.assertEqual(r["global_maximality"], "OPEN")


class NormalizedFrontierTests(unittest.TestCase):
    def test_all_dimensions_and_tied_ids_preserve_input_order(self):
        from fractions import Fraction
        from random import Random
        rng = Random(502)
        for dims in (1, 2, 3, 5):
            for _ in range(100):
                points = [tuple(Fraction(rng.randrange(5), 3) for _ in range(dims)) for _ in range(15)]
                # Include exact ties and shuffled distinct identities.
                points += points[:3]
                ids = [str(i) for i in range(len(points))]
                eligible = [(i,p) for i,p in zip(ids, points) if any(x > 0 for x in p)]
                expected = tuple(i for i,p in eligible if not any(
                    all(x >= y for x,y in zip(q,p)) and any(x>y for x,y in zip(q,p)) for _,q in eligible))
                r = run_raise_the_ceiling(frame="test", baseline=(0,)*dims, protections=(),
                    candidates=[{"id":i,"frame":"test","objectives":p} for i,p in zip(ids,points)])
                self.assertEqual(r["frontier"], expected)
                self.assertEqual(r["global_maximality"], "OPEN")

    def test_protection_ids_are_not_character_sequences(self):
        for bad in ("accuracy", {"accuracy": True}, [" "], [1]):
            with self.assertRaisesRegex(ValueError, "PROTECTION_ID_COLLECTION_REQUIRED"):
                run_raise_the_ceiling(frame="test", baseline=[0], protections=bad, candidates=[])

    def test_three_dimensional_cube_frontier_exhaustive(self):
        from Tools.raise_the_ceiling import _frontier
        points=tuple(product(range(2),repeat=3))
        for flags in product((False,True),repeat=len(points)):
            rows={str(i):p for i,p in enumerate(points) if flags[i]}
            rows.update({'tie-'+k:v for k,v in tuple(rows.items())})
            expected=tuple(k for k,v in rows.items() if not any(w!=v and all(a>=b for a,b in zip(w,v)) for w in rows.values()))
            self.assertEqual(_frontier(rows,3),expected)
