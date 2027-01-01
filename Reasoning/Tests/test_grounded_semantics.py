import unittest
from dataclasses import replace
from Core.semantic import (Source, Span, Claim, Review, Gap, OutcomeWitness, source_basis,
                            Observation, Hypothesis, QuestionProbe)
from Tools.goal import recover_goal_grounded
from Tools.verify import verify_grounded
from ICC.icc import run_grounded, Action, Delta, ActionReview
from Core.collaboration import CollaborationSession
from test_full_collaboration import fixture_apps, fixture_finding_review, fixture_finding_inventory


class GroundedSemanticsTests(unittest.TestCase):
    def fixture(self, partial=False, exhausted=False):
        text = ('Coverage: begins mid-discussion; meeting still underway at cutoff.\n' if partial else '') + 'A reference that supports a productive conversation. One page. Diagrams aid discussion.'
        source = Source('transcript', text, coverage='COMPLETE', recovery='EXHAUSTED' if exhausted else 'UNTRIED')
        spans = tuple(Span(source.id, text.index(q), text.index(q) + len(q), q) for q in ('productive conversation', 'One page', 'Diagrams aid discussion'))
        claims = tuple(Claim(k, role, span.quote, (span,)) for k, role, span in zip(('outcome', 'page', 'diagram'), ('OUTCOME', 'CONSTRAINT', 'INSTRUMENT'), spans))
        a = Review('primary', source_basis((source,)), ('participant', 'productive conversation', 'meeting', 'mutual clarity'), claims, reviewed_sources=(source.id,))
        return (source,), (a, replace(a, reviewer='challenger'))

    def test_finite_partial_function_contract(self):
        from Core.semantic import _is_partial_function
        domain = {'a', 'b'}
        valid_value = lambda value: isinstance(value, str) and value in {'YES', 'NO'}
        self.assertTrue(_is_partial_function((), domain, valid_value))
        self.assertTrue(_is_partial_function((('a', 'YES'),), domain, valid_value))
        for invalid in ((('a', 'YES'), ('a', 'YES')), (('c', 'YES'),),
                        (('a', 'UNKNOWN'),), (('a',),), [('a', 'YES')]):
            self.assertFalse(_is_partial_function(invalid, domain, valid_value))

    def test_explicit_partial_overrides_complete_flag_and_recovers_first(self):
        s, r = self.fixture(partial=True)
        g = recover_goal_grounded(s, r)
        self.assertEqual((g['status'], g['next_action']), ('OPEN', 'RECOVER'))
        self.assertIsNotNone(g['provisional_recovery'])
        self.assertTrue(g['question'].endswith('?'))
        self.assertTrue(g['missing_information']['candidate_sets'])
        self.assertTrue(g['missing_information']['candidate_sets'][0]['pd']['result']['minimal_sensitive']['clarifying_questions'])
        self.assertEqual(g['missing_information']['candidate_sets'][0]['math']['best_query'][1], 1)

    def test_ask_when_retrieval_exhausted(self):
        s, r = self.fixture(partial=True, exhausted=True)
        g = recover_goal_grounded(s, r)
        self.assertEqual(g['next_action'], 'ASK')
        self.assertIn('transcript', g['question'])
        self.assertIsNone(g['recovery'])
        self.assertEqual(run_grounded(g, sources=s, session=None, producer='p', observe_outcomes=None, review_action=None, review_support=None, propose=None, consume=None)['next_action'], 'ASK')

    def test_complete_no_question_and_instrument_distinct(self):
        s, r = self.fixture()
        g = recover_goal_grounded(s, r)
        self.assertEqual((g['status'], g['question']), ('CLOSED_RELATIVE', None))
        self.assertEqual(g['admission']['claims']['diagram'][0], 'INSTRUMENT')

    def test_missing_attachment_detected(self):
        s, r = self.fixture()
        missing = Source('attachment', None, recovery='EXHAUSTED')
        g = recover_goal_grounded(s + (missing,), r)
        self.assertEqual(g['next_action'], 'ASK')
        self.assertIn('attachment', g['question'])

    def test_alternative_goal_and_same_reviewer_cannot_close(self):
        s, r = self.fixture()
        for other in (replace(r[1], proposal=('make', 'a diagram', 'paper', 'exists')), r[0]):
            self.assertEqual(recover_goal_grounded(s, (r[0], other))['status'], 'OPEN')

    def test_invalid_span_and_stale_review(self):
        s, r = self.fixture()
        bad = replace(r[1].claims[0], spans=(Span('transcript', 0, 3, 'invented'),))
        for other in (replace(r[1], claims=(bad,) + r[1].claims[1:]), replace(r[1], basis='stale')):
            self.assertEqual(recover_goal_grounded(s, (r[0], other))['status'], 'OPEN')

    def test_declared_nonmaterial_uncertainty_continues(self):
        s, r = self.fixture()
        g = recover_goal_grounded(s, (r[0], replace(r[1], gaps=(Gap('colour', 'transcript', 'Colour unspecified', 'CONTINUE'),))))
        self.assertEqual(g['status'], 'CLOSED_RELATIVE')

    def test_missing_source_review_and_excerpt_disclosure(self):
        s, r = self.fixture()
        self.assertEqual(recover_goal_grounded(s, (r[0], replace(r[1], reviewed_sources=())))['status'], 'OPEN')
        partial, _ = self.fixture(partial=True)
        excerpt = (replace(partial[0], scope='EXCERPT'),)
        g = recover_goal_grounded(excerpt, ())
        self.assertEqual(g['admission']['gaps'][0].route, 'CONTINUE')
        self.assertEqual(g['status'], 'OPEN')

    def test_plan_waits_for_goal_and_rejects_wrong_binding(self):
        from Tools.plan import run_plan_grounded
        s, r = self.fixture(partial=True)
        self.assertEqual(run_plan_grounded(recover_goal_grounded(s, r), None, sources=s)['next_action'], 'RECOVER')
        s, r = self.fixture()
        with self.assertRaisesRegex(ValueError, 'PLAN_NOT_BOUND'):
            run_plan_grounded(recover_goal_grounded(s, r), None, sources=s)

    def test_workflow_reviews_incomplete_source_before_retrieval(self):
        from Tools.goal import recover_goal_task
        s, r = self.fixture(partial=True)
        calls, reviewed = [], []
        _, exhausted_reviews = self.fixture(partial=True, exhausted=True)
        def primary(sources):
            reviewed.append(('primary', sources))
            return r[0] if sources[0].recovery == 'UNTRIED' else exhausted_reviews[0]
        def challenger(sources):
            reviewed.append(('challenger', sources))
            return r[1] if sources[0].recovery == 'UNTRIED' else exhausted_reviews[1]
        def retrieve(sources, gaps):
            calls.append(gaps)
            return (replace(sources[0], recovery='EXHAUSTED'),)
        g = recover_goal_task(s, primary_review=primary, independent_review=challenger, retrieve=retrieve)
        self.assertEqual(g['next_action'], 'ASK')
        self.assertEqual((len(calls), len(g['retrieval_attempts'])), (1, 1))
        self.assertEqual([name for name, _ in reviewed], ['primary', 'challenger', 'primary', 'challenger'])
        self.assertTrue(g['provisional_recovery'])
        with self.assertRaisesRegex(ValueError, 'RETRIEVAL_CHANGED_SOURCE_SCOPE'):
            recover_goal_task(s, primary_review=primary, independent_review=challenger,
                              retrieve=lambda sources, gaps: (replace(sources[0], scope='EXCERPT'),))

    def test_workflow_without_retrieval_still_returns_best_effort_goal_and_question(self):
        from Tools.goal import recover_goal_task
        s, r = self.fixture(partial=True)
        seen = []
        def primary(sources):
            seen.append(('primary', sources))
            return r[0]
        def challenger(sources):
            seen.append(('challenger', sources))
            return r[1]
        g = recover_goal_task(s, primary_review=primary, independent_review=challenger)
        self.assertEqual(g['next_action'], 'ASK')
        self.assertEqual(g['status'], 'OPEN')
        self.assertIsNone(g['recovery'])
        self.assertEqual(g['provisional_recovery']['status'], 'PROVISIONAL_RELATIVE')
        self.assertEqual(len(seen), 2)
        self.assertIn('complete intended scope', g['question'])
        self.assertTrue(g['clarifying_questions'])

    def test_workflow_runs_separate_source_only_reviews(self):
        from Tools.goal import recover_goal_task
        s, r = self.fixture()
        seen = []
        def primary(sources):
            seen.append(sources)
            return r[0]
        def challenger(sources):
            seen.append(sources)
            return r[1]
        g = recover_goal_task(s, primary_review=primary, independent_review=challenger)
        self.assertEqual((g['status'], seen), ('CLOSED_RELATIVE', [s, s]))
        with self.assertRaisesRegex(ValueError, 'DISTINCT_REVIEW'):
            recover_goal_task(s, primary_review=primary, independent_review=primary)

    def test_configured_gate_preserved(self):
        s, r = self.fixture()
        self.assertEqual(recover_goal_grounded(s, r, configured=True)['status'], 'OPEN')

    def test_pd_and_minimax_rank_questions_against_candidate_goal_effects(self):
        s, reviews = self.fixture()
        source = s[0]
        span = Span(source.id, 0, 12, source.text[:12])
        gap = Gap('missing-context', 'transcript', 'A material context item is missing', 'ASK',
                  'What happened in the missing context?')
        observations = (Observation('observed-context', 'interrupted', (span,)),)
        hypotheses = (
            Hypothesis('h1', gap.id, 'Earlier discussion concerned immediate safety', 'GOAL_SAFETY',
                       (span,), (('observed-context', 'interrupted'),)),
            Hypothesis('h2', gap.id, 'Earlier discussion concerned scheduling', 'GOAL_SCHEDULING',
                       (span,), (('observed-context', 'scheduled'),)),
            Hypothesis('h3', gap.id, 'Earlier discussion concerned another interruption', 'GOAL_OTHER',
                       (span,), (('observed-context', 'interrupted'),)),
        )
        questions = (
            QuestionProbe('q-sensitive', gap.id, 'Was immediate safety discussed?',
                          (('h1', 'YES'), ('h2', 'NO'), ('h3', 'NO')), (span,), 0.1),
            QuestionProbe('q-insensitive', gap.id, 'Was the meeting held?',
                          (('h1', 'YES'), ('h2', 'YES'), ('h3', 'YES')), (span,), 0.1),
        )
        primary = replace(reviews[0], gaps=(gap,), observations=observations,
                          hypotheses=hypotheses, questions=questions)
        challenger = replace(reviews[1], gaps=(gap,), observations=observations,
                             hypotheses=hypotheses, questions=questions)
        g = recover_goal_grounded(s, (primary, challenger))
        self.assertEqual(g['status'], 'OPEN')
        self.assertEqual(g['question'], 'Was immediate safety discussed?')
        analysis = g['missing_information']['candidate_sets'][0]
        self.assertEqual(analysis['inference']['status'], 'OPEN')
        self.assertEqual(analysis['inference']['remaining_ids'], ('h1', 'h3'))
        self.assertEqual(analysis['pd']['status'], 'RELATIVE_CLOSE')
        self.assertEqual(analysis['pd']['result']['minimal_sensitive']['clarifying_questions'], ((0,),))
        self.assertEqual(analysis['math']['best_query'], (0, 1))

    def test_stale_candidate_review_does_not_drive_question_ranking(self):
        s, reviews = self.fixture(partial=True)
        source = s[0]
        span = Span(source.id, 0, 12, source.text[:12])
        gap = Gap('stale-gap', 'transcript', 'A missing context item', 'ASK',
                  'Was the missing context about immediate safety?')
        stale = replace(reviews[0], basis='stale', gaps=(gap,),
                        observations=(Observation('fact', 'interrupted', (span,)),),
                        hypotheses=(Hypothesis('candidate', gap.id, 'Safety discussion', 'GOAL_SAFETY',
                                               (span,), (('fact', 'interrupted'),)),),
                        questions=(QuestionProbe('probe', gap.id, 'Was immediate safety discussed?',
                                                 (('candidate', 'YES'),), (span,), 0.1),))
        g = recover_goal_grounded(s, (stale, reviews[1]))
        self.assertEqual(g['status'], 'OPEN')
        self.assertIn('complete intended scope', g['question'])
        self.assertFalse(any(row.get('reviewer') == 'primary' for row in g['missing_information']['question_analysis']))

    def test_independent_outcome_review_and_icc(self):
        s, r = self.fixture()
        g = recover_goal_grounded(s, r)
        artifact = Source('artifact', 'Observed productive conversation on one page', coverage='COMPLETE')
        span = Span('artifact', 0, len(artifact.text), artifact.text)
        witness = tuple(OutcomeWitness(k, g['admission']['basis'], 'challenger', 'PASS', (span,), source_basis((artifact,))) for k in ('outcome', 'page'))
        self.assertEqual(verify_grounded(g, (artifact,), witness, sources=s, producer='primary')['status'], 'PASS_RELATIVE')
        self.assertEqual(verify_grounded(g, (artifact,), witness, sources=s, producer='challenger')['status'], 'OPEN')
        self.assertEqual(verify_grounded(g, (artifact,), witness[:1], sources=s, producer='primary')['status'], 'OPEN')
        self.assertEqual(verify_grounded(g, (), (), sources=s, producer='primary')['status'], 'OPEN')
        self.assertEqual(verify_grounded(g, (replace(artifact, text=artifact.text + ' changed'),), witness, sources=s, producer='primary')['status'], 'OPEN')
        from dataclasses import replace as dc_replace
        def pending_review(packet, basis):
            rows = fixture_finding_review(packet, basis)
            first = dc_replace(rows[0], findings=(dc_replace(rows[0].findings[0], disposition='UNRESOLVED'),) + rows[0].findings[1:])
            return (first,) + rows[1:]
        def empty_review(packet, basis):
            return tuple(dc_replace(row, findings=()) for row in fixture_finding_review(packet, basis))
        def invented_review(packet, basis):
            return tuple(dc_replace(row, findings=tuple(dc_replace(f, evidence_spans=(Span('fabricated', 0, 1, 'x'),))
                         for f in row.findings)) for row in fixture_finding_review(packet, basis))
        for evidence, reviewer, inventory, expected in (((), fixture_finding_review, fixture_finding_inventory, 'OPEN'),
                (witness, None, fixture_finding_inventory, 'OPEN'),
                (witness, pending_review, fixture_finding_inventory, 'OPEN'),
                (witness, empty_review, fixture_finding_inventory, 'OPEN'),
                (witness, invented_review, fixture_finding_inventory, 'OPEN'),
                (witness, fixture_finding_review, None, 'OPEN'),
                (witness, fixture_finding_review, fixture_finding_inventory, 'COMPLETE_RELATIVE')):
            apps, supports = fixture_apps()
            session = CollaborationSession(apps)
            ids = tuple(a.application_id for a in apps if a.full_analysis)
            result = run_grounded(g, sources=s, session=session, producer='primary',
                observe_outcomes=lambda state, receipts: ((artifact,), evidence),
                review_action=lambda *args: ActionReview('ADMIT', 'bounded fixture'),
                review_findings=reviewer, inventory_findings=inventory, finding_policy='audit',
                review_support=lambda owner, receipt: receipt.tool_id in supports[owner],
                propose=lambda state, caps, receipts: [Action(n, {}) for n in ids if n not in {x.name for x in receipts}],
                consume=lambda state, receipt: Delta(proved=tuple((k, 'fixture assertion') for k in state.remaining)))
            self.assertEqual(result['status'], expected)
            self.assertEqual(len(session.receipts()), 50)
            if evidence:
                self.assertEqual(result['finding_accountability']['status'],
                                 'ACCOUNTED_RELATIVE' if expected == 'COMPLETE_RELATIVE' else 'OPEN')
