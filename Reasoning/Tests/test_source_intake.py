import unittest
from Core.source_intake import classify_target, extract_javascript_references


class SourceIntakeTests(unittest.TestCase):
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
