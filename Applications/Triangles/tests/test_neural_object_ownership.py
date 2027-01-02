"""Neural reference migration: verify unique owner and load ordering."""
import json
import re
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
RUNTIME = SRC / "components" / "runtime"


class NeuralObjectOwnershipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.art = (RUNTIME / "neural-object.js").read_text(encoding="utf-8")
        cls.definitions = (RUNTIME / "object-definitions.js").read_text(encoding="utf-8")
        cls.terminal = (RUNTIME / "object-rendering.js").read_text(encoding="utf-8")
        cls.manifest = json.loads((SRC / "manifest.json").read_text(encoding="utf-8"))["js"]

    def test_neural_art_has_one_owner(self):
        self.assertIn("function paintNeuralObject(state)", self.art)
        self.assertNotIn("function paintNeuralObject(", self.terminal)
        self.assertIn("case 'Neural':paintNeuralObject(state);return true;", self.definitions)
        self.assertEqual(self.art.count("const dendrites="), 1)
        self.assertNotIn("const dendrites=", self.terminal)

    def test_art_loaded_after_geometry_before_dispatch(self):
        art = "components/runtime/neural-object.js"
        self.assertEqual(self.manifest.count(art), 1)
        self.assertLess(self.manifest.index("components/runtime/object-geometry.js"), self.manifest.index(art))
        self.assertLess(self.manifest.index(art), self.manifest.index("components/runtime/object-rendering.js"))

    def test_biological_geometry_and_pulse_contract(self):
        for token in ("const soma=", "const dendrites=", "art.ellipsoid(",
                      "const hillock=", "const axon=", "terminalArcDistances(axon)",
                      "const terminal=", "actionSpatialPoint(axon,axonDistances,pulse)",
                      "Soma · dendrites", "Myelinated axon"):
            self.assertIn(token, self.art)
        self.assertIn("spatialLine(branch[j-1],branch[j]", self.art)
        self.assertIn("const sheath=[p,...axon.filter(", self.art)


if __name__ == "__main__":
    unittest.main()
