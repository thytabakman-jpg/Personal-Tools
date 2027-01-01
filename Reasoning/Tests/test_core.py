import unittest
from Core.core import recurrence_engine_for

class CoreTests(unittest.TestCase):
    def test_recurrence_identity(self):
        self.assertEqual(recurrence_engine_for("GOAL"), "HF002")
        self.assertEqual(recurrence_engine_for("HF002"), "SELF")
