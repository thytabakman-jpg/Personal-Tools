"""Cross-artifact integrity checks for the Pedagogy source/test/spec package."""
import ast
import re
import unittest
from pathlib import Path

from Tools import pedagogy

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / 'Documentation' / 'Tool Specifications' / 'Pedagogy Specification.md'
FOCUSED_TEST_PATH = ROOT / 'Tests' / 'test_pedagogy.py'
SPEC = SPEC_PATH.read_text(encoding='utf-8')


class PedagogyPackageTests(unittest.TestCase):
    def test_specification_version_and_inventory_match_implementation(self):
        self.assertIn('Version: 1.10 |', SPEC)
        self.assertIn('Explicit output-format preservation', SPEC)
        self.assertIn('106 named dimensions across 13 families', SPEC)
        self.assertEqual(len(pedagogy.ATLAS), 13)
        self.assertEqual(len(pedagogy.DIMENSIONS), 106)

    def test_documented_api_is_executable(self):
        names = ('review_dimensions', 'regular_hues', 'offset_hues', 'contrast_ratio',
                 'contrast_assessment', 'srgb_to_oklab', 'srgb_to_oklch',
                 'perceptual_distance', 'palette_report', 'recommend_design', 'review_population',
                 'review_learning_object', 'representation_candidates', 'oklch_candidate',
                 'composite_srgb', 'review_palette_roles', 'inspect_svg',
                 'review_palette_collection', 'sample_gradient_contrast', 'review_svg_layout',
                 'bound_gradient_contrast', 'compare_outcome_intervals',
                 'review_learning_collection', 'affected_learning_objects', 'review_representation_bridges',
                 'capability_guide', 'review_instructional_alignment', 'review_ai_research', 'review_discriminating_probes')
        implementation_section = SPEC.split('## 10. Implementation correspondence', 1)[1].split('## 11.', 1)[0]
        for name in names:
            with self.subTest(name=name):
                self.assertTrue(callable(getattr(pedagogy, name, None)))
                self.assertIn(name, implementation_section)

    def test_specification_links_resolve(self):
        links = dict(re.findall(r'\[(Native module|Focused tests|Package integration tests)\]\(([^)]+)\)', SPEC))
        self.assertEqual(set(links), {'Native module', 'Focused tests', 'Package integration tests'})
        for label, target in links.items():
            with self.subTest(label=label):
                self.assertTrue((SPEC_PATH.parent / target).resolve().is_file())
        visual_spec_path = SPEC_PATH.parent.parent / 'Visual Output Specification v1.0.md'
        self.assertTrue(visual_spec_path.is_file())
        visual_spec = visual_spec_path.read_text(encoding='utf-8')
        self.assertIn('Inline SVG delivery contract', visual_spec)
        self.assertIn('Do not substitute image generation', visual_spec)

    def test_focused_test_count_matches_specification(self):
        tree = ast.parse(FOCUSED_TEST_PATH.read_text(encoding='utf-8'))
        suite = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == 'PedagogyTests')
        count = sum(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith('test_')
                    for node in suite.body)
        self.assertEqual(count, 14)
        self.assertIn('14 focused tests passed', SPEC)


if __name__ == '__main__':
    unittest.main()
