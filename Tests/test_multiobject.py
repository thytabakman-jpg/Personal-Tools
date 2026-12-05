import unittest
from Tools.multiobject import run_multiobject

class MultiObjectTests(unittest.TestCase):
    def test_entrypoint_imports(self):
        self.assertTrue(callable(run_multiobject))


class MultiObjectContractTests(unittest.TestCase):
    def test_all_three_node_reference_graphs(self):
        from itertools import product
        from Tools.multiobject import FrozenObject, DeclaredReferenceProvider
        ids = ("a", "b", "c")
        for edges in product((False, True), repeat=9):
            objects = tuple(FrozenObject(n, "node", "graph", "declared edges",
                dependencies=tuple(m for j,m in enumerate(ids) if edges[3*i+j]))
                for i,n in enumerate(ids))
            provider = DeclaredReferenceProvider(objects, {n:"fixture" for n in ids})
            r = run_multiobject(objects, provider)
            self.assertEqual(r.status, "CLOSED_RELATIVE", (edges, r.blocker))
            expected = {(n,m) for i,n in enumerate(ids) for j,m in enumerate(ids) if edges[3*i+j]}
            self.assertEqual({f.grounds for f in r.state.joint_route.findings
                              if f.relation_type == "DECLARED_REFERENCE"}, expected)
            self.assertEqual(len(r.state.pair_routes), 3)
            self.assertTrue(all(x.status == "PAIRWISE_RECOVERABLE" for x in r.state.residuals))

    def test_same_id_different_claim_and_low_arity_residual_are_open(self):
        from Tools.multiobject import (FrozenObject, DeclaredReferenceProvider, RouteResult,
            RelationFinding, ResidualJudgment, ReconciledFinding)
        objects = tuple(FrozenObject(n, "node", "graph", "relations") for n in ("a", "b", "c"))
        class Provider(DeclaredReferenceProvider):
            higher = False
            def joint(self, objects, *, route_id):
                return RouteResult(route_id, "FULL_JOINT", ("a", "b", "c"),
                    (RelationFinding("same", ("a", "b"), "R", ("first",)),), isolation_receipt="fixture")
            def pair(self, left, right, *, route_id):
                support = (left.object_id, right.object_id)
                findings = (RelationFinding("same", support, "R", ("second",)),) if support == ("a", "b") else ()
                return RouteResult(route_id, "PAIR", support, findings, isolation_receipt="fixture")
            def challenge_reducibility(self, *args):
                return (ResidualJudgment("same", "HIGHER_ORDER_RESIDUAL" if self.higher else "PAIRWISE_RECOVERABLE"),)
            def reconcile(self, *args):
                return (ReconciledFinding("same", "CONVERGENT"),)
        p = Provider(objects, {n.object_id:"fixture" for n in objects})
        r = run_multiobject(objects, p)
        self.assertEqual((r.status, r.blocker), ("OPEN", "MULTIOBJECT_FINDING_ID_CONFLICT:same"))
        p.higher = True
        r = run_multiobject(objects, p)
        self.assertEqual((r.status, r.blocker), ("OPEN", "MULTIOBJECT_HIGHER_ORDER_SUPPORT_INSUFFICIENT"))
