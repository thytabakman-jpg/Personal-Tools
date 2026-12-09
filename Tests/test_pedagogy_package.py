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
        self.assertIn('Version: 1.3 |', SPEC)
        self.assertIn('106 named dimensions across 13 families', SPEC)
        self.assertEqual(len(pedagogy.ATLAS), 13)
        self.assertEqual(len(pedagogy.DIMENSIONS), 106)

    def test_documented_api_is_executable(self):
        names = ('review_dimensions', 'regular_hues', 'offset_hues', 'contrast_ratio',
                 'contrast_assessment', 'srgb_to_oklab', 'srgb_to_oklch',
                 'perceptual_distance', 'palette_report', 'recommend_design', 'review_population')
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

    def test_focused_test_count_matches_specification(self):
        tree = ast.parse(FOCUSED_TEST_PATH.read_text(encoding='utf-8'))
        suite = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == 'PedagogyTests')
        count = sum(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith('test_')
                    for node in suite.body)
        self.assertEqual(count, 14)
        self.assertIn('14 focused tests passed', SPEC)


if __name__ == '__main__':
    unittest.main()
