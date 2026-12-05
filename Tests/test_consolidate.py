import unittest
from Tools.consolidate import Unit, Edge, run_consolidate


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
