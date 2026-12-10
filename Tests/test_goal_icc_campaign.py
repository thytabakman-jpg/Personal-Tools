"""Goal-specific ICC full-analysis composition using native read-only tools."""
import unittest

from Core.collaboration import Application, CollaborationSession, SupportRequest, collaborative_application
from ICC.icc import Action, Delta, run_full
from Benchmarks.goal_evaluation import CASES
from Tools import (architect, goal, multiobject, observe, pedagogy, plan,
                   question, raise_the_ceiling as ceiling, show_me_the_math as math, verify)


BASIS = "goal-self-improvement-v1"


def native_goal_review_operations():
    def goal_index():
        guide = goal.goal_capability_guide()
        return {"lenses": tuple(guide), "operations": tuple(sorted({
            operation for row in guide.values() for operation in row["operations"]
        }))}

    return {
        "Goal": goal_index,
        "Architect": lambda: architect.cyclic_components({"root": ("child",), "child": ()}),
        "Pedagogy": lambda: pedagogy.review_ai_research(
            basis=BASIS,
            tasks={case.case_id: {"objective": case.prompt,
                                  "required_evidence": tuple("source:" + source_id for source_id, _ in case.sources)}
                   for case in CASES},
            trials=()),
        "Verify": lambda: verify.verify(BASIS, ("guide-integrity",),
            (verify.Witness("guide-integrity", BASIS, "native fixture", "PASS"),)),
        "Plan": lambda: plan.assess_candidate(plan.PlanCandidate(
            "bounded-review", BASIS, (plan.Gate("finite-scope", "PASS", ("scope:goal",)),), (), ("native-fixture",))),
        "Question": lambda: question.select((question.Candidate(
            "material-ambiguity", "Which outcome is intended?", (1, 1, 1, 1), (0, 0), ("source:goal",)),)),
        "Observe": lambda: observe.observe({"goal": "recover"}, (("target", lambda value: value["goal"]),)),
        "Show Me the Math": lambda: math.evaluate_polynomial((0, 5), 10),
        "Raise the Ceiling": lambda: ceiling.run_raise_the_ceiling(
            frame=BASIS, baseline=(12, 0, 0),
            protections=("existing-interfaces", "no-mandatory-workflow", "no-unsupported-model-claims"),
            candidates=({"id": "goal-semantic-evaluation-upgrade", "frame": BASIS,
                         "objectives": (15, 6, 1),
                         "protection": {"existing-interfaces": True,
                                        "no-mandatory-workflow": True,
                                        "no-unsupported-model-claims": True}},)),
        "Multi-Object": lambda: multiobject.analyze_projection_hierarchy(
            (("a", "b"), ("c", "d"), ("e", "f")), (("a", "c", "e"), ("b", "d", "f"))),
    }


def goal_icc_session():
    operations = native_goal_review_operations()
    families = tuple(operations)
    supports = {
        owner: tuple(families[(index + offset) % len(families)] for offset in range(1, 5))
        for index, owner in enumerate(families)
    }
    apps = []
    for family, operation in operations.items():
        apps.append(Application("support:" + family, family, "1", "Scoped native review support",
                                lambda session, operation=operation: operation()))
        primary = Application("full:" + family, family, "1", "Full Goal self-review primary",
                              lambda session, operation=operation: operation())

        def choose_support(result, receipts, family=family):
            index = len(receipts)
            if index >= 4:
                return None
            helper = supports[family][index]
            return SupportRequest("support:" + helper, BASIS,
                                  "Cross-check the Goal improvement from " + helper, {})

        def integrate(result, receipts):
            return {"primary": result,
                    "assistance": tuple((r.tool_id, r.status, r.result) for r in receipts)}

        apps.append(collaborative_application(primary, choose_support=choose_support, integrate=integrate))
    return CollaborationSession(tuple(apps), max_calls=100), supports


class GoalICCCampaignTests(unittest.TestCase):
    def test_full_icc_composes_ten_goal_relevant_native_families(self):
        session, supports = goal_icc_session()
        required = tuple("full:" + family for family in supports)

        def review_support(owner, receipt):
            owner_family = owner.removeprefix("full:")
            return (receipt.status == "RETURNED" and receipt.result is not None
                    and receipt.tool_id in supports[owner_family])

        result = run_full(
            "Improve Goal discoverability, semantic qualification and comparative AI evaluation",
            required, session=session, basis=BASIS, review_support=review_support,
            propose=lambda state, capabilities, receipts: [Action(name, {}) for name in state.remaining],
            consume=lambda state, receipt: Delta(proved=((receipt.name, "four reviewed native support receipts"),)),
            verify=lambda state, receipts: all(
                not receipt.error and len(receipt.outcome["assistance"]) == 4
                and len({row[0] for row in receipt.outcome["assistance"]}) == 4
                for receipt in receipts),
        )
        self.assertEqual(result.status, "COMPLETE_RELATIVE", result.reason)
        self.assertEqual(len(result.successful_tools), 10)
        self.assertEqual(len(session.receipts()), 50)
        self.assertTrue(all(len(row.outcome["assistance"]) == 4 for row in result.receipts))
        self.assertEqual(result.qualification, "DECLARED_OBLIGATIONS_RELATIVE")


if __name__ == "__main__":
    unittest.main()
