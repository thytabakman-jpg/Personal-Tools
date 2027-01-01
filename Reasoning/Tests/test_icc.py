import unittest
from ICC.icc import Action, Capability, Delta, run as run_default
from functools import partial

# Historical controller invariants use explicitly narrow fixture scopes.
run = partial(run_default, min_distinct_tools=1)
from Tools.architect import cyclic_components
from Tools.name import NameCandidate, select_name


class ICCTest(unittest.TestCase):
    def test_native_adaptive_two_tools(self):
        def name():
            return select_name([NameCandidate('Personal-Tools', 'Architecture', 'subject', 3, 2)])
        caps = [Capability('name', '1', 'label', name),
                Capability('graph', '1', 'cycles', cyclic_components)]
        def propose(state, caps, receipts):
            if 'label' in state.remaining:
                return [Action('name', {})]
            return [Action('graph', {'dependencies': {'ICC': [], 'Host': ['ICC']}})]
        def consume(state, receipt):
            if receipt.name == 'name' and receipt.outcome['status'] == 'SELECTED':
                return Delta(proved=(('label', receipt.outcome['name']),))
            if receipt.name == 'graph' and receipt.outcome == []:
                return Delta(proved=(('acyclic', 'native graph returned no cycles'),))
            return Delta()
        options = dict(discover=lambda s: caps, propose=propose, consume=consume, verify=lambda s, r: len(r) == 2)
        baseline = run('label and graph', ('label', 'acyclic'), max_calls=1, **options)
        self.assertEqual(baseline.status, 'BUDGET')
        self.assertEqual(baseline.state.remaining, ('acyclic',))
        result = run('label and graph', ('label', 'acyclic'), **options)
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertEqual([r.name for r in result.receipts], ['name', 'graph'])

    def test_no_gain_and_unavailable(self):
        cap = Capability('noop', '1', 'observe', lambda: None)
        result = run('goal', ['a'], discover=lambda s: [cap],
                     propose=lambda s,c,r: [Action('missing', {}), Action('noop', {})],
                     consume=lambda s,r: Delta(), verify=lambda s,r: True)
        self.assertEqual(result.status, 'OPEN')
        self.assertEqual(len(result.receipts), 1)
        self.assertFalse(result.receipts[0].admitted_change)
        self.assertTrue(any(x[1] == 'ALREADY_ATTEMPTED_ON_BASIS' for x in result.skipped))

    def test_dynamic_repertoire_and_failed_route(self):
        calls = []
        def fail():
            calls.append(True)
            raise RuntimeError('failure')
        def discover(state):
            return [Capability('bad', '1', 'bad', fail),
                    Capability('new', '1', 'new', lambda: 'evidence')] if calls else [Capability('bad', '1', 'bad', fail)]
        def propose(s,c,r):
            return [Action('bad', {}), Action('new', {})]
        result = run('goal', ['a'], discover=discover, propose=propose,
                     consume=lambda s,r: Delta(proved=(('a', r.outcome),)), verify=lambda s,r: True)
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertTrue(result.receipts[0].error)
        self.assertEqual(result.receipts[-1].name, 'new')

    def test_false_completion_and_mutation_denied(self):
        cap = Capability('write', '1', 'write', lambda: self.fail('mutation called'), False)
        result = run('goal', ['a'], discover=lambda s: [cap], propose=lambda s,c,r: [Action('write', {})],
                     consume=lambda s,r: Delta(), verify=lambda s,r: True)
        self.assertEqual(result.status, 'OPEN')
        self.assertFalse(result.receipts)

    def test_invalid_evidence_retains_receipt(self):
        cap = Capability('read', '1', 'read', lambda: 1)
        result = run('goal', ['a'], discover=lambda s: [cap], propose=lambda s,c,r: [Action('read', {})],
                     consume=lambda s,r: Delta(proved=(('a', ''),)), verify=lambda s,r: True)
        self.assertEqual(result.status, 'BLOCKED')
        self.assertEqual(len(result.receipts), 1)
        self.assertEqual(result.state.remaining, ('a',))

    def test_reopening_and_completion_guard(self):
        caps = [Capability(n, '1', n, lambda: 'evidence') for n in ('a', 'reopen', 'finish')]
        def consume(s,r):
            if r.name == 'a':
                return Delta(proved=(('a', 'initial'),))
            if r.name == 'reopen':
                return Delta(reopened=(('a', 'conflict found'),))
            return Delta(proved=(('a', 'revised'),))
        result = run('goal', ['a'], discover=lambda s: caps,
                     propose=lambda s,c,r: [Action(('a','reopen','finish')[len(r)], {})],
                     consume=consume, verify=lambda s,r: len(r) == 3)
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertEqual(dict(result.state.discharged)['a'], 'revised')

    def test_reject_nested_non_string_keys_without_execution(self):
        self._invalid_arguments({'nested': {1: 'value'}})
        self._invalid_arguments({'nested': [{True: 'value'}]})

    def test_reject_tuple_arguments_without_execution(self):
        self._invalid_arguments({'nested': (1, 2)})
        self._invalid_arguments({'nested': [(1, 2)]})

    def _invalid_arguments(self, arguments):
        cap = Capability('read', '1', 'read', lambda **kw: self.fail('invalid input executed'))
        result = run('goal', ['a'], discover=lambda s: [cap],
                     propose=lambda s,c,r: [Action('read', arguments)],
                     consume=lambda s,r: Delta(), verify=lambda s,r: True)
        self.assertEqual(result.status, 'BLOCKED')
        self.assertFalse(result.receipts)

    def test_reject_malformed_delta_structures(self):
        cap = Capability('read', '1', 'read', lambda: 'evidence')
        for delta in (Delta(findings='abc'), Delta(proved=[('a', 'evidence')]),
                      Delta(proved=(['a', 'evidence'],)), Delta(reopened='abc')):
            with self.subTest(delta=delta):
                result = run('goal', ['a'], discover=lambda s: [cap],
                             propose=lambda s,c,r: [Action('read', {})],
                             consume=lambda s,r: delta, verify=lambda s,r: True)
                self.assertEqual(result.status, 'BLOCKED')
                self.assertEqual(len(result.receipts), 1)
                self.assertEqual(result.state.remaining, ('a',))
                self.assertEqual(result.state.findings, ())

    def test_exact_json_values_and_whole_findings(self):
        arguments = {'nested': [{'1': [1, True, None, 'x', 1.25]}]}
        cap = Capability('read', '1', 'read', lambda **kw: kw)
        result = run('goal', ['a'], discover=lambda s: [cap],
                     propose=lambda s,c,r: [Action('read', arguments)],
                     consume=lambda s,r: Delta(proved=(('a', 'evidence'),), findings=('abc',)),
                     verify=lambda s,r: r[0].outcome == arguments)
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertEqual(result.receipts[0].outcome, arguments)
        self.assertEqual(result.state.findings, ('abc',))


