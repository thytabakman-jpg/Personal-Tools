"""Bounded cross-tool execution on the package's own Python source inventory."""
from hashlib import sha256
from pathlib import Path
import unittest

from Tools.goal import GoalCandidate, GoalObject, recover_goal
from Tools.architect import static_source_relationships, cyclic_components, declared_dependency_paths
from Tools.multiobject import FrozenObject, DeclaredReferenceProvider, run_multiobject
from Tools.show_me_the_math import discover_polynomial
from Tools.consolidate import Unit, run_consolidate
from Tools.repair import run_repair
from Tools.root_cause import run_root_cause
from Tools.integrity import FORWARD_REALIZATION, run_integrity
from Tools.raise_the_ceiling import run_raise_the_ceiling


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        files = list((root / 'Tools').glob('*.py')) + list((root / 'Core').glob('*.py'))
        cls.sources = {p.relative_to(root).as_posix(): p.read_text(encoding='utf-8')
                       for p in files if p.name != 'pd.py'}
        cls.refs = static_source_relationships(cls.sources)['references']
        cls.graph = {p: tuple(sorted({r['target'] for r in cls.refs if r['source'] == p}))
                     for p in cls.sources}
        cls.edges = {(r['source'], r['target']) for r in cls.refs}

    def run_graph(self, names):
        objects = tuple(FrozenObject(p, 'python_module', 'declared import graph',
                                     'identify declared source references',
                                     dependencies=tuple(q for q in self.graph[p] if q in names))
                        for p in names)
        evidence = {p: sha256(self.sources[p].encode()).hexdigest() for p in names}
        return run_multiobject(objects, DeclaredReferenceProvider(objects, evidence))

    def test_goal_architect_multiobject_math(self):
        target = GoalObject('source inventory', 'map declared local imports', 'in-scope Python modules',
                            'every extracted edge retained')
        goal = recover_goal([GoalCandidate('inventory', target,
                            ('no causal claim',), ('test fixture explicitly declares the target',),
                            True, True, True)])
        self.assertEqual(goal.status, 'CLOSED_RELATIVE')
        self.assertEqual(goal.active_goal, target)
        self.assertIn(('Tools/goal.py', 'Core/core.py'), self.edges)
        self.assertIn(('Tools/multiobject.py', 'Tools/architect.py'), self.edges)
        self.assertFalse(cyclic_components(self.graph))
        self.assertEqual(declared_dependency_paths(self.graph)['Tools/goal.py']['Core/core.py'],
                         ['Tools/goal.py', 'Core/core.py'])
        names = tuple(sorted(self.sources))
        self.assertGreaterEqual(len(names), 10)
        joint = self.run_graph(names)
        self.assertEqual(joint.status, 'CLOSED_RELATIVE', joint.blocker)
        self.assertEqual({f.grounds for f in joint.state.joint_route.findings
                          if f.relation_type == 'DECLARED_REFERENCE'}, self.edges)
        self.assertEqual(len(joint.state.pair_routes), len(names) * (len(names) - 1) // 2)
        counts = {}
        for n in range(3, len(names) + 1):
            run = self.run_graph(names[:n])
            self.assertEqual(run.status, 'CLOSED_RELATIVE', run.blocker)
            counts[n] = 2 * len(run.state.pair_routes)
        formula = discover_polynomial(counts, tuple(counts), max_degree=2,
                                      coefficients=(-1, 0, 1))
        self.assertEqual((formula.status, formula.candidate), ('VERIFIED', (0, -1, 1)))
        self.assertEqual(formula.remaining, ((0, -1, 1),))

    def test_consolidate_repair_diagnose_integrity_ceiling(self):
        # Consolidate only the extracted edge inventory, never source imports.
        units = [Unit(str(i), repr((r['source'], r['target'])), 'declared import edge inventory',
                      (f"{r['source']}:{r['line']}",)) for i, r in enumerate(self.refs)]
        consolidated = run_consolidate(units)
        expected = {repr(edge) for edge in self.edges}
        self.assertEqual({u.text for u in consolidated['units']}, expected)
        self.assertEqual(len(consolidated['source_map']), len(units))
        self.assertGreater(consolidated['removed_count'], 0)
        # Deliberately remove an observed edge; the real source is unchanged.
        missing = sorted(expected)[0]
        retained = expected - {missing}
        broken = '\n'.join(sorted(retained))
        restored = '\n'.join(sorted(expected))
        result = run_repair(broken, {'restored': restored, 'loss': ''},
                            {'complete': lambda s: set(s.splitlines()) == expected,
                             'retain': lambda s: retained <= set(s.splitlines())}, ['retain'])
        self.assertEqual(result['accepted'], ('restored',))
        self.assertEqual(result['assessments']['loss']['status'], 'REJECTED')
        root = run_root_cause(failure='missing declared edge', contrast='complete inventory',
                              recurrence='deliberately omit one known row', root_criterion='known intervention',
                              observations={'missing': missing not in broken.splitlines()},
                              hypotheses=[{'id': 'deliberate omission', 'predictions': {'missing': True},
                                           'causal': True, 'root': True},
                                          {'id': 'no omission', 'predictions': {'missing': False}}], coverage=True)
        self.assertEqual(root['status'], 'UNIQUE_ROOT_IN_FRAME')
        certificate = run_integrity(object_id='edge inventory', direction=FORWARD_REALIZATION,
                                    job='preserve declared edges', basis='extracted source references',
                                    obligations=sorted(expected),
                                    routes=[{'id': 'restored', 'covers': restored.splitlines(),
                                             'terminal_valid': set(restored.splitlines()) == expected}],
                                    completeness=True)
        self.assertEqual(certificate['status'], 'PASS')
        ceiling = run_raise_the_ceiling(frame='edge inventory', baseline=[len(retained)],
                    protections=['retain'], candidates=[{'id': 'restored', 'frame': 'edge inventory',
                    'objectives': [len(expected)], 'protection': {'retain':
                    result['assessments']['restored']['checks']['retain'][0] == 'PASS'}}])
        self.assertEqual(ceiling['frontier'], ('restored',))


class CollaborationRegressionTests(unittest.TestCase):
    def test_goal_drift_and_intermediate_completion(self):
        from Tools.goal import GoalObject, audit_goal_progress
        goal = GoalObject('repository', 'one main branch', 'cleanup', 'verified branches')
        frame = dict(governing=goal, current=goal, outcomes=('one-main',),
                     constraints=('no-paid-runners',), intermediates=('workflow',),
                     witnessed=('workflow', 'no-paid-runners'), claims_complete=True)
        self.assertEqual(audit_goal_progress(**frame)['status'], 'PREMATURE_COMPLETION')
        frame['current'] = GoalObject('repository', 'avoid paid runners', 'cleanup', 'verified branches')
        self.assertEqual(audit_goal_progress(**frame)['status'], 'DRIFT')
        frame.update(current=goal, witnessed=('one-main', 'no-paid-runners'))
        self.assertEqual(audit_goal_progress(**frame)['status'], 'PASS_RELATIVE')
        frame['constraints'] = ('one-main',)
        with self.assertRaises(ValueError): audit_goal_progress(**frame)

    def test_architect_rejects_avoidable_complexity(self):
        from Tools.architect import RouteReview, audit_route_complexity
        def route(id, costs, feasible=True, protected=True):
            return RouteReview(id, 'snapshot', ('cleanup',), feasible, protected, costs, 'audited route')
        routes = [route('archive', (2, 5, 3)), route('direct', (0, 2, 0)),
                  route('unsafe', (0, 0, 0), protected=False)]
        frame = dict(basis='snapshot', required=('cleanup',), chosen='archive', routes=routes)
        result = audit_route_complexity(**frame)
        self.assertEqual(result['status'], 'DOMINATED')
        self.assertEqual(result['simpler_routes'], ('direct',))
        frame['chosen'] = 'direct'
        self.assertEqual(audit_route_complexity(**frame)['status'], 'UNDOMINATED_RELATIVE')
        routes.append(route('unknown', (None, 0, 0)))
        self.assertEqual(audit_route_complexity(**frame)['status'], 'OPEN')

    def test_verify_requires_actual_outcome(self):
        from Tools.verify import Witness, Residual, verify_completion
        rows = (Residual('workflow', 'RESOLVED', ('receipt',)),)
        witnesses = [Witness(i, 'snapshot', 'independent check', 'PASS')
                     for i in ('inventory', 'residual:workflow')]
        frame = dict(basis='snapshot', expected=('workflow',), residuals=rows,
                     witnesses=witnesses, goal_satisfied=True, expected_outcomes=('one-main',))
        self.assertEqual(verify_completion(**frame)['status'], 'OPEN')
        witnesses.append(Witness('outcome:one-main', 'old', 'stale check', 'PASS'))
        self.assertEqual(verify_completion(**frame)['status'], 'OPEN')
        witnesses.append(Witness('outcome:one-main', 'snapshot', 'branch inventory', 'PASS'))
        self.assertEqual(verify_completion(**frame)['status'], 'PASS_RELATIVE')

    def test_icc_guarded_reselects_and_cannot_close_early(self):
        from ICC.icc import Action, ActionReview, Capability, CompletionReview, Delta, run
        called = []
        caps = [Capability(n, '1', n, lambda n=n: called.append(n)) for n in ('plan', 'execute')]
        def review(state, cap, action, receipts):
            return ActionReview('REJECT' if cap.name == 'plan' else 'ADMIT', 'route review')
        frame = dict(goal='one main', required=('cleanup',), discover=lambda s: caps,
                     propose=lambda s,c,r: [Action(n, {}) for n in ('plan', 'execute')] if s.remaining else [],
                     consume=lambda s,r: Delta(proved=(('cleanup', 'receipt'),)),
                     verify=lambda s,r: True, guarded=True, review_action=review, min_distinct_tools=1)
        with self.assertRaises(ValueError): run(**frame)
        result = run(**frame, challenge=lambda s,r: CompletionReview('OPEN', 'outcome not checked'))
        self.assertEqual(result.status, 'OPEN')
        self.assertEqual(called, ['execute'])
        called.clear()
        result = run(**frame, challenge=lambda s,r: CompletionReview(
            'OPEN' if s.remaining else 'PASS_RELATIVE', 'independent branch inventory'))
        self.assertEqual(result.status, 'COMPLETE_RELATIVE')
        self.assertEqual(called, ['execute'])
