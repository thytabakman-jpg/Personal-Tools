"""Regression tests for Goal's AI-facing capability discovery."""
import unittest
from Tools import goal


class GoalCapabilityGuideTests(unittest.TestCase):
    EXPECTED = {"recover", "distinguish", "decompose", "disambiguate", "preserve", "formalize"}

    def test_all_six_lenses_are_discoverable(self):
        guide = goal.goal_capability_guide()
        self.assertEqual(set(guide), self.EXPECTED)
        self.assertEqual(len(guide), 6)

    def test_each_operation_names_a_real_native_interface(self):
        for row in goal.goal_capability_guide().values():
            self.assertTrue(row["operations"])
            for name in row["operations"]:
                self.assertTrue(callable(getattr(goal, name, None)), name)

    def test_each_lens_has_inputs_outputs_boundaries_and_practice(self):
        for key, row in goal.goal_capability_guide().items():
            for field in ("purpose", "when", "inputs", "returns", "boundary", "practice", "self_check"):
                self.assertIsInstance(row[field], str, (key, field))
                self.assertTrue(row[field].strip(), (key, field))

    def test_selected_lens_matches_full_inventory(self):
        all_rows = goal.goal_capability_guide()
        self.assertEqual(goal.goal_capability_guide("decompose"), {"decompose": all_rows["decompose"]})

    def test_unknown_lens_fails_closed(self):
        for value in ("", "recover_goal", "planning", 1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                goal.goal_capability_guide(value)

    def test_results_are_fresh_and_do_not_mutate_the_guide(self):
        first = goal.goal_capability_guide("recover")
        first["recover"]["purpose"] = "tampered"
        second = goal.goal_capability_guide("recover")
        self.assertNotEqual(second["recover"]["purpose"], "tampered")

    def test_guide_does_not_impose_a_mandatory_sequence(self):
        for row in goal.goal_capability_guide().values():
            self.assertNotIn("required_sequence", row)
            self.assertNotIn("next_required_operation", row)


    def test_every_task_facing_public_operation_is_discoverable(self):
        import ast
        from pathlib import Path
        source = Path(goal.__file__).read_text(encoding="utf-8")
        tree = ast.parse(source)
        public = {node.name for node in tree.body
                  if isinstance(node, ast.FunctionDef) and not node.name.startswith("_")}
        public.discard("goal_capability_guide")  # the index documents itself as the discovery API
        exposed = {name for row in goal.goal_capability_guide().values()
                   for name in row["operations"]}
        self.assertEqual(public, exposed)

    def test_configured_boundaries_and_dependency_basis_are_discoverable(self):
        guide = goal.goal_capability_guide()
        exposed = {name for row in guide.values() for name in row["operations"]}
        self.assertTrue({"recover_goal_configured", "recover_goal_frame_configured",
                         "goal_dependency_basis"} <= exposed)


if __name__ == "__main__":
    unittest.main()
