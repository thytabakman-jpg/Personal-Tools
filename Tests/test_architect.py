import unittest
from Tools.architect import cyclic_components

class ArchitectTests(unittest.TestCase):
    def test_acyclic_graph(self):
        self.assertFalse(cyclic_components({"a": ["b"], "b": []}))

    def test_cycle_detected(self):
        self.assertTrue(cyclic_components({"a": ["b"], "b": ["a"]}))