class DynamicObligationTest(unittest.TestCase):
    def _run(self, introduced=(('dependency', 'source inventory exposes a dependency'),),
             admit=lambda s, k, e: True, max_calls=12, proved=None):
        caps = [Capability('inventory', '1', 'inventory', lambda: 'observed'),
                Capability('dependency', '1', 'dependency', lambda: 'verified')]
        def consume(s, r):
            if r.name == 'inventory':
                return Delta(proved=proved if proved is not None else (('inventory', 'observed'),),
                             introduced=introduced)
            return Delta(proved=(('dependency', r.outcome),))
        return run('verified inventory and its necessary dependencies', ('inventory',),
                   discover=lambda s: caps,
                   propose=lambda s, c, rs: [Action(k, {}) for k in s.remaining],
                   consume=consume, verify=lambda s, rs: True,
                   max_calls=max_calls, admit_obligation=admit)

    def test_new_work_continues_before_closure(self):
        r = self._run()
        self.assertEqual(r.status, 'COMPLETE_RELATIVE')
        self.assertEqual([x.name for x in r.receipts], ['inventory', 'dependency'])
        self.assertEqual(r.state.required, ('inventory', 'dependency'))
        self.assertEqual(r.state.introduced, (('dependency', 'source inventory exposes a dependency'),))
        self.assertEqual(r.state.goal, 'verified inventory and its necessary dependencies')

    def test_budget_keeps_new_work_open(self):
        r = self._run(max_calls=1)
        self.assertEqual(r.status, 'BUDGET')
        self.assertEqual(r.state.remaining, ('dependency',))

    def test_unlicensed_discovery_does_not_change_state(self):
        for callback in (None, lambda s,k,e: False, lambda s,k,e: 1):
            with self.subTest(callback=callback):
                r = self._run(admit=callback)
                self.assertEqual(r.status, 'BLOCKED')
                self.assertEqual(r.state.required, ('inventory',))
                self.assertEqual(r.state.discharged, ())
                self.assertEqual(len(r.receipts), 1)
                self.assertFalse(r.receipts[0].admitted_change)

    def test_invalid_introduced_obligations_block(self):
        for items in ((('inventory', 'already exists'),),
                      (('dependency', 'first'), ('dependency', 'duplicate')),
                      (('dependency', ''),), (('', 'evidence'),),
                      [('dependency', 'not a tuple')]):
            with self.subTest(items=items):
                r = self._run(introduced=items)
                self.assertEqual(r.status, 'BLOCKED')
                self.assertEqual(r.state.introduced, ())

    def test_cannot_add_and_discharge_same_obligation(self):
        r = self._run(proved=(('inventory', 'observed'), ('dependency', 'unverified')))
        self.assertEqual(r.status, 'BLOCKED')
        self.assertEqual(r.state.discharged, ())

    def test_admission_error_preserves_receipt(self):
        def fail(s,k,e):
            raise RuntimeError('admission unavailable')
        r = self._run(admit=fail)
        self.assertEqual(r.status, 'BLOCKED')
        self.assertEqual(len(r.receipts), 1)
        self.assertEqual(r.state.introduced, ())

    def test_architect_discovery_requires_verified_followup(self):
        from Tools.architect import OwnershipClaim, audit_declared_ownership
        from Tools.verify import Witness, verify
        basis = 'declared ownership example'
        jobs = ('navigation', 'verification')
        claim = OwnershipClaim('navigation', basis, 'Explorer', 'OWNER', 'declared job')
        new_claim = OwnershipClaim('verification', basis, 'Verify', 'OWNER', 'verified declaration')
        def audit(initial):
            return audit_declared_ownership(basis=basis, obligations=jobs,
                                            claims=[claim] if initial else [claim, new_claim])
        caps = [Capability('audit', '1', 'ownership audit', lambda: audit(True)),
                Capability('resolve', '1', 'ownership recheck', lambda: audit(False))]
        def consume(s, r):
            if r.name == 'audit' and r.outcome['obligations']['verification']['status'] == 'OWNER_OPEN':
                return Delta(proved=(('inventory', 'actual audit identified open ownership'),),
                             introduced=(('ownership', 'verification owner remains open'),))
            if r.name == 'resolve' and r.outcome['status'] == 'RESOLVED_IN_DECLARATIONS':
                return Delta(proved=(('ownership', 'actual recheck resolved declarations'),))
            return Delta()
        def independent(s, receipts):
            evidence = [Witness('inventory', basis, 'actual initial audit', 'PASS')]
            if any(r.name == 'resolve' and r.outcome['status'] == 'RESOLVED_IN_DECLARATIONS' for r in receipts):
                evidence.append(Witness('ownership', basis, 'actual follow-up audit', 'PASS'))
            return verify(basis, s.required, evidence)['status'] == 'PASS_RELATIVE'
        r = run('account for declared ownership', ('inventory',),
                discover=lambda s: caps,
                propose=lambda s,c,rs: [Action('audit' if k == 'inventory' else 'resolve', {}) for k in s.remaining],
                consume=consume, verify=independent,
                admit_obligation=lambda s,k,e: k == 'ownership' and e == 'verification owner remains open')
        self.assertEqual(r.status, 'COMPLETE_RELATIVE')
        self.assertEqual([x.name for x in r.receipts], ['audit', 'resolve'])


