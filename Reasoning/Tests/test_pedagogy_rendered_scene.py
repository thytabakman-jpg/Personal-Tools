import unittest
from Tools.pedagogy import review_task


class RenderedSceneReviewTests(unittest.TestCase):
    def test_measured_scene_without_svg(self):
        result = review_task(
            basis="commit:scene:camera:viewport",
            kind="rendered_scene",
            full=False,
            scene={
                "expected": ("front", "side"),
                "observations": {
                    "front": {"basis": "commit:scene:camera:viewport", "metrics": {"overflow": 0}},
                    "side": {"basis": "commit:scene:camera:viewport", "metrics": {"overflow": 0}},
                },
                "upper_bounds": {"overflow": 0},
            },
        )
        self.assertEqual(result["results"]["scene_trace"]["status"], "PASS_RELATIVE")
        self.assertEqual(result["status"], "OPEN")
        self.assertIn("scene_semantic_review", result["missing_evidence"])
        self.assertNotIn("svg_source", result["missing_evidence"])

    def test_missing_frames_are_open(self):
        result = review_task(basis="rev:scene", kind="rendered_scene", full=False)
        self.assertIn("scene_frames", result["missing_evidence"])

    def test_stale_basis_does_not_pass(self):
        result = review_task(
            basis="new-revision", kind="rendered_scene", full=False,
            scene={"expected": ("frame",), "observations": {
                "frame": {"basis": "old-revision", "metrics": {"overflow": 0}}},
                "upper_bounds": {"overflow": 0}},
        )
        self.assertEqual(result["results"]["scene_trace"]["status"], "OPEN")


if __name__ == "__main__":
    unittest.main()
