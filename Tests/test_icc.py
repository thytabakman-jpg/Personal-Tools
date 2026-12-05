import unittest
from ICC.icc import Action, Capability, Delta, run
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
