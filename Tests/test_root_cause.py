import unittest
from dataclasses import replace
from itertools import product
from Tools.root_cause import ContrastWitness
from Tools.root_cause import run_root_cause

class RootCauseTests(unittest.TestCase):
    def run_case(self, hypotheses, coverage=True):
        return run_root_cause(failure="recurring fault",contrast="normal",
            recurrence="fixed fixture",root_criterion="intervention evidence",
            observations={"a":1,"b":2},hypotheses=hypotheses,coverage=coverage)

    def test_unique_root(self):
        h={"id":"h","predictions":{"a":1,"b":2},"causal":True,"root":True}
        r=self.run_case([h,{"id":"rival","predictions":{"a":0}}])
        self.assertEqual(r["status"],"UNIQUE_ROOT_IN_FRAME")
        self.assertEqual(r["contradicted"]["rival"],("a",))
        self.assertEqual(self.run_case([h],None)["status"],"OPEN")
        self.assertEqual(self.run_case([h,{"id":"unknown"}])["status"],"OPEN")
        self.assertEqual(self.run_case([h,dict(h,id="h2")])["status"],"PLURAL")

    def test_observation_not_causation(self):
        r=self.run_case([{"id":"h","predictions":{"a":1,"b":2}}])
        self.assertEqual(r["status"],"OPEN")
        self.assertEqual(r["qualified_roots"],())


class RootCauseContrastWitnessTests(unittest.TestCase):
    frame = ("missing summary row", "intact source", "two reads", "upstream mechanism")

    def report(self, rival="other", **kwargs):
        v = ContrastWitness(self.frame, "upstream", rival, "restored", True, False,
                            "ATTRIBUTION", "fixture/primary", True)
        return replace(v, **kwargs)

    def run_case(self, witnesses, *, rivals=("other",), coverage=True, frame=None):
        f, c, r, k = frame or self.frame
        h = {"id": "upstream", "predictions": {"restored": True}, "causal": True, "root": True}
        alternatives = [{"id": z, "predictions": {"restored": False}} for z in rivals]
        return run_root_cause(failure=f, contrast=c, recurrence=r, root_criterion=k,
            observations={"restored": True}, hypotheses=[h, *alternatives], coverage=coverage,
            contrast_witnesses=witnesses)

    def test_successful_compensation_and_observation_do_not_attribute(self):
        for role in ("COMPENSATION", "OBSERVATION_ONLY"):
            result = self.run_case([self.report(role=role)])
            self.assertEqual(result["status"], "OPEN")
            self.assertEqual(result["contrast_witnesses"][0][1], "NONATTRIBUTION_EVIDENCE")
        valid = self.run_case([self.report()])
        self.assertEqual(valid["status"], "UNIQUE_ROOT_IN_FRAME")
        self.assertEqual(valid["causal_assurance"], "OPEN")

    def test_checks_diagnostic_basis_values_and_coverage_independently(self):
        for index in range(len(self.frame)):
            frame = list(self.frame)
            frame[index] = "changed"
            result = self.run_case([self.report()], frame=frame)
            self.assertEqual(result["contrast_witnesses"][0][1], "FRAME_DRIFT")
            self.assertEqual(result["qualified_roots"], ())
        drift = self.run_case([self.report(rival_prediction=None)])
        self.assertEqual(drift["contrast_witnesses"][0][1], "WITNESS_VALUES_DRIFTED")
        self.assertEqual(self.run_case([self.report()], coverage=None)["status"], "OPEN")
        same = run_root_cause(failure=self.frame[0], contrast=self.frame[1], recurrence=self.frame[2],
            root_criterion=self.frame[3], observations={"restored": True}, coverage=True,
            hypotheses=[{"id":"upstream","predictions":{"restored":True},"causal":True,"root":True},
                        {"id":"other","predictions":{"restored":True}}],
            contrast_witnesses=[self.report(rival_prediction=True)])
        self.assertEqual(same["contrast_witnesses"][0][1], "DOES_NOT_DISCRIMINATE")
        self.assertEqual(same["status"], "OPEN")

    def test_optional_gate_accounts_for_each_rival_and_requires_one(self):
        rivals = ("other","remaining","third")
        for flags in product((False, True), repeat=len(rivals)):
            reports = [self.report(rival, licensed=flag) for rival,flag in zip(rivals,flags)]
            result = self.run_case(reports, rivals=rivals)
            self.assertEqual(result["status"] == "UNIQUE_ROOT_IN_FRAME", all(flags))
            if not all(flags):
                missing = result["unresolved"]["upstream"]["missing_licensed_contrasts"]
                self.assertEqual(missing, tuple(rival for rival,flag in zip(rivals,flags) if not flag))
        no_rival = self.run_case([], rivals=())
        self.assertEqual(no_rival["status"], "OPEN")
        self.assertTrue(no_rival["unresolved"]["upstream"]["no_declared_rival"])
        self.assertEqual(self.run_case(None)["contrast_basis"], "HOST_VERDICTS_ONLY")


class ExhaustiveRootOracleTests(unittest.TestCase):
    def test_two_hypotheses_all_prediction_and_gate_states(self):
        from itertools import product
        from Tools.root_cause import run_root_cause
        states = tuple(product(("missing",0,1),(False,None,True),(False,None,True)))
        for a,b,coverage in product(states,states,(False,None,True)):
            rows = []
            for key,(prediction,causal,root) in zip(("a","b"),(a,b)):
                rows.append({"id":key,"predictions":{} if prediction == "missing" else {"obs":prediction},
                             "causal":causal,"root":root})
            survivors = tuple(k for k,s in zip(("a","b"),(a,b)) if s[0] != 0)
            qualified = tuple(k for k,s in zip(("a","b"),(a,b)) if s == (1,True,True))
            status = ("PLURAL" if len(qualified) > 1 else "UNIQUE_ROOT_IN_FRAME"
                      if len(qualified) == len(survivors) == 1 and coverage is True else
                      "NO_SUPPORTED_ROOT_IN_FRAME" if not survivors and coverage is True else "OPEN")
            r = run_root_cause(failure="f", contrast="c", recurrence="r", root_criterion="k",
                               observations={"obs":1}, hypotheses=rows, coverage=coverage)
            self.assertEqual((r["status"],r["surviving"],r["qualified_roots"]), (status,survivors,qualified))
            self.assertEqual(r["causal_assurance"], "OPEN")

class ExplicitFrameAdmissionTests(unittest.TestCase):
    def test_whitespace_frame_and_hypothesis_ids_rejected(self):
        frame=dict(failure='f',contrast='c',recurrence='r',root_criterion='k',
                   observations={'obs':1},hypotheses=[{'id':'h','predictions':{'obs':1},'causal':True,'root':True}],coverage=True)
        self.assertEqual(run_root_cause(**frame)['status'],'UNIQUE_ROOT_IN_FRAME')
        for field in ('failure','contrast','recurrence','root_criterion'):
            for bad in (' ','\t','\n'):
                with self.subTest(field=field,bad=bad), self.assertRaisesRegex(ValueError,'EXPLICIT_DIAGNOSTIC_FRAME_REQUIRED'):
                    run_root_cause(**dict(frame,**{field:bad}))
        for bad in (' ','\t','\n'):
            with self.assertRaisesRegex(ValueError,'UNIQUE_HYPOTHESIS_ID_REQUIRED'):
                run_root_cause(**dict(frame,hypotheses=[dict(frame['hypotheses'][0],id=bad)]))
