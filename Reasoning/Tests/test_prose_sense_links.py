import unittest
from hashlib import sha256
from Tools.prose import audit_sense_links


class TestSenseLinks(unittest.TestCase):
    def setUp(self):
        self.text = 'Saved means saved.'
        self.occurrences = [('a', 0, 5), ('b', 12, 17)]
        self.digest = sha256(self.text.encode()).hexdigest()

    def evidence(self, right='durable', left='local'):
        return [(key, 'BEARING', 'BOUND', 'EXACT', sense, 'artifact', 'review', self.digest, 'frame')
                for key, sense in [('a', left), ('b', right)]]

    def run_audit(self, rows, links=None, coverage='declared inventory'):
        if links is None:
            links = [('l', 'a', 'b', 'SAME_REQUIRED', 'declared inference')]
        return audit_sense_links(self.text, frame='frame', occurrences=self.occurrences,
                                 evidence=rows, links=links, coverage_source=coverage)

    def test_equivocation_relative(self):
        r = self.run_audit(self.evidence())
        self.assertEqual(r['status'], 'FAIL_RELATIVE')
        self.assertEqual(r['failed'], ('l',))

    def test_equal_bound_senses(self):
        self.assertEqual(self.run_audit(self.evidence(right='local'))['status'], 'PASS_RELATIVE')

    def test_legitimate_distinction(self):
        self.assertEqual(self.run_audit(self.evidence(), [('l','a','b','DISTINCT_ALLOWED','review')])['status'], 'PASS_RELATIVE')

    def test_unresolved_evidence_and_inventory(self):
        self.assertEqual(self.run_audit(self.evidence()[:1])['status'], 'OPEN')
        self.assertEqual(self.run_audit(self.evidence(), [])['status'], 'OPEN')
        self.assertEqual(self.run_audit(self.evidence(right='local'), coverage=None)['status'], 'OPEN')

    def test_invalid_link(self):
        for links in [[('l','a','a','SAME_REQUIRED','review')], [('l','a','missing','SAME_REQUIRED','review')],
                      [('l','a','b','bad','review')], [('l','a','b','SAME_REQUIRED','')]]:
            with self.assertRaises(ValueError): self.run_audit(self.evidence(), links)
