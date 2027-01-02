"""Static ownership regression checks for the shared 3D object contracts.

Run from repository root:
    python -m unittest discover -s Applications/Triangles/tests -p 'test_object_definition_ownership.py'
These checks do not replace browser, Gallery, OBS, or visual parity tests.
"""
import json
import re
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
RUNTIME = SRC / "components" / "runtime"


class ObjectDefinitionOwnershipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.definitions = (RUNTIME / "object-definitions.js").read_text(encoding="utf-8")
        cls.graph = (SRC / "components" / "model" / "graph.js").read_text(encoding="utf-8")
        cls.terminal = (RUNTIME / "terminal-objects.js").read_text(encoding="utf-8")
        cls.geometry = (RUNTIME / "object-geometry.js").read_text(encoding="utf-8")
        cls.semantic = (RUNTIME / "semantic-geometry.js").read_text(encoding="utf-8")
        cls.manifest = json.loads((SRC / "manifest.json").read_text(encoding="utf-8"))["js"]

    def test_manifest_loads_contracts_before_both_renderers(self):
        owner = "components/runtime/object-definitions.js"
        self.assertEqual(self.manifest.count(owner), 1)
        for renderer in ("components/runtime/terminal-objects.js",
                         "components/runtime/semantic-geometry.js"):
            self.assertLess(self.manifest.index(owner), self.manifest.index(renderer))

    def test_shared_geometry_loads_before_artwork(self):
        owner = "components/runtime/object-definitions.js"
        helpers = "components/runtime/object-geometry.js"
        painter = "components/runtime/terminal-objects.js"
        self.assertEqual(self.manifest.count(helpers), 1)
        self.assertLess(self.manifest.index(owner), self.manifest.index(helpers))
        self.assertLess(self.manifest.index(helpers), self.manifest.index(painter))
        for symbol in ("TERMINAL_GEOMETRY", "spatialMix",
                       "terminalArcDistances", "actionSpatialPoint",
                       "objectSpatialPainter"):
            self.assertIn(symbol, self.geometry)
            self.assertNotRegex(self.terminal, r"(?m)^(?:const|function)\\s+" + symbol + r"\\b")

    def test_one_terminal_contract_owner(self):
        for name in ("REVIEWED_TERMINAL_IDENTITIES", "TERMINAL_OBJECT_CONTRACTS"):
            self.assertEqual(len(re.findall(r"\bconst\s+" + name + r"\s*=", self.definitions)), 1)
            self.assertNotRegex(self.terminal, r"\bconst\s+" + name + r"\s*=")
            self.assertNotRegex(self.semantic, r"\bconst\s+" + name + r"\s*=")

    def test_reviewed_terminal_inventory_matches_contracts(self):
        inventory = re.search(
            r"const REVIEWED_TERMINAL_IDENTITIES=Object.freeze\(\[([\s\S]*?)\]\);",
            self.definitions)
        contracts = re.search(
            r"const TERMINAL_OBJECT_CONTRACTS=Object.freeze\(\{([\s\S]*?)\}\);\s*const SEMANTIC_3D_OBJECT_CONTRACTS",
            self.definitions)
        self.assertIsNotNone(inventory)
        self.assertIsNotNone(contracts)
        identities = re.findall(r"'([^']+)'", inventory.group(1))
        keys = re.findall(r"^\s*'([^']+)'\s*:", contracts.group(1), re.MULTILINE)
        self.assertEqual(len(identities), len(set(identities)))
        self.assertEqual(set(identities), set(keys))
        self.assertEqual(len(identities), 27)

    def test_semantic_contracts_are_not_excluded_by_clickability(self):
        for name in ("root", "Thoughts", "Feelings", "Behaviours", "Ought", "Is", "Want", "Valence", "Dominance", "Arousal", "Intentional", "Habitual", "Reactive"):
            self.assertRegex(self.definitions, r"(?m)^\s*" + name + r":Object\.freeze\(")
        self.assertIn("SEMANTIC_3D_OBJECT_CONTRACTS", self.definitions)
        self.assertIn("OBJECT_3D_DEFINITIONS", self.definitions)
        self.assertIn("function object3DDefinition(identity)", self.definitions)

    def test_all_graph_objects_have_one_canonical_contract(self):
        graph = re.search(r"const data\\s*=\\s*(\\{[\\s\\S]*?\\n\\});", self.graph)
        self.assertIsNotNone(graph)
        data = json.loads(graph.group(1))
        identities = set(data)
        for record in data.values():
            identities.update(record.get("nodes", []))
        terminal = re.search(
            r"const TERMINAL_OBJECT_CONTRACTS=Object.freeze\\(\\{([\\s\\S]*?)\\}\\);\\s*const SEMANTIC_3D_OBJECT_CONTRACTS",
            self.definitions)
        semantic = re.search(
            r"const SEMANTIC_3D_OBJECT_CONTRACTS=Object.freeze\\(\\{([\\s\\S]*?)\\}\\);\\s*const OBJECT_3D_DEFINITIONS",
            self.definitions)
        self.assertIsNotNone(terminal)
        self.assertIsNotNone(semantic)
        terminal_keys = re.findall(r"^\\s*'([^']+)'\\s*:Object\\.freeze\\(", terminal.group(1), re.M)
        semantic_keys = re.findall(r"^\\s*([A-Za-z]+):Object\\.freeze\\(", semantic.group(1), re.M)
        all_keys = terminal_keys + semantic_keys
        self.assertEqual(len(all_keys), len(set(all_keys)))
        self.assertEqual(set(all_keys), identities)
        self.assertIn("root", semantic_keys)

    def test_inventory_includes_graph_identities_and_marks_gaps(self):
        self.assertIn("function object3DInventory()", self.definitions)
        self.assertIn("Object.entries(data)", self.definitions)
        self.assertIn("function object3DRecord(identity)", self.definitions)
        self.assertIn("reviewed:Boolean(contract)", self.definitions)
        self.assertIn("renderOwner:", self.definitions)
        self.assertIn("identity==='root'?'geometry.js'", self.definitions)

    def test_shared_xyz_painter_has_single_owner(self):
        self.assertIn("function objectSpatialPainter(", self.geometry)
        self.assertNotIn("function terminalSpatialPainter(", self.terminal)
        self.assertNotIn("function objectSpatialPainter(", self.terminal)
        self.assertIn("objectSpatialPainter(", self.terminal)
        self.assertIn("objectSpatialPainter(", self.semantic)
        self.assertNotIn("terminalSpatialPainter(", self.semantic)

    def test_visual_dispatch_unchanged_during_contract_migration(self):
        self.assertIn("function reviewedTerminalGlyph(", self.terminal)
        self.assertIn("objectSpatialPainter(", self.terminal)
        self.assertIn("function terminalGlyph(", self.terminal)
        self.assertIn("function semanticScene(", self.semantic)
        self.assertIn("function drawAny(", self.semantic)


if __name__ == "__main__":
    unittest.main()
