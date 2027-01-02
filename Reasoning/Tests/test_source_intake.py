import unittest
from Core.source_intake import classify_target, extract_javascript_references
from Tools.architect import static_source_relationships


class SourceIntakeTests(unittest.TestCase):
    def test_comment_and_string_are_not_imports(self):
        result = extract_javascript_references({
            'main.js': '// import "./fake.js"\nconst s = "require(\'./fake.js\')";\nimport "./real.js";',
            'fake.js': '', 'real.js': '',
        })
        self.assertEqual([r['target'] for r in result['references']], ['real.js'])

    def test_relative_import_export_require_and_dynamic_literal(self):
        sources = {
            "src/main.js": (
                "import './a.js';\n"
                "export {x} from './b.js';\n"
                "const c = require('./c');\n"
                "const d = import('./d.js');\n"
            ),
            "src/a.js": "", "src/b.js": "", "src/c.js": "", "src/d.js": "",
        }
        result = extract_javascript_references(sources)
        self.assertEqual({r["target"] for r in result["references"]},
                         {"src/a.js", "src/b.js", "src/c.js", "src/d.js"})
        self.assertEqual(result["unresolved"], [])

    def test_native_architect_uses_javascript_edges(self):
        result = static_source_relationships({
            'src/main.js': "import './neuron.js';",
            'src/neuron.js': '',
        })
        self.assertTrue(any(row['target'] == 'src/neuron.js'
                            for row in result['references']))
        self.assertFalse(any(row.get('reason') == 'UNSUPPORTED_SOURCE_FORMAT'
                             for row in result['unresolved']))

    def test_outside_basis_is_not_broken(self):
        result = extract_javascript_references({"src/main.js": "import './absent.js';"})
        self.assertEqual(result["unresolved"][0]["reason"],
                         "JS_MODULE_OUTSIDE_SELECTED_BASIS")

    def test_classification_does_not_invent_render_evidence(self):
        result = classify_target("Applications/Triangles/src/components/runtime/neuron.js")
        self.assertEqual(result["kind"], "javascript_source")
        self.assertEqual(result["render_evidence"], "OPEN")


if __name__ == "__main__":
    unittest.main()
