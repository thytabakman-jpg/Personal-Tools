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


    def test_explicit_math_is_not_reference_link(self):
        source = "\n".join([
            r"Math \(B[s][i:j] = A[t][p:q]\) [visible](tool.md)",
            r"\[B[s][i:j]\] [real][ref]",
            r"\(unmatched [still visible](tool.md)",
            r"[missing][unknown]",
            "[ref]: tool.md",
        ])
        result = static_source_relationships({"index.md": source, "tool.md": ""})
        self.assertEqual([(r["line"], r["target"]) for r in result["references"]],
                         [(1, "tool.md"), (2, "tool.md"), (3, "tool.md")])
        self.assertEqual([(r["line"], r["token"]) for r in result["unresolved"]],
                         [(4, "unknown")])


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

    def test_relative_namespace_members(self):
        result = static_source_relationships({
            'pkg/caller.py': 'from .subpkg import child, missing\n',
            'pkg/subpkg/child.py': '',
        })
        self.assertEqual([(x['target'], x['token']) for x in result['references']],
                         [('pkg/subpkg/child.py', '.subpkg.child')])
        self.assertEqual([x['token'] for x in result['unresolved']], ['.subpkg.missing'])

    def test_relative_regular_package_and_member(self):
        result = static_source_relationships({
            'pkg/caller.py': 'from .subpkg import child, symbol\n',
            'pkg/subpkg/__init__.py': '', 'pkg/subpkg/child.py': '',
        })
        self.assertEqual({x['target'] for x in result['references']},
                         {'pkg/subpkg/__init__.py', 'pkg/subpkg/child.py'})
        self.assertFalse(result['unresolved'])

    def test_relative_package_symbol_and_initializer(self):
        result = static_source_relationships({
            'pkg/caller.py': 'from . import symbol\n',
            'pkg/__init__.py': 'from . import child\n',
            'pkg/child.py': '',
        })
        self.assertEqual({(x['source'], x['target']) for x in result['references']},
                         {('pkg/caller.py', 'pkg/__init__.py'),
                          ('pkg/__init__.py', 'pkg/child.py')})
        self.assertFalse(result['unresolved'])

    def test_relative_parent_and_direct_module(self):
        result = static_source_relationships({
            'pkg/sub/caller.py': 'from .. import sibling\nfrom ..sibling import symbol\n',
            'pkg/sibling.py': '',
        })
        self.assertEqual([x['target'] for x in result['references']], ['pkg/sibling.py'] * 2)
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

    def test_inline_markdown_titles_and_target_identity(self):
        source = "\n".join([
            '[ordinary](tool.md)',
            '[double](tool.md "title")',
            "[single](tool.md 'title')",
            '[parentheses](tool.md (title))',
            '[spaces](<tool with spaces.md> "a title")',
            '[missing](missing.md "title")',
            '[external](https://example.com "title")',
            '![image](tool.md "title")',
            '`[code](tool.md "title")`',
            '[invalid](tool.md unquoted title)',
        ])
        result = static_source_relationships({'index.md': source, 'tool.md': '', 'tool with spaces.md': ''})
        self.assertEqual([(r['line'], r['target']) for r in result['references']],
                         [(1, 'tool.md'), (2, 'tool.md'), (3, 'tool.md'), (4, 'tool.md'),
                          (5, 'tool with spaces.md')])
        self.assertEqual([(r['line'], r['token']) for r in result['unresolved']],
                         [(6, 'missing.md')])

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


class ArchitectureClosureRegressionTests(unittest.TestCase):
    def test_each_null_output_blocks_false_closure(self):
        from Tools.architect import REQUIRED_OUTPUTS, run_architecture_analysis
        for key in REQUIRED_OUTPUTS:
            with self.subTest(key=key):
                row = dict.fromkeys(REQUIRED_OUTPUTS, [])
                row[key] = None
                result = run_architecture_analysis({}, {}, analyze_architecture=lambda *_: row)
                self.assertEqual(result["status"], "OPEN")
                self.assertEqual(result["blocker"], "ARCHITECTURE_OUTPUT_NULL:" + key)

    def test_known_empty_output_and_explicit_boundaries(self):
        from Tools.architect import REQUIRED_OUTPUTS, run_architecture_analysis
        for boundary, expected in (([], "RELATIVE_CLOSE"), (["OPEN"], "OPEN"),
                                   (["BLOCKED"], "BLOCKED"), (["CONFLICT"], "CONFLICT")):
            row = dict.fromkeys(REQUIRED_OUTPUTS, [])
            row["OpenConflictBlocked"] = boundary
            self.assertEqual(run_architecture_analysis({}, {}, analyze_architecture=lambda *_: row)["status"], expected)
            if expected in ("BLOCKED", "CONFLICT"):
                row["Coverage"] = None
                self.assertEqual(run_architecture_analysis({}, {}, analyze_architecture=lambda *_: row)["status"], expected)

    def test_exception_outside_frozen_inventory_blocks_before_analyzer(self):
        from Tools.architect import UNIT_JOB_PURITY, run_architecture_analysis
        def forbidden(*_):
            self.fail("Invalid contract reached analyzer")
        result = run_architecture_analysis({}, {"ExpectedUnitIds": ["a"], "UnitJobExceptions": ["b"]},
            analyze_architecture=forbidden, protected_constraints=[UNIT_JOB_PURITY])
        self.assertEqual(result["status"], "BLOCKED")

    def test_unknown_inventory_waiver_must_refer_to_reported_unit(self):
        from Tools.architect import REQUIRED_OUTPUTS, UNIT_JOB_PURITY, run_architecture_analysis
        row = dict.fromkeys(REQUIRED_OUTPUTS, [])
        row.update(UnitJobState={"a": "job"}, UnitJobEvidence="fixture")
        result = run_architecture_analysis({}, {"UnitJobExceptions": ["b"]},
            analyze_architecture=lambda *_: row, protected_constraints=[UNIT_JOB_PURITY])
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["blocker"], "ARCHITECTURE_UNIT_JOB_EXCEPTIONS_OUTSIDE_INVENTORY")
        row["UnitJobState"] = {"a": []}
        result = run_architecture_analysis({}, {"ExpectedUnitIds": ["a"], "UnitJobExceptions": ["a"]},
            analyze_architecture=lambda *_: row, protected_constraints=[UNIT_JOB_PURITY])
        self.assertEqual(result["status"], "RELATIVE_CLOSE")