from ICC.icc import CompletionReview
class CompletionChallengeTest(unittest.TestCase):
    def execute(self, challenge, max_calls=12, admit=lambda s,k,e: True):
        caps=[Capability(k,'1',k,lambda: 'observed') for k in ('initial','hidden')]
        return run('verified task',('initial',), discover=lambda s:caps,
                   propose=lambda s,c,r:[Action(k,{}) for k in s.remaining],
                   consume=lambda s,r:Delta(proved=((r.name,r.outcome),)),
                   verify=lambda s,r:True, challenge=challenge,
                   admit_obligation=admit,max_calls=max_calls)
    def test_hidden_work_at_apparent_completion(self):
        from Tools.verify import Residual, Witness, verify_completion
        def challenge(s,rs):
            hidden='hidden' in dict(s.discharged)
            rows=[Residual('hidden','RESOLVED',('verified',)) if hidden else Residual('hidden','OPEN',('discovery',),('inspect',))]
            w=[Witness(k,'b','independent fixture','PASS') for k in ('inventory','residual:hidden')]
            report=verify_completion('b',('hidden',),rows,w,goal_satisfied=not s.remaining)
            delta=Delta(introduced=(('hidden','review found necessary work'),)) if not s.remaining and 'hidden' not in s.required else Delta()
            return CompletionReview(report['status'],'actual Verify result',delta)
        r=self.execute(challenge)
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual([x.name for x in r.receipts],['initial','hidden'])
        self.assertEqual(len(r.reviews),3)
    def test_boundary_and_open_are_not_complete(self):
        for label in ('OPEN','BLOCKED','CONFLICT','BOUNDARY_RELATIVE'):
            r=self.execute(lambda s,rs:CompletionReview(label,'review evidence'))
            self.assertEqual(r.status,label)
            self.assertEqual(len(r.receipts),1)
    def test_review_cannot_prove_work(self):
        r=self.execute(lambda s,rs:CompletionReview('PASS_RELATIVE','claim',Delta(proved=(('initial','claim'),))))
        self.assertEqual(r.status,'BLOCKED')
        self.assertEqual(r.state.remaining,('initial',))
    def test_review_discovery_requires_admission(self):
        r=self.execute(lambda s,rs:CompletionReview('OPEN','review',Delta(introduced=(('hidden','necessary'),))),admit=None)
        self.assertEqual(r.status,'BLOCKED')
        self.assertEqual(r.state.required,('initial',))
    def test_budget_preserves_discovered_work(self):
        def review(s,rs):
            return CompletionReview('OPEN','review',Delta(introduced=(('hidden','necessary'),)) if not s.remaining else Delta())
        r=self.execute(review,max_calls=1)
        self.assertEqual(r.status,'BUDGET')
        self.assertEqual(r.state.remaining,('hidden',))
    def test_invalid_review_fails_closed(self):
        r=self.execute(lambda s,rs:True)
        self.assertEqual(r.status,'BLOCKED')
        self.assertFalse(r.receipts)


