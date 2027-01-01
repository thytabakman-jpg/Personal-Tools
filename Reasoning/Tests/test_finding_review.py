from dataclasses import dataclass, replace
import unittest
from Core.collaboration import Application, CollaborationSession
from Core.finding_review import Finding, ReceiptReview, assess_findings


class FindingReviewTests(unittest.TestCase):
    def setUp(self):
        @dataclass(frozen=True)
        class Detail:
            findings: tuple
        self.session = CollaborationSession((Application('a', 'Architect', '1', 'review',
            lambda s: {'status': 'OPEN', 'detail': Detail(('repair A', 'repair B'))}),))
        self.session.invoke('a', basis='source', purpose='review')
        self.a = Finding('a', ('result', 'detail', 'findings', 0), 'repair A',
                         'APPLIED', 'implemented', 'artifact:line 1')
        self.b = Finding('b', ('result', 'detail', 'findings', 1), 'repair B',
                         'DEFERRED', 'requires approval')
        self.review = ReceiptReview(self.session.metrics.run_id, 1, 'source', 'rev1',
                                    'reviewer', 'Inspected complete nested result', (self.a, self.b))

    def assess(self, reviews, **kwargs):
        return assess_findings(self.session, reviews, artifact_basis='rev1', producer='producer', **kwargs)

    def test_delivery_alone_does_not_close(self):
        self.session.delivery_packet()
        self.assertEqual(self.assess(())['missing_receipt_ids'], (1,))
        self.assertEqual(self.assess((self.review,))['pending_findings'], ((1, 'b', 'DEFERRED'),))
        closed = replace(self.review, findings=(self.a, replace(self.b, disposition='REJECTED', evidence='constraint:scope')))
        self.assertEqual(self.assess((closed,))['status'], 'ACCOUNTED_RELATIVE')
        self.session.invoke('a', basis='source', purpose='repeat')
        self.assertEqual(self.assess((closed,))['missing_receipt_ids'], (2,))

    def test_prior_finding_cannot_disappear(self):
        omitted = replace(self.review, findings=(self.a,))
        result = self.assess((omitted,), prior=(self.review,))
        self.assertEqual(result['missing_prior_findings'], ((1, 'b'),))
        self.assertEqual(result['status'], 'OPEN')
        with self.assertRaisesRegex(ValueError, 'FINDING_IDENTITY_CHANGED'):
            self.assess((replace(self.review, findings=(replace(self.a, description='changed'), self.b)),), prior=(self.review,))

    def test_stale_wrong_session_producer_and_duplicate_fail(self):
        for row in (replace(self.review, artifact_basis='old'), replace(self.review, session_id='other'),
                    replace(self.review, basis='other'), replace(self.review, reviewer='producer')):
            with self.assertRaisesRegex(ValueError, 'INVALID_OR_STALE_REVIEW_BASIS'):
                self.assess((row,))
        with self.assertRaisesRegex(ValueError, 'INVALID_OR_DUPLICATE_RECEIPT_REVIEW'):
            self.assess((self.review, self.review))

    def test_invalid_path_duplicate_finding_and_missing_evidence_fail(self):
        for finding, message in ((replace(self.a, path=('result', 'absent')), 'INVALID_FINDING_PATH'),
                                 (replace(self.a, evidence=''), 'FINDING_EVIDENCE_REQUIRED')):
            with self.assertRaisesRegex(ValueError, message):
                self.assess((replace(self.review, findings=(finding,)),))
        with self.assertRaisesRegex(ValueError, 'INVALID_OR_DUPLICATE_FINDING'):
            self.assess((replace(self.review, findings=(self.a, self.a)),))

    def test_failed_call_requires_explicit_disposition(self):
        def fail(session):
            raise ValueError('fixture failure')
        session = CollaborationSession((Application('a', 'Verify', '1', 'check', fail),))
        session.invoke('a', basis='source', purpose='check')
        row = replace(self.review, session_id=session.metrics.run_id, findings=())
        result = assess_findings(session, (row,), artifact_basis='rev1')
        self.assertEqual(result['pending_findings'], ((1, '', 'NONRETURNED_CALL_NOT_ACCOUNTED'),))
        self.assertEqual(result['status'], 'OPEN')
