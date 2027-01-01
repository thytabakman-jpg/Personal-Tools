from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from Core.collaboration import Application, CollaborationSession
from Core.performance import Metrics
from Core.semantic import Source, Span, OutcomeWitness, source_basis
from ICC.icc import run_grounded, Action, Delta, ActionReview
from Tools.goal import recover_goal_grounded
from test_full_collaboration import fixture_apps, fixture_finding_review, fixture_finding_inventory
import test_grounded_semantics


class PerformanceTests(unittest.TestCase):
    def test_hundred_calls_compact_and_exact_detail(self):
        payload = {'status': 'OPEN', 'findings': ('same finding',), 'document': 'x'*20000}
        s = CollaborationSession((Application('a','A','1','test',lambda session:payload),))
        for i in range(100):
            s.invoke('a',basis=str(i),purpose='check')
        b = s.brief()
        self.assertEqual((s.remaining,b['call_count'],b['groups']), (0,100,(('A','RETURNED',100),)))
        self.assertIn(('status','OPEN',tuple(range(1,101))),b['signals'])
        self.assertLess(len(json.dumps(b)),5000)
        self.assertEqual(s.receipt(100).result,payload)
        detail=s.receipt(100); detail.result['document']='mutated'
        self.assertEqual(s.receipt(100).result,payload)
        self.assertEqual(s.brief(max_signals=0)['omitted_signals'],200)

    def test_delivery_packet_preserves_hidden_and_nested_results(self):
        from dataclasses import dataclass
        @dataclass(frozen=True)
        class Result:
            findings: tuple
        results = ({"status": "OPEN", "findings": {"nested": ["repair A"]}},
                   {"status": "OPEN", "findings": {"nested": ["repair B"]}},
                   Result(("structured finding",)), {"recommendation": "x" * 500})
        session = CollaborationSession((Application('a','A','1','test',
            lambda session, index: results[index]),))
        for index in range(len(results)):
            session.invoke('a', basis='basis', purpose='check', arguments={'index':index})
        brief = session.brief()
        self.assertEqual(brief['signals'], (('status','OPEN',(1,2)),))
        self.assertEqual(brief['detail_required_ids'], (1,2,3,4))
        self.assertEqual(brief['unprojected_ids'], (3,4))
        packet = session.delivery_packet((2,))
        self.assertEqual((packet['status'], packet['included_ids'], packet['excluded_ids']),
                         ('PARTIAL',(2,),(1,3,4)))
        packet['receipts'][0].result['findings']['nested'].append('changed')
        complete = session.delivery_packet()
        self.assertEqual(complete['status'], 'COMPLETE_RELATIVE')
        self.assertEqual(complete['semantic_review'], 'NOT_ESTABLISHED')
        self.assertEqual(complete['excluded_ids'], ())
        self.assertEqual(tuple(r.result for r in complete['receipts']), results)
        for invalid in ((1,1),(99,),(True,)):
            with self.assertRaisesRegex(ValueError, 'INVALID_DELIVERY_CALL_IDS'):
                session.delivery_packet(invalid)

    def test_failed_calls_remain_visible(self):
        def bad(s): raise ValueError('bad')
        s=CollaborationSession((Application('a','A','1','test',bad),))
        s.invoke('a',basis='a',purpose='p')
        self.assertEqual(s.brief(max_signals=0)['attention_ids'],(1,))
        self.assertEqual(s.receipt(1).status,'ERROR')

    def test_exclusive_timing_subtracts_direct_children_once(self):
        m = Metrics()
        with patch('Core.performance.perf_counter_ns', side_effect=(0, 2, 3, 5, 7, 10)):
            with m.span('registered_callback'):
                with m.span('selection'):
                    with m.span('integration'):
                        pass
        self.assertEqual(m.totals, {
            'registered_callback': (1, 5),
            'selection': (1, 3),
            'integration': (1, 2),
        })
        self.assertEqual(sum(ns for _, ns in m.totals.values()), 10)

    def test_single_sink_idempotent_and_no_content(self):
        m=Metrics()
        with m.span('registered_callback'):
            with m.span('selection'): pass
        with tempfile.TemporaryDirectory() as d:
            with patch.dict(os.environ,{'PERSONAL_TOOLS_STATE_DIR':d}):
                self.assertTrue(m.flush()); self.assertTrue(m.flush())
            self.assertEqual([x.name for x in Path(d).iterdir()],['performance.sqlite3'])
            with closing(sqlite3.connect(Path(d)/'performance.sqlite3')) as c:
                self.assertEqual(c.execute('SELECT phase,calls FROM timing ORDER BY phase').fetchall(),[('registered_callback',1),('selection',1)])
                self.assertEqual([x[1] for x in c.execute('PRAGMA table_info(timing)')],['run_id','phase','calls','exclusive_ns'])
        with patch.dict(os.environ,{'PERSONAL_TOOLS_STATE_DIR':''}):
            self.assertFalse(m.flush())

    def run_review_fixture(self, revision, *, stale_final=False):
        fixture = next(x for x in vars(test_grounded_semantics).values() if isinstance(x,type) and issubclass(x,unittest.TestCase) and hasattr(x,'fixture'))
        sources, reviews = fixture().fixture()
        g=recover_goal_grounded(sources,reviews)
        artifact=Source('artifact','Observed productive conversation on one page',coverage='COMPLETE')
        span=Span('artifact',0,len(artifact.text),artifact.text)
        witness=tuple(OutcomeWitness(k,g['admission']['basis'],'challenger','PASS',(span,),source_basis((artifact,))) for k in ('outcome','page'))
        apps,supports=fixture_apps(); session=CollaborationSession(apps)
        ids=tuple(a.application_id for a in apps if a.full_analysis)
        seen=[]
        def observe(state,receipts):
            seen.append(len(receipts))
            return (artifact,), (() if stale_final and len(receipts)>=10 else witness)
        result=run_grounded(g,sources=sources,session=session,producer='primary',observe_outcomes=observe,
            review_action=lambda *args:ActionReview('ADMIT','fixture'),review_support=lambda owner,r:r.tool_id in supports[owner],
            propose=lambda state,caps,receipts:[Action(n,{}) for n in ids if n not in {x.name for x in receipts}],
            consume=lambda state,r:Delta(proved=tuple((k,'fixture') for k in state.remaining)),outcome_revision=revision,
            review_findings=fixture_finding_review, inventory_findings=fixture_finding_inventory, finding_policy='audit')
        return result,seen,session

    def test_revision_reuses_only_unchanged_intermediate_review(self):
        default, old, _=self.run_review_fixture(None)
        new, seen, session=self.run_review_fixture(lambda state,rs:'stable')
        self.assertEqual(default['status'],new['status'])
        self.assertEqual((len(old),seen,len(session.receipts())),(11,[0,10],50))
        self.assertEqual((len(new['verification']), new['outcome_review_reuses']),(2,9))

    def test_revision_changes_and_final_review_is_fresh(self):
        result,seen,_=self.run_review_fixture(lambda state,rs:str(len(rs)//3))
        self.assertEqual(seen,[0,3,6,9,10])
        self.assertEqual(result['status'],'COMPLETE_RELATIVE')
        result,seen,_=self.run_review_fixture(lambda state,rs:'stable',stale_final=True)
        self.assertNotEqual(result['status'],'COMPLETE_RELATIVE')
        self.assertIn(10,seen)