class EvidenceReentryTests(unittest.TestCase):
    def test_callback_and_provider_mutation_isolated(self):
        from ICC.icc import CompletionReview, ActionReview
        original = {'nested': [1]}
        def challenge(s, rs):
            if rs: rs[0].outcome['nested'].append(2)
            return CompletionReview('PASS_RELATIVE', 'review')
        def propose(s, cs, rs):
            if rs: rs[0].outcome['nested'].append(3)
            return [Action('first' if not rs else 'second', {})]
        def review(s,c,a,rs):
            if rs: rs[0].outcome['nested'].append(4)
            return ActionReview('ADMIT','review')
        def consume(s,r):
            if r.name == 'first':
                r.outcome['nested'].append(5)
                return Delta(proved=(('a','proof'),))
            original['nested'].append(6)
            return Delta(proved=(('b','proof'),))
        def verify(s,rs):
            rs[0].outcome['nested'].append(7)
            return True
        r=run('goal',('a','b'),discover=lambda s:[Capability('first','1','first',lambda:original),
            Capability('second','1','second',lambda:None)],propose=propose,consume=consume,
            verify=verify,challenge=challenge,review_action=review,guarded=True)
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual(r.receipts[0].outcome,{'nested':[1]})
        self.assertEqual(original,{'nested':[1,6]})

    def test_transition_retains_reopened_proof(self):
        from ICC.icc import CompletionReview
        def challenge(s,rs):
            if len(rs)==1 and not s.remaining:
                return CompletionReview('OPEN','conflict',Delta(reopened=(('a','contradiction'),)))
            return CompletionReview('PASS_RELATIVE','review')
        r=run('goal',('a',),discover=lambda s:[Capability('a','1','a',lambda **kw:None)],
              propose=lambda s,c,rs:[Action('a',{'x':len(rs)})],
              consume=lambda s,r:Delta(proved=(('a','proof '+r.arguments_json),)),
              verify=lambda s,rs:True,challenge=challenge)
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual([t.source for t in r.transitions],['RECEIPT','REVIEW','RECEIPT'])
        self.assertEqual(r.transitions[1].before.discharged,r.transitions[0].after.discharged)
        self.assertEqual(r.transitions[1].delta.reopened,(('a','contradiction'),))
        self.assertEqual(r.transitions[1].after,r.transitions[2].before)

    def test_reentry_on_new_basis_only(self):
        calls=[]
        def invoke():
            calls.append(1)
            return len(calls)
        cap=Capability('a','1','a',invoke)
        opts=dict(discover=lambda s:[cap],propose=lambda s,c,r:[Action('a',{})],
                  consume=lambda s,r:Delta(),verify=lambda s,r:False)
        r=run('goal',('a',),**opts,evidence_basis=lambda s,c,a,rs:'new' if rs else 'old')
        self.assertEqual(r.status,'OPEN')
        self.assertEqual([r.evidence_basis for r in r.receipts],['old','new'])
        self.assertEqual(len(calls),2)
        calls.clear()
        self.assertEqual(len(run('goal',('a',),**opts).receipts),1)
        bad=run('goal',('a',),**opts,evidence_basis=lambda *args:'')
        self.assertEqual((bad.status,len(bad.receipts)),('BLOCKED',0))

    def test_unsnapshotable_outcome_blocks_with_receipt(self):
        class NoCopy:
            def __deepcopy__(self,memo): raise TypeError('cannot snapshot')
        r=run('goal',('a',),discover=lambda s:[Capability('a','1','a',NoCopy)],
            propose=lambda s,c,rs:[Action('a',{})],consume=lambda s,r:self.fail('consumed'),
            verify=lambda s,rs:True)
        self.assertEqual(r.status,'BLOCKED')
        self.assertTrue(r.receipts[0].executed)
        self.assertIn('OUTCOME_SNAPSHOT_FAILED',r.receipts[0].error)