class HierarchyAuditTests(unittest.TestCase):
    def review(self, alignment=True, disposition="RETAIN", basis="b1"):
        from Tools.architect import HierarchyReview
        return HierarchyReview(basis, "job", disposition, "observed evidence", alignment)

    def test_missing_grandchild_propagates_to_ancestors(self):
        from Tools.architect import audit_hierarchy
        parents = {"root": None, "folder": "root", "file": "folder"}
        result = audit_hierarchy(basis="b1", parents=parents,
            reviews={"root": self.review(None), "folder": self.review()}, inventory_complete=True)
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["open_units"], ("file",))
        self.assertFalse(result["units"]["root"]["subtree_review_complete"])
        self.assertFalse(result["units"]["folder"]["subtree_review_complete"])
        self.assertTrue(result["units"]["root"]["local_review_complete"])
        self.assertEqual(result["coverage"]["reviewed"], 2)

    def test_full_review_not_semantic_closure(self):
        from Tools.architect import audit_hierarchy
        parents = {"r": None, "a": "r", "b": "a"}
        reviews = {"r": self.review(None), "a": self.review(False, "MOVE"), "b": self.review()}
        result = audit_hierarchy(basis="b1", parents=parents, reviews=reviews, inventory_complete=True)
        self.assertEqual(result["status"], "REVIEWED_WITH_FINDINGS")
        self.assertEqual(result["finding_units"], ("a",))
        self.assertIn("PARENT_MISALIGNMENT_DECLARED", result["units"]["a"]["findings"])
        self.assertEqual(result["semantic_adequacy"], "OPEN")
        self.assertEqual(audit_hierarchy(basis="b1", parents=parents, reviews=reviews)["status"], "OPEN")
        reviews["a"] = self.review()
        self.assertEqual(audit_hierarchy(basis="b1", parents=parents, reviews=reviews, inventory_complete=True)["status"], "REVIEWED_IN_DECLARATIONS")

    def test_unknown_alignment_and_basis_drift_and_investigation(self):
        from Tools.architect import audit_hierarchy
        parents = {"r": None, "a": "r", "b": "r", "c": "r"}
        reviews = {"r": self.review(None), "a": self.review(None),
                   "b": self.review(basis="stale"), "c": self.review(disposition="INVESTIGATE")}
        result = audit_hierarchy(basis="b1", parents=parents, reviews=reviews, inventory_complete=True)
        self.assertEqual(result["open_units"], ("a", "b", "c"))
        self.assertEqual(result["coverage"]["reviewed"], 1)
        self.assertFalse(result["finding_units"])

    def test_invalid_hierarchy_and_reviews(self):
        from Tools.architect import audit_hierarchy, HierarchyReview
        for parents in ({}, {"a": None, "b": None}, {"r": None, "x": "missing"},
                        {"r": None, "a": "b", "b": "a"}, {"r": None, "a": "a"}):
            with self.subTest(parents=parents), self.assertRaises(ValueError):
                audit_hierarchy(basis="b1", parents=parents, reviews={})
        for reviews in ({"unknown": self.review()}, {"r": self.review()},
                        {"r": HierarchyReview("b1", "job", "RETAIN", "")},
                        {"r": HierarchyReview("b1", "job", "CREATE", "ref")}):
            with self.subTest(reviews=reviews), self.assertRaises(ValueError):
                audit_hierarchy(basis="b1", parents={"r": None}, reviews=reviews)

    def test_exhaustive_coverage_against_independent_descendant_oracle(self):
        from Tools.architect import audit_hierarchy
        from itertools import product
        nodes = ("r", "a", "b", "c", "d")
        parents = {"r": None, "a": "r", "b": "r", "c": "a", "d": "c"}
        def descends(unit, ancestor):
            while unit is not None:
                if unit == ancestor:
                    return True
                unit = parents[unit]
            return False
        for flags in product((False, True), repeat=len(nodes)):
            observed = {n for n, flag in zip(nodes, flags) if flag}
            reviews = {n: self.review(None if n == "r" else True) for n in observed}
            result = audit_hierarchy(basis="b1", parents=parents, reviews=reviews, inventory_complete=True)
            for n in nodes:
                descendants = {u for u in nodes if descends(u, n)}
                row = result["units"][n]
                self.assertEqual(row["subtree_units"], len(descendants))
                self.assertEqual(row["subtree_reviewed"], len(descendants & observed))
                self.assertEqual(row["subtree_review_complete"], descendants <= observed)
            self.assertEqual(result["coverage"]["review_complete_on_declared_basis"], all(flags))

    def test_deep_hierarchy_is_iterative(self):
        from Tools.architect import audit_hierarchy
        parents = {str(i): None if i == 0 else str(i-1) for i in range(5000)}
        result = audit_hierarchy(basis="b1", parents=parents, reviews={"0": self.review(None)})
        self.assertEqual(result["units"]["0"]["subtree_units"], 5000)
        self.assertEqual(result["coverage"]["reviewed"], 1)
