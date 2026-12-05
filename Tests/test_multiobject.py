import unittest
from Tools.multiobject import run_multiobject

class MultiObjectTests(unittest.TestCase):
    def test_entrypoint_imports(self):
        self.assertTrue(callable(run_multiobject))