class DistinctToolMinimumTests(unittest.TestCase):
    def _run(self, names, *, max_calls=10, tool_ids=None, fail=(), verifier=True,
             proposed=None, **kwargs):
        kwargs.setdefault("min_distinct_tools", 4)
        invoked = []
        def invoke(name):
            invoked.append(name)
            if name in fail:
                raise RuntimeError('failed tool')
            return name
        caps = [Capability(n, '1', 'relevant independent check',
                           lambda n=n: invoke(n), tool_id=(tool_ids or {}).get(n)) for n in names]
        def consume(state, receipt):
            return Delta(proved=(('goal', receipt.outcome),)) if state.remaining else Delta()
        result = run_default('goal', ('goal',), discover=lambda s: caps,
                             propose=lambda s,c,r: [Action(n, {}) for n in
                                                      (names if proposed is None else proposed(s,r))],
                             consume=consume, verify=lambda s,r: verifier,
                             max_calls=max_calls, **kwargs)
        return result, invoked

    def test_scoped_four_continues_after_goal_obligations_discharged(self):
        result, calls = self._run(('a', 'b', 'c', 'd', 'e'),
                                  proposed=lambda s,r: ('a','b','c','d','e')[len(r):])
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertEqual(calls, ['a','b','c','d'])
        self.assertEqual(result.successful_tools, ('a','b','c','d'))
        self.assertEqual(result.tool_shortfall, 0)

    def test_repeats_and_aliases_do_not_count_twice(self):
        result, calls = self._run(('a','alias','b','c'), tool_ids={'a':'Goal','alias':' goal '})
        self.assertEqual(result.status, 'OPEN')
        self.assertEqual(result.successful_tools, ('b','c','goal'))
        self.assertEqual(result.tool_shortfall, 1)
        self.assertIn('3/4', result.reason)
        self.assertGreater(len(calls), len(result.successful_tools))

    def test_failed_calls_do_not_count_and_budget_does_not_waive_floor(self):
        result, calls = self._run(('a','b','c','d'), fail=('b',), max_calls=4, budget_reason='intentional failure fixture',
                                  proposed=lambda s,r: ('a','b','c','d')[len(r):])
        self.assertEqual(result.status, 'BUDGET')
        self.assertEqual(result.successful_tools, ('a','c','d'))
        self.assertEqual(result.tool_shortfall, 1)
        self.assertIn('3/4', result.reason)

    def test_four_does_not_replace_verification(self):
        result, calls = self._run(('a','b','c','d'), verifier=False,
                                  proposed=lambda s,r: ('a','b','c','d')[len(r):])
        self.assertEqual(result.status, 'OPEN')
        self.assertEqual(result.tool_shortfall, 0)

    def test_explicit_higher_floor_and_small_scope_visible(self):
        result, _ = self._run(('a','b','c','d','e'), min_distinct_tools=5,
                              proposed=lambda s,r: ('a','b','c','d','e')[len(r):])
        self.assertEqual((result.status,result.min_distinct_tools,len(result.successful_tools)),
                         ('COMPLETE_RELATIVE',5,5))
        result, _ = self._run(('a',), min_distinct_tools=1)
        self.assertEqual((result.status,result.min_distinct_tools), ('COMPLETE_RELATIVE',1))
        for invalid in (0, -1, True, 1.5):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self._run(('a',), min_distinct_tools=invalid)

    def test_four_is_floor_not_ceiling(self):
        result, calls = self._run(('a','b','c','d','e','f'), verifier=False,
                                  proposed=lambda s,r: ('a','b','c','d','e','f')[len(r):])
        self.assertEqual(calls, ['a','b','c','d','e','f'])
        self.assertEqual((result.status, result.min_distinct_tools, result.max_calls), ('OPEN',4,10))

    def test_tight_call_limit_needs_no_budget_reason(self):
        result, calls = self._run(('a','b','c','d','e'), max_calls=4, verifier=False)
        self.assertEqual((result.status, len(calls), result.max_calls), ('BUDGET',4,4))
        self.assertEqual(result.budget_reason, '')

    def test_optional_budget_reason_remains_metadata_only(self):
        result, calls = self._run(('a','b','c','d','e'), max_calls=4, verifier=False,
                                  budget_reason='optional diagnostic note')
        self.assertEqual((result.status, len(calls), result.max_calls), ('BUDGET',4,4))
        self.assertEqual(result.budget_reason, 'optional diagnostic note')

    def test_fifth_tool_can_finish_goal(self):
        names=('a','b','c','d','e')
        caps=[Capability(n,'1','distinct check',lambda n=n:n) for n in names]
        result=run_default('goal',('goal',),discover=lambda s:caps,
            propose=lambda s,c,r:[Action(n,{}) for n in names[len(r):]],
            consume=lambda s,r:Delta(proved=(('goal','fifth result'),)) if r.name=='e' else Delta(),
            verify=lambda s,r:len(r)==5, min_distinct_tools=4)
        self.assertEqual((result.status,len(result.receipts)),('COMPLETE_RELATIVE',5))
