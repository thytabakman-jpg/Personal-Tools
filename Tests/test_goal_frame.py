import unittest
from dataclasses import replace

from Tools.goal import (
    GoalAlignmentReceipt,
    GoalCandidate,
    GoalMTReceipt,
    GoalFrame,
    GoalFrameCandidate,
    GoalFrameObject,
    GoalRelationClaim,
    GoalRelationshipReceipt,
    GoalSlot,
    GoalSpineNode,
    GoalObject,
    recover_goal,
    recover_goal_frame,
    recover_goal_frame_configured,
    to_multiobject_frozen_objects,
)


def make_frame(slots, candidates, spine_nodes=(), **kwargs):
    return GoalFrame(tuple(slots), tuple(candidates), tuple(spine_nodes),
                     frame_id="fixture-frame", version="1", **kwargs)


def spine(slot_id, parent_id, node_candidate, *, evidence=("parent edge source",)):
    return GoalSpineNode(slot_id, parent_id, node_candidate, tuple(evidence))


def candidate(cid, goal=None, *, evidence=None, constraints=()):
    return GoalCandidate(
        cid,
        goal or GoalObject("bearer", "reach target", "declared scope", "verified condition"),
        tuple(constraints),
        tuple(evidence or (f"source:{cid}",)),
        True, True, True,
    )


def slot(sid, *, required=True, focal=False, separation=("independent question",),
         expected=None, partition="INDEPENDENT_SLOT", alternatives=()):
    return GoalSlot(sid, f"question:{sid}", f"authority:{sid}", required, focal,
                    partition, tuple(separation), tuple(alternatives),
                    None if expected is None else tuple(expected))


