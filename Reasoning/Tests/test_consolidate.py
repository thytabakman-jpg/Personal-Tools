import unittest
from itertools import combinations
from Tools.consolidate import (
    Unit, Edge, ExactSpanWitness, run_consolidate, verify_exact_coverage,
)


class ConsolidateTests(unittest.TestCase):
    def test_exact_and_provenance(self):
        a = Unit('a', 'x', 'scope', ('source1',))
        b = Unit('b', 'x', 'scope', ('source2',))
        r = run_consolidate([a, b])
        self.assertEqual(r['source_map'], {'a': 'a', 'b': 'a'})
        self.assertEqual(r['units'][0].provenance, ('source1', 'source2'))
        self.assertEqual(r['original_units'], (a, b))
        self.assertEqual(r['semantic_status'], 'OPEN')

    def test_context_qualification_and_edges(self):
        units = [Unit('a', 'x', 'scope', ('s',)), Unit('b', 'x', 'scope', ('t',)),
                 Unit('c', 'x', 'other', ('s',)), Unit('d', 'x', 'scope', ('s',), ('q',))]
        edge = Edge('b', 'c', 'depends')
        r = run_consolidate(units, [edge])
        self.assertEqual(r['removed_count'], 0)
        self.assertEqual(r['blocked_groups'], (('a', 'b'),))
        self.assertEqual(r['edges'], (edge,))
        self.assertEqual(run_consolidate(units)['removed_count'], 1)

    def test_admission(self):
        a = Unit('a', 'x', 'scope', ('s',))
        with self.assertRaises(ValueError):
            run_consolidate([a, a])
        with self.assertRaises(ValueError):
            run_consolidate([a], [Edge('a', 'missing', 'depends')])
        with self.assertRaises(ValueError):
            run_consolidate([Unit('b', 'x', '', ('s',))])


    def test_exact_coverage_across_multiple_destinations_and_sources(self):
        before = {"u": "🐋 é\n", "v": "🐋", "empty": ""}
        after = {"tail": "__ é\n", "other": "x🐋y"}
        witnesses = [
            ExactSpanWitness("u", 1, 4, "tail", 2, 5),
            ExactSpanWitness("v", 0, 1, "other", 1, 2),
            ExactSpanWitness("u", 0, 1, "other", 1, 2),
        ]
        expected = verify_exact_coverage(before, after, iter(witnesses))
        reverse = verify_exact_coverage(
            dict(reversed(list(before.items()))), dict(reversed(list(after.items()))),
            reversed(witnesses),
        )
        self.assertEqual(expected, reverse)
        self.assertEqual(expected["status"], "EXACT_TEXT_COVERAGE_VERIFIED")
        self.assertEqual(expected["semantic_status"], "OPEN")
        self.assertEqual(expected["dependency_status"], "OPEN")

    def test_checks_exact_targets_and_binds_current_snapshot(self):
        before = {"x": "same", "tail": "\n"}
        after = {"y": "same\n", "z": "else"}
        witnesses = [ExactSpanWitness("x", 0, 4, "y", 0, 4),
                     ExactSpanWitness("tail", 0, 1, "y", 4, 5)]
        valid = verify_exact_coverage(before, after, witnesses)
        self.assertEqual(valid["status"], "EXACT_TEXT_COVERAGE_VERIFIED")
        same_spans = verify_exact_coverage(before, dict(after, z="changed"), witnesses)
        self.assertEqual(same_spans["status"], valid["status"])
        self.assertNotEqual(same_spans["after_digest"], valid["after_digest"])
        stale = verify_exact_coverage(before, dict(after, y="Else\n"), witnesses)
        self.assertEqual(stale["status"], "OPEN")
        self.assertEqual(stale["before_digest"], valid["before_digest"])
        self.assertEqual([i[0] for i in stale["issues"]], ["TEXT_MISMATCH", "SOURCE_GAP"])
        omitted = verify_exact_coverage(before, after, witnesses[:1])
        self.assertEqual(omitted["issues"], (("SOURCE_GAP", "tail", 0, 1),))

    def test_does_not_double_count_or_accept_unadmitted_frames(self):
        one = ExactSpanWitness("x", 0, 1, "y", 0, 1)
        invalid_target = ExactSpanWitness("x", 0, 1, "y", -1, 0)
        r = verify_exact_coverage({"x": "a"}, {"y": "a"}, [one, one, invalid_target])
        self.assertEqual(r["status"], "OPEN")
        self.assertEqual([q[0] for q in r["issues"]], ["INVALID_SPAN", "SOURCE_OVERLAP"])
        with self.assertRaisesRegex(ValueError, "NONEMPTY_SOURCE_INVENTORY_REQUIRED"):
            verify_exact_coverage({}, {}, [])
        with self.assertRaisesRegex(ValueError, "INVALID_EXACT_SPAN_WITNESS"):
            verify_exact_coverage({"x": "a"}, {"y": "a"}, [
                ExactSpanWitness("x", False, True, "y", 0, 1),
            ])

    def test_partition_matches_position_count_oracle(self):
        # 2**10 subsets of all possible nonempty intervals of a four-code-point string.
        text = "abba"
        intervals = [(i, j) for i in range(len(text)) for j in range(i + 1, len(text) + 1)]
        for n in range(len(intervals) + 1):
            for chosen in combinations(intervals, n):
                expected = all(sum(i <= k < j for i, j in chosen) == 1 for k in range(len(text)))
                witnesses = [ExactSpanWitness("s", i, j, "t", i, j) for i, j in chosen]
                actual = verify_exact_coverage({"s": text}, {"t": text}, witnesses)
                self.assertEqual(actual["status"] == "EXACT_TEXT_COVERAGE_VERIFIED", expected, chosen)


class ExactGroupingOracleTests(unittest.TestCase):
    def test_every_three_unit_key_and_incident_edge_case(self):
        from itertools import product
        keys = tuple(product(("x", "y"), ("c", "d")))
        ids = ("a", "b", "c")
        possible = (("a", "b"), ("a", "c"), ("b", "c"))
        for values in product(keys, repeat=3):
            units = tuple(Unit(n, text, context, (n,)) for n,(text,context) in zip(ids,values))
            for flags in product((False, True), repeat=3):
                edges = tuple(Edge(a,b,"link") for (a,b),f in zip(possible,flags) if f)
                incident = {n for e in edges for n in (e.source,e.target)}
                expected = {}
                for i,n in enumerate(ids):
                    same = tuple(m for m,v in zip(ids,values) if v == values[i])
                    expected[n] = n if incident.intersection(same) else same[0]
                r = run_consolidate(units, edges)
                self.assertEqual(r["source_map"], expected)
                self.assertEqual(r["removed_count"], 3-len(set(expected.values())))
                self.assertEqual(r["edges"], edges)
                self.assertEqual({u.id:set(u.provenance) for u in r["units"]},
                    {n:{m for m in ids if expected[m] == n} for n in set(expected.values())})
