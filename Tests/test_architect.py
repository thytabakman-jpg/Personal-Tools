import unittest
from Tools.architect import cyclic_components, declared_dependency_paths

class ArchitectTests(unittest.TestCase):
    def test_acyclic_graph(self):
        self.assertFalse(cyclic_components({"a": ["b"], "b": []}))

    def test_cycle_detected(self):
        self.assertTrue(cyclic_components({"a": ["b"], "b": ["a"]}))

    def test_reuses_one_shot_adjacency_across_all_roots(self):
        edges = {"a": iter(("b",)), "b": iter(("c",)), "c": iter(())}
        self.assertEqual(declared_dependency_paths(edges), {
            "a": {"b": ["a", "b"], "c": ["a", "b", "c"]},
            "b": {"c": ["b", "c"]},
            "c": {},
        })
