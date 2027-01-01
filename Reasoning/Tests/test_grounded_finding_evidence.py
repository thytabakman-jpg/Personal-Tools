from dataclasses import replace
import unittest
from Core.collaboration import Application, CollaborationSession
from Core.finding_review import (Finding, ReceiptReview, FindingInventory,
                                 assess_grounded_findings, diagnostic_paths)
from Core.semantic import Source, Span, source_basis


class GroundedFindingTests(unittest.TestCase):
    def setUp(self):
        self.session = CollaborationSession((Application('a', 'Architect', '1', 'review',
            lambda s: {'status': 'OPEN', 'nested': {'violations': ['repair A', 'repair B']},
                       'other': 'semantic concern'}),))
        self.receipt = self.session.invoke('a', basis='source', purpose='review')
        self.artifact = Source('artifact', 'A repaired; B excluded by scope', coverage='COMPLETE')
        self.basis = source_basis((self.artifact,))
        self.paths = diagnostic_paths(self.receipt)
        self.span = Span('artifact', 0, 10, 'A repaired')
        self.findings = tuple(Finding(str(i), path, 'repair', 'APPLIED', 'verified repair',
                                      'artifact evidence', (self.span,)) for i, path in enumerate(self.paths))
        self.review = ReceiptReview(self.session.metrics.run_id, 1, 'source', self.basis,
                                    'reviewer', 'complete review', self.findings)
        self.inventory = FindingInventory(self.session.metrics.run_id, 1, 'source', self.basis,
                                           'challenger', 'source-only inventory', self.paths)

    def assess(self, review=None, inventory=None, **kw):
        return assess_grounded_findings(self.session, (review or self.review,),
                (inventory or self.inventory,), (self.artifact,), artifact_basis=self.basis,
                producer='producer', **kw)

    def test_exact_evidence_and_inventory(self):
        self.assertEqual(self.paths, (('result', 'nested', 'violations', 0), ('result', 'nested', 'violations', 1)))
        self.assertEqual(self.assess()['status'], 'ACCOUNTED_RELATIVE')
        for span in ((), (replace(self.span, quote='fabricated'),), (replace(self.span, source='invented'),), (replace(self.span, end=99),)):
            bad = replace(self.findings[0], evidence_spans=span)
            report = self.assess(replace(self.review, findings=(bad, self.findings[1])))
            self.assertEqual(report['invalid_evidence'], ((1, '0'),))
            self.assertEqual(report['status'], 'OPEN')

    def test_empty_and_partial_inventories_cannot_hide_explicit_violations(self):
        report = self.assess(replace(self.review, findings=()), replace(self.inventory, paths=()))
        self.assertEqual(report['status'], 'OPEN')
        self.assertEqual(report['missing_diagnostic_paths'], tuple((1, p) for p in self.paths))
        report = self.assess(replace(self.review, findings=self.findings[:1]), replace(self.inventory, paths=self.paths[:1]))
        self.assertEqual(report['missing_diagnostic_paths'], ((1, self.paths[1]),))
        self.assertEqual(report['status'], 'OPEN')

    def test_challenger_disagreement_and_disappearing_semantic_finding(self):
        extra = ('result', 'other')
        challenger = replace(self.inventory, paths=self.paths + (extra,))
        self.assertEqual(self.assess(inventory=challenger)['inventory_disagreements'], ((1, extra),))
        report = self.assess(prior_inventories=(challenger,))
        self.assertEqual(report['missing_prior_inventory_paths'], ((1, extra),))
        self.assertEqual(report['status'], 'OPEN')

    def test_missing_inventory_and_same_reviewer_fail(self):
        report = assess_grounded_findings(self.session, (self.review,), (), (self.artifact,),
                    artifact_basis=self.basis, producer='producer')
        self.assertEqual(report['missing_inventory_ids'], (1,))
        self.assertEqual(report['status'], 'OPEN')
        with self.assertRaisesRegex(ValueError, 'FINDING_REVIEWER_NOT_DISTINCT'):
            self.assess(inventory=replace(self.inventory, reviewer=' REVIEWER '))
        with self.assertRaisesRegex(ValueError, 'STALE_FINDING_ARTIFACTS'):
            assess_grounded_findings(self.session, (self.review,), (self.inventory,),
                (replace(self.artifact, text='changed'),), artifact_basis=self.basis, producer='producer')

    def test_governing_source_supports_rejection_not_application(self):
        source = Source('goal', 'Do not change B', coverage='COMPLETE')
        span = Span('goal', 0, len(source.text), source.text)
        finding = replace(self.findings[1], disposition='REJECTED', evidence_spans=(span,))
        review = replace(self.review, findings=(self.findings[0], finding))
        self.assertEqual(self.assess(review, governing_sources=(source,))['status'], 'ACCOUNTED_RELATIVE')
        review = replace(review, findings=(self.findings[0], replace(finding, disposition='APPLIED')))
        self.assertEqual(self.assess(review, governing_sources=(source,))['status'], 'OPEN')
