import unittest
from itertools import combinations
from Tools.architect import OwnershipClaim, audit_declared_ownership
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


class OwnershipAuditTests(unittest.TestCase):
    def claim(self, job, actor, role, ref="record", basis="v2"):
        return OwnershipClaim(job, basis, actor, role, ref)

    def test_roles_drift_and_distinct_conflicts(self):
        claims = [
            self.claim("comparison", "spec", "OWNER"),
            self.claim("comparison", "spec", "OWNER", ref="second record"),
            self.claim("comparison", "tester", "REVIEWER"),
            self.claim("fixtures", "tester", "PROVIDER"),
            self.claim("fixtures", "old", "OWNER", basis="v1"),
            self.claim("coverage", "producer", "OWNER"),
            self.claim("coverage", "analyzer", "OWNER"),
            self.claim("unselected", "other", "OWNER"),
        ]
        r = audit_declared_ownership(basis="v2", obligations=("coverage", "fixtures", "comparison"),
                                     claims=iter(claims))
        self.assertEqual(r["status"], "CONFLICT")
        self.assertEqual(r["obligations"]["comparison"]["owner_ids"], ("spec",))
        self.assertEqual(len(r["obligations"]["comparison"]["claims"]), 3)
        self.assertEqual(r["obligations"]["fixtures"]["status"], "OWNER_OPEN")
        self.assertEqual(r["obligations"]["coverage"]["owner_ids"], ("analyzer", "producer"))
        self.assertEqual(tuple(reason for reason, _ in r["ignored_claims"]),
                         ("BASIS_MISMATCH", "OUTSIDE_DECLARED_SCOPE"))
        self.assertEqual(r["authority_status"], "OPEN")
        self.assertEqual(r["inventory_completeness"], "OPEN")

    def test_subset_oracle(self):
        duties = ("contract", "coverage")
        fixtures = (
            self.claim("contract", "A", "OWNER"),
            self.claim("contract", "A", "OWNER", ref="second evidence"),
            self.claim("coverage", "A", "PROVIDER"),
            self.claim("coverage", "B", "OWNER"),
            self.claim("coverage", "C", "OWNER"),
            self.claim("coverage", "D", "OWNER", basis="v1"),
        )
        for n in range(len(fixtures) + 1):
            for rows in combinations(fixtures, n):
                expected = {
                    "contract": int(fixtures[0] in rows or fixtures[1] in rows),
                    "coverage": int(fixtures[3] in rows) + int(fixtures[4] in rows),
                }
                r = audit_declared_ownership(basis="v2", obligations=reversed(duties),
                                             claims=reversed(rows))
                count = max(expected.values())
                expected_status = ("CONFLICT" if count > 1 else "OPEN" if 0 in expected.values()
                                   else "RESOLVED_IN_DECLARATIONS")
                self.assertEqual(r["status"], expected_status, rows)
                for k in duties:
                    self.assertEqual(len(r["obligations"][k]["owner_ids"]), expected[k])

    def test_obligation_and_claim_admission(self):
        with self.assertRaisesRegex(ValueError, "UNIQUE_OWNERSHIP_OBLIGATIONS_REQUIRED"):
            audit_declared_ownership(basis="v2", obligations=(), claims=())
        with self.assertRaisesRegex(ValueError, "OWNERSHIP_CLAIM_INVALID"):
            audit_declared_ownership(basis="v2", obligations=("x",),
                                      claims=(self.claim("x", "Someone", "UNKNOWN_ROLE"),))