class GoalFrameRecoveryTests(unittest.TestCase):
    def test_existing_single_goal_api_is_unchanged(self):
        row = candidate("a")
        old = recover_goal([row])
        frame = make_frame((slot("one", focal=True, separation=()),),
                          (GoalFrameCandidate("one", row),))
        new = recover_goal_frame(frame)
        self.assertEqual(new.goal_recovery_status, old.status)
        self.assertEqual(new.frame_id, "fixture-frame")
        self.assertEqual(new.version, "1")
        self.assertEqual(new.active_goal, old.active_goal)
        self.assertEqual(new.status, "CLOSED_RELATIVE")

    def test_distinct_governing_questions_recover_independently(self):
        g1 = GoalObject("same bearer", "teaching role", "school A", "appointment")
        g2 = GoalObject("same bearer", "clinical role", "clinic B", "appointment")
        frame = make_frame(
            (slot("teaching", focal=True), slot("clinical")),
            (GoalFrameCandidate("teaching", candidate("a", g1)),
             GoalFrameCandidate("clinical", candidate("b", g2))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(len(result.active_goals), 2)
        self.assertEqual(result.focal_goals, (g1,))
        self.assertEqual(result.active_goal, g1)
        self.assertEqual([s.status for s in result.slots],
                         ["CLOSED_RELATIVE", "CLOSED_RELATIVE"])

    def test_identical_goal_signature_can_remain_separate_slot_claims(self):
        same = candidate("a").goal
        frame = make_frame(
            (slot("question-a", focal=True), slot("question-b")),
            (GoalFrameCandidate("question-a", candidate("a", same)),
             GoalFrameCandidate("question-b", candidate("b", same))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(len(result.active_goals), 2)
        self.assertEqual(result.active_goals, (same, same))

    def test_plural_roots_within_one_slot_remain_open(self):
        a = candidate("a")
        b = candidate("b", GoalObject("bearer", "different target", "scope", "condition"))
        result = recover_goal_frame(make_frame(
            (slot("one", focal=True, separation=()),),
            (GoalFrameCandidate("one", a), GoalFrameCandidate("one", b)),
        ))
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.slots[0].recovery.blocker, "PLURAL_GOVERNING_GOALS")
        self.assertIsNone(result.active_goal)

    def test_candidate_id_reused_across_slots_is_conflict(self):
        a = candidate("same")
        frame = make_frame(
            (slot("a"), slot("b")),
            (GoalFrameCandidate("a", a), GoalFrameCandidate("b", a)),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CONFLICT")
        self.assertIn("GOAL_CANDIDATE_ID_OR_SLOT_CONFLICT:same", result.blockers)

    def test_optional_slot_identity_conflict_does_not_block_required_root(self):
        a = candidate("shared")
        frame = make_frame(
            (slot("required"), slot("optional-a", required=False),
             slot("optional-b", required=False)),
            (GoalFrameCandidate("required", candidate("required-root")),
             GoalFrameCandidate("optional-a", a),
             GoalFrameCandidate("optional-b", a)),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.slots[0].status, "CLOSED_RELATIVE")
        self.assertEqual(result.slots[1].status, "CONFLICT")
        self.assertEqual(result.slots[2].status, "CONFLICT")

    def test_candidate_identity_conflict_does_not_erase_relationship_receipt(self):
        a = candidate("same")
        receipt = GoalRelationshipReceipt(
            "rel", "provider", "CLOSED_RELATIVE", ("run",), ("scope",), True)
        result = recover_goal_frame(make_frame(
            (slot("a"), slot("b")),
            (GoalFrameCandidate("a", a), GoalFrameCandidate("b", a)),
            relationship_receipt=receipt,
        ))
        self.assertEqual(result.goal_recovery_status, "CONFLICT")
        self.assertEqual(result.relationship_status, "CLOSED_RELATIVE")

    def test_same_slot_candidate_id_conflict_is_preserved(self):
        a = candidate("same")
        b = candidate("same", GoalObject("bearer", "other", "scope", "condition"))
        result = recover_goal_frame(make_frame(
            (slot("a", separation=()),),
            (GoalFrameCandidate("a", a), GoalFrameCandidate("a", b)),
        ))
        self.assertEqual(result.goal_recovery_status, "CONFLICT")

    def test_required_slot_blocks_frame_but_optional_slot_does_not(self):
        result = recover_goal_frame(make_frame(
            (slot("required"), slot("context", required=False)),
            (GoalFrameCandidate("required", candidate("a")),),
        ))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.slots[1].status, "OPEN")
        self.assertIn("NO_ADMISSIBLE_GOVERNING_GOAL", result.blockers)

    def test_no_required_slots_is_not_vacuously_closed(self):
        result = recover_goal_frame(make_frame(
            (slot("optional", required=False),), ()))
        self.assertEqual(result.goal_recovery_status, "NOT_REQUESTED")

    def test_empty_frame_is_not_vacuously_closed(self):
        result = recover_goal_frame(make_frame((), ()))
        self.assertEqual(result.goal_recovery_status, "NOT_REQUESTED")
        self.assertEqual(result.status, "NOT_REQUESTED")

    def test_focal_slot_must_be_required(self):
        with self.assertRaisesRegex(ValueError, "FOCAL_SLOT_MUST_BE_REQUIRED"):
            recover_goal_frame(make_frame(
                (slot("focal", focal=True, required=False),), ()))

    def test_frame_identity_and_version_are_required(self):
        malformed = GoalFrame((), (), frame_id="", version="1")
        with self.assertRaisesRegex(ValueError, "FRAME_ID_REQUIRED"):
            recover_goal_frame(malformed)

    def test_missing_separation_basis_opens_multislot_partition(self):
        result = recover_goal_frame(make_frame(
            (slot("a", separation=()), slot("b", separation=())),
            (GoalFrameCandidate("a", candidate("a")),
             GoalFrameCandidate("b", candidate("b"))),
        ))
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual([s.partition_status for s in result.slots],
                         ["PARTITION_OPEN", "PARTITION_OPEN"])
        self.assertTrue(all("SEPARATION_BASIS_MISSING" in (s.blocker or "")
                            for s in result.slots))

    def test_explicit_partition_open_preserves_alternatives(self):
        open_slot = slot("a", partition="PARTITION_OPEN",
                         alternatives=("merge with b", "retain separate root"))
        result = recover_goal_frame(make_frame(
            (open_slot,), (GoalFrameCandidate("a", candidate("a")),)))
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.slots[0].recovery.status, "CLOSED_RELATIVE")
        self.assertEqual(result.slots[0].status, "OPEN")

    def test_partition_open_without_alternatives_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "PARTITION_ALTERNATIVES_REQUIRED"):
            recover_goal_frame(make_frame(
                (slot("a", partition="PARTITION_OPEN"),), ()))

    def test_candidate_inventory_is_checked_per_slot(self):
        result = recover_goal_frame(make_frame(
            (slot("a", expected=("a", "b"), separation=()),),
            (GoalFrameCandidate("a", candidate("a")),)))
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.slots[0].recovery.coverage.missing_ids, ("b",))

    def test_focal_projection_does_not_infer_from_order(self):
        frame = make_frame(
            (slot("a"), slot("b")),
            (GoalFrameCandidate("a", candidate("a")),
             GoalFrameCandidate("b", candidate("b"))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(len(result.active_goals), 2)
        self.assertEqual(result.focal_goals, ())
        self.assertIsNone(result.active_goal)

    def test_unresolved_second_focal_slot_prevents_scalar_projection(self):
        frame = make_frame(
            (slot("a", focal=True), slot("b", focal=True)),
            (GoalFrameCandidate("a", candidate("a")),),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(len(result.focal_goals), 1)
        self.assertIsNone(result.active_goal)
        self.assertEqual(result.goal_recovery_status, "OPEN")

    def test_multiple_focal_slots_do_not_collapse_to_scalar(self):
        frame = make_frame(
            (slot("a", focal=True), slot("b", focal=True)),
            (GoalFrameCandidate("a", candidate("a")),
             GoalFrameCandidate("b", candidate("b"))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(len(result.focal_goals), 2)
        self.assertIsNone(result.active_goal)


class GoalSpineTopologyTests(unittest.TestCase):
    def test_children_are_not_root_candidates_and_tree_is_separate(self):
        root = candidate("root")
        child = candidate("child", GoalObject("bearer", "subtarget", "scope", "condition"))
        grandchild = candidate("grandchild", GoalObject("bearer", "subsubtarget", "scope", "condition"))
        frame = make_frame(
            (slot("root-slot", focal=True, separation=()),),
            (GoalFrameCandidate("root-slot", root),),
            (spine("root-slot", "root-slot", child),
             spine("root-slot", "child", grandchild)),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.slots[0].recovery.active_goal, root.goal)
        self.assertEqual(result.hierarchy_status, "TOPOLOGY_CLOSED_RELATIVE")
        self.assertEqual(result.slots[0].spine_node_ids, ("child", "grandchild"))

    def test_missing_parent_remains_open(self):
        frame = make_frame(
            (slot("root", separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
            (spine("root", "missing", candidate("child")),),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "OPEN")
        self.assertIn("GOAL_SPINE_PARENT_MISSING", result.blockers)

    def test_cross_slot_root_parent_is_open(self):
        frame = make_frame(
            (slot("a"), slot("b")),
            (GoalFrameCandidate("a", candidate("a")),
             GoalFrameCandidate("b", candidate("b"))),
            (spine("a", "b", candidate("a-child")),),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "OPEN")
        self.assertIn("GOAL_SPINE_CROSS_SLOT_PARENT", result.blockers)

    def test_cross_slot_parent_is_open(self):
        frame = make_frame(
            (slot("a"), slot("b")),
            (GoalFrameCandidate("a", candidate("a")),
             GoalFrameCandidate("b", candidate("b"))),
            (spine("a", "b-node", candidate("a-child")),
             spine("b", "b", candidate("b-node"))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "OPEN")
        self.assertIn("GOAL_SPINE_CROSS_SLOT_PARENT", result.blockers)

    def test_cycle_is_conflict(self):
        frame = make_frame(
            (slot("root", separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
            (spine("root", "b", candidate("a")),
             spine("root", "a", candidate("b"))),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "CONFLICT")
        self.assertIn("GOAL_SPINE_CYCLE", result.blockers)

    def test_invalid_child_does_not_erase_root(self):
        invalid = GoalCandidate("child", GoalObject("x", "y", "z", "s"),
                                evidence=(), grounded=True, authority_typed=True,
                                determinate_enough=True)
        frame = make_frame(
            (slot("root", separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
            (spine("root", "root", invalid),),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "OPEN")

    def test_long_spine_topology_is_iterative_and_linearizable(self):
        nodes = []
        parent = "root"
        for index in range(1000):
            node_id = f"node-{index}"
            nodes.append(spine("root", parent, candidate(node_id)))
            parent = node_id
        frame = make_frame(
            (slot("root", separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
            tuple(nodes),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "TOPOLOGY_CLOSED_RELATIVE")
        self.assertEqual(len(result.spine_nodes), 1000)

    def test_parent_edge_evidence_is_required(self):
        frame = make_frame(
            (slot("root", separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
            (GoalSpineNode("root", "root", candidate("child"), ()),),
        )
        with self.assertRaisesRegex(ValueError, "SPINE_PARENT_EVIDENCE_REQUIRED"):
            recover_goal_frame(frame)

    def test_spine_cannot_close_when_root_is_open(self):
        frame = make_frame(
            (slot("root", separation=()),), (),
            (spine("root", "root", candidate("child")),),
        )
        result = recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.hierarchy_status, "OPEN")


class GoalFrameConfiguredBoundaryTests(unittest.TestCase):
    def test_invalid_mt_receipt_does_not_evaluate_frame(self):
        from unittest.mock import patch
        frame = make_frame(
            (slot("root", focal=True, separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
        )
        with patch("Tools.goal.recover_goal_frame",
                   side_effect=AssertionError("GoalFrame must not run before MT")):
            result = recover_goal_frame_configured(frame, None)
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.blockers, ("MT_PREREQUISITE_REQUIRED",))
        self.assertEqual(result.mt_status, "NOT_EVALUATED")
        self.assertEqual(result.relationship_status, "NOT_EVALUATED")

    def test_valid_mt_receipt_preserves_open_residual_separately(self):
        frame = make_frame(
            (slot("root", focal=True, separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
        )
        residuals = ["source verification", "scope review"]
        receipt = GoalMTReceipt(status="OPEN", evidence=("MT executed",),
                                 open_objects=residuals)
        result = recover_goal_frame_configured(frame, receipt)
        residuals.append("later item")
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.mt_status, "OPEN")
        self.assertIn("MT_PREFLIGHT:OPEN", result.mt_evidence)
        self.assertEqual(result.mt_open_objects,
                         ("source verification", "scope review"))

    def test_valid_closed_mt_receipt_is_preserved(self):
        frame = make_frame(
            (slot("root", focal=True, separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
        )
        receipt = GoalMTReceipt(status="CLOSED_RELATIVE",
                                evidence=("MT closed relative",))
        result = recover_goal_frame_configured(frame, receipt)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.mt_status, "CLOSED_RELATIVE")
        self.assertIn("MT_PREFLIGHT:CLOSED_RELATIVE", result.mt_evidence)

    def test_malformed_mt_residue_does_not_claim_configured_execution(self):
        frame = make_frame((), ())
        receipt = GoalMTReceipt(evidence=("MT executed",), open_objects=(" ",))
        result = recover_goal_frame_configured(frame, receipt)
        self.assertEqual(result.goal_recovery_status, "OPEN")
        self.assertEqual(result.mt_status, "NOT_EVALUATED")
        self.assertEqual(result.blockers, ("MT_PREREQUISITE_REQUIRED",))


class GoalRelationshipAndAlignmentTests(unittest.TestCase):
    def setUp(self):
        self.base = make_frame(
            (slot("root", focal=True, separation=()),),
            (GoalFrameCandidate("root", candidate("root")),),
        )

    def test_relationship_analysis_is_not_implicitly_required(self):
        result = recover_goal_frame(self.base)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "NOT_REQUESTED")
        self.assertEqual(result.alignment_status, "NOT_REQUESTED")

    def test_required_relationship_without_receipt_is_open_not_goal_open(self):
        result = recover_goal_frame(replace(self.base, relationship_required=True))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "OPEN")
        self.assertIn("GOAL_RELATIONSHIP_RECEIPT_REQUIRED", result.blockers)

    def test_scoped_relationship_receipt_closes_only_its_own_status(self):
        receipt = GoalRelationshipReceipt(
            "rel-1", "EvidenceRuleProvider", "CLOSED_RELATIVE",
            ("provider execution", "source ledger"), ("four frozen objects",),
            True, ("f1", "f2"),
        )
        result = recover_goal_frame(replace(self.base, relationship_required=True,
                                            relationship_receipt=receipt))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "CLOSED_RELATIVE")
        self.assertEqual(result.alignment_status, "NOT_REQUESTED")

    def test_incomplete_relationship_closure_witness_is_open(self):
        receipt = GoalRelationshipReceipt(
            "rel-1", "provider", "CLOSED_RELATIVE", ("run evidence",), (), True)
        result = recover_goal_frame(replace(self.base, relationship_receipt=receipt))
        self.assertEqual(result.relationship_status, "OPEN")
        self.assertIn("GOAL_RELATIONSHIP_CLOSURE_WITNESS_INCOMPLETE", result.blockers)

    def test_relationship_conflict_does_not_erase_goal(self):
        receipt = GoalRelationshipReceipt(
            "rel-1", "provider", "CONFLICT", ("conflicting evidence",), (), False)
        result = recover_goal_frame(replace(self.base, relationship_receipt=receipt))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "CONFLICT")

    def test_alignment_requires_its_own_receipt(self):
        result = recover_goal_frame(replace(self.base, alignment_required=True))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.alignment_status, "OPEN")

    def test_alignment_prerequisite_implies_alignment_is_required(self):
        result = recover_goal_frame(replace(
            self.base, relationship_required_for_alignment=True))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "OPEN")
        self.assertEqual(result.alignment_status, "OPEN")

    def test_relationship_prerequisite_blocks_alignment_only(self):
        rel = GoalRelationshipReceipt("rel", "provider", "OPEN",
                                      ("partial run",), ("three objects",), False)
        align = GoalAlignmentReceipt("align", "CLOSED_RELATIVE",
                                     ("alignment evidence",), ("same outcome domain",), True)
        result = recover_goal_frame(replace(
            self.base, relationship_required_for_alignment=True,
            relationship_receipt=rel, alignment_required=True,
            alignment_receipt=align))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "OPEN")
        self.assertEqual(result.alignment_status, "OPEN")
        self.assertIn("GOAL_RELATIONSHIP_PREREQUISITE_OPEN", result.blockers)

    def test_alignment_closes_when_its_own_basis_and_prerequisite_close(self):
        rel = GoalRelationshipReceipt("rel", "provider", "CLOSED_RELATIVE",
                                      ("relation evidence",), ("scope",), True)
        align = GoalAlignmentReceipt("align", "CLOSED_RELATIVE",
                                     ("alignment evidence",), ("common domain",), True)
        result = recover_goal_frame(replace(
            self.base, relationship_required_for_alignment=True,
            relationship_receipt=rel, alignment_required=True,
            alignment_receipt=align))
        self.assertEqual(result.relationship_status, "CLOSED_RELATIVE")
        self.assertEqual(result.alignment_status, "CLOSED_RELATIVE")


class GoalRelationHandoffTests(unittest.TestCase):
    def objects(self):
        return (
            GoalFrameObject("goal", "goal-claim", "project", "deliver outcome"),
            GoalFrameObject("resume", "artifact", "application", "communicate evidence"),
            GoalFrameObject("school", "organization", "hiring", "fill position",
                            dependencies=("role",)),
        )

    def test_multiobject_adapter_preserves_frozen_object_fields(self):
        frame = make_frame((), (), objects=self.objects())
        frozen = to_multiobject_frozen_objects(frame)
        self.assertEqual(len(frozen), 3)
        self.assertEqual(frozen[0].object_id, "goal")
        self.assertEqual(frozen[1].semantic_type, "artifact")
        self.assertEqual(frozen[2].dependencies, ("role",))

    def test_native_evidence_rule_provider_runs_from_goal_frame_packets(self):
        from Tools.multiobject import (
            EvidenceRuleProvider, SemanticFact, SemanticLiteral, SemanticRule,
            SemanticSource, SemanticSpan, run_multiobject,
        )
        frame = make_frame(
            (slot("applicant", focal=True, separation=()),),
            (GoalFrameCandidate("applicant", candidate("applicant-root")),),
            objects=(
                GoalFrameObject("g", "goal-claim", "application", "secure position"),
                GoalFrameObject("r", "artifact", "application", "communicate evidence"),
                GoalFrameObject("s", "organization", "hiring", "fill vacancy"),
                GoalFrameObject("t", "role", "employment", "perform responsibilities"),
            ),
            relation_claims=(
                GoalRelationClaim("resume-contributes", "CONTRIBUTES_TO",
                                  ("r", "g"), ("resume evidence reference",), True),
            ),
            relationship_required=True,
        )
        frozen = to_multiobject_frozen_objects(frame)
        sources = tuple(SemanticSource(obj.object_id,
                                       "evidence for " + obj.object_id)
                        for obj in frozen)

        def spans(support):
            return tuple(
                SemanticSpan(object_id, 0, len("evidence for " + object_id),
                             "evidence for " + object_id)
                for object_id in support
            )

        def literal(value):
            return SemanticLiteral(value.lstrip("!"), not value.startswith("!"))

        fact_rows = (("A", "g"), ("B", "r"), ("C", "s"), ("C", "t"))
        facts = tuple(
            SemanticFact("F" + str(index), literal(atom), spans(support))
            for index, (atom, support) in enumerate(fact_rows)
        )
        rule_rows = (
            (("A", "B"), "AB", "gr"),
            (("AB", "C"), "ABC", "s"),
            (("A", "B", "C"), "joint", "grs"),
        )
        rules = tuple(
            SemanticRule("R" + str(index), tuple(map(literal, premises)),
                         literal(conclusion), spans(support))
            for index, (premises, conclusion, support) in enumerate(rule_rows)
        )
        provider = EvidenceRuleProvider(frozen, sources, facts, rules, complete=True)
        native_result = run_multiobject(frozen, provider)

        self.assertEqual(native_result.status, "CLOSED_RELATIVE", native_result.blocker)
        self.assertEqual(len(native_result.state.pair_routes), 6)
        self.assertIn("HIGHER_ORDER_RESIDUAL",
                      tuple(row.status for row in native_result.state.residuals))
        receipt = GoalRelationshipReceipt(
            "goal-frame-native-multiobject",
            "EvidenceRuleProvider",
            native_result.status,
            tuple(native_result.evidence) + ("complete signed ledger explicitly attested",),
            ("four declared GoalFrame objects", "six pair routes",
             "independent full-joint route", "pair-only synthesis",
             "reducibility challenge", "source spans checked by provider"),
            native_result.status == "CLOSED_RELATIVE",
            tuple(f.finding_id for f in native_result.state.joint_route.findings),
        )
        result = recover_goal_frame(replace(frame, relationship_receipt=receipt))
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_status, "CLOSED_RELATIVE")
        self.assertEqual(result.relationship_receipt.finding_ids, receipt.finding_ids)

    def test_multiobject_adapter_refuses_to_pad_fewer_than_three(self):
        frame = make_frame((), (), objects=self.objects()[:2])
        with self.assertRaisesRegex(ValueError, "REQUIRES_THREE_DISTINCT_OBJECTS"):
            to_multiobject_frozen_objects(frame)

    def test_relation_claims_preserve_direction_and_evidence(self):
        claim = GoalRelationClaim("r1", "CONTRIBUTES_TO", ("resume", "goal"),
                                  ("source span 1",), True)
        frame = make_frame((), (), objects=self.objects(), relation_claims=(claim,))
        result = recover_goal_frame(frame)
        self.assertEqual(result.relation_claims[0].participants, ("resume", "goal"))
        self.assertTrue(result.relation_claims[0].directed)
        self.assertEqual(result.relation_claims[0].evidence, ("source span 1",))

    def test_undeclared_relation_participant_is_rejected(self):
        claim = GoalRelationClaim("r1", "SUPPORTS", ("resume", "unknown"),
                                  ("source",), True)
        frame = make_frame((), (), objects=self.objects(), relation_claims=(claim,))
        with self.assertRaisesRegex(ValueError, "PARTICIPANT_UNDECLARED"):
            recover_goal_frame(frame)

    def test_duplicate_object_identity_is_rejected(self):
        objects = self.objects() + (self.objects()[0],)
        with self.assertRaisesRegex(ValueError, "OBJECT_ID_DUPLICATE"):
            recover_goal_frame(make_frame((), (), objects=objects))


if __name__ == "__main__":
    unittest.main()
