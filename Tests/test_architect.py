import unittest
from Tools.architect import cyclic_components, declared_dependency_paths, static_source_relationships

class ArchitectTests(unittest.TestCase):
    def test_acyclic_graph(self):
        self.assertFalse(cyclic_components({"a": ["b"], "b": []}))

    def test_cycle_detected(self):
        self.assertTrue(cyclic_components({"a": ["b"], "b": ["a"]}))

    def test_reuses_one_shot_adjacency_across_all_roots(self):
        edges = {"a": iter(("b",)), "b": iter(("c",)), "c": iter(())}
        self.assertEqual(declared_dependency_paths(edges), {
            "a": {"b": ["a", "b"], "c": ["a", "b", "c"]},
            "b": {"c": ["b", "c"]},
            "c": {},
        })

    def test_only_matching_bare_fence_closes_code(self):
        source = "\n".join([
            "~~~~md", "~~~", "~~~~ still code", " ```", "[not visible](tool.md)",
            "  ~~~~~  \t", "[visible](tool.md)", "```lang", "``` example",
            "[not visible](tool.md)", "```", "[visible again](tool.md)",
        ])
        result = static_source_relationships({"index.md": source, "tool.md": ""})
        self.assertEqual([(r["line"], r["target"]) for r in result["references"]],
                         [(7, "tool.md"), (12, "tool.md")])
        self.assertFalse(result["unresolved"])

    def test_invalid_backtick_info_does_not_open_fence(self):
        result = static_source_relationships({
            "index.md": "```lang`\n[visible](tool.md)",
            "tool.md": "",
        })
        self.assertEqual([r["line"] for r in result["references"]], [2])