class ReferenceScannerRegressionTests(unittest.TestCase):
    def test_namespace_members(self):
        result = static_source_relationships({
            'Tests/test_math.py': 'from Tools import show_me_the_math as sm, missing\n',
            'Tools/show_me_the_math.py': '',
        })
        self.assertEqual([(x['target'], x['token']) for x in result['references']],
                         [('Tools/show_me_the_math.py', 'Tools.show_me_the_math')])
        self.assertEqual([x['token'] for x in result['unresolved']], ['Tools.missing'])

    def test_regular_package_and_member(self):
        result = static_source_relationships({
            'pkg/__init__.py': '', 'pkg/child.py': '',
            'caller.py': 'from pkg import child, symbol\n',
        })
        self.assertEqual({x['target'] for x in result['references']},
                         {'pkg/__init__.py', 'pkg/child.py'})
        self.assertFalse(result['unresolved'])

    def test_directory_links_and_unknown_targets(self):
        result = static_source_relationships({
            'README.md': '[Tools](Tools/) [file](Tools/example.py) [missing](Missing/)\n',
            'Tools/example.py': '',
        })
        self.assertEqual({(x['target'], x['kind']) for x in result['references']},
                         {('Tools', 'MARKDOWN_DIRECTORY_LINK'),
                          ('Tools/example.py', 'MARKDOWN_RELATIVE_LINK')})
        self.assertEqual([x['token'] for x in result['unresolved']], ['Missing/'])

    def test_direct_module_symbol_import(self):
        result = static_source_relationships({
            'Tools/multiobject.py': 'from Tools.architect import cyclic_components\n',
            'Tools/architect.py': '',
        })
        self.assertEqual([x['target'] for x in result['references']], ['Tools/architect.py'])
        self.assertFalse(result['unresolved'])


class ExhaustiveGraphTests(unittest.TestCase):
    def test_three_node_graphs_against_distance_oracle(self):
        from itertools import product
        nodes = ("a", "b", "c")
        for edges in product((False, True), repeat=9):
            graph = {n: [m for j,m in enumerate(nodes) if edges[3*i+j]] for i,n in enumerate(nodes)}
            dist = [[1 if edges[3*i+j] else 99 for j in range(3)] for i in range(3)]
            for k in range(3):
                for i in range(3):
                    for j in range(3):
                        dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])
            paths = declared_dependency_paths(graph)
            for i,n in enumerate(nodes):
                self.assertEqual(set(paths[n]), {m for j,m in enumerate(nodes) if i != j and dist[i][j] < 99})
                for m, path in paths[n].items():
                    self.assertEqual(len(path)-1, dist[i][nodes.index(m)])
                    self.assertTrue(all(b in graph[a] for a,b in zip(path,path[1:])))
            expected = {frozenset(m for j,m in enumerate(nodes) if dist[i][j] < 99 and dist[j][i] < 99)
                        for i in range(3) if dist[i][i] < 99}
            self.assertEqual({frozenset(c) for c in cyclic_components(graph)}, expected)


class UnitJobEvidenceTests(unittest.TestCase):
    def test_unknown_assignment_cannot_close_wrapper(self):
        from Tools.architect import REQUIRED_OUTPUTS, UNIT_JOB_PURITY, run_architecture_analysis
        for jobs in (None, [], "", "   "):
            row = {k: [] for k in REQUIRED_OUTPUTS}
            row.update(UnitJobState={"a": jobs}, UnitJobEvidence="fixture")
            r = run_architecture_analysis({}, {"ExpectedUnitIds": ["a"]},
                analyze_architecture=lambda a,c: row, protected_constraints=[UNIT_JOB_PURITY])
            self.assertEqual(r["status"], "OPEN")
            self.assertEqual(r["unresolved_units"], ("a",))

    def test_standalone_inventory_audit(self):
        from Tools.architect import audit_declared_unit_jobs
        from itertools import product
        jobs = ((), ("one",), ("one", "two"))
        for a,b in product(jobs, repeat=2):
            for exceptions in ((), ("a",), ("b",), ("a", "b")):
                expected = all(len(v)==1 or k in exceptions for k,v in {"a":a,"b":b}.items())
                r = audit_declared_unit_jobs(expected_units=("a","b"),
                    unit_jobs={"a":a,"b":b}, evidence="fixture", exceptions=exceptions)
                self.assertEqual(r["status"], "RESOLVED_IN_DECLARATIONS" if expected else "OPEN")
                self.assertEqual(r["semantic_adequacy"], "OPEN")
        self.assertEqual(audit_declared_unit_jobs(expected_units=("a","b"), unit_jobs={"a":("one",)},
            evidence="fixture")["blocker"], "ARCHITECTURE_UNIT_JOB_INVENTORY_MISMATCH")
        self.assertEqual(audit_declared_unit_jobs(expected_units=("a",), unit_jobs={"a":("one",)},
            evidence=None)["status"], "OPEN")
        with self.assertRaises(ValueError):
            audit_declared_unit_jobs(expected_units=("a",), unit_jobs={"a":("one",)},
                evidence="fixture", exceptions=("b",))
