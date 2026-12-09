import unittest
from hashlib import sha256
from Tools import prose as m

class TestMT(unittest.TestCase):
    def setUp(self):
        self.text = 'Complete means complete.'
        self.digest = sha256(self.text.encode()).hexdigest()
        self.occ = [('a', 0, 8), ('b', 15, 23)]
    def row(self, key='a', role='BEARING', binding='BOUND', support='EXACT', sense='s', artifact='doc', source='review'):
        return (key, role, binding, support, sense, artifact, source, self.digest, 'f')
    def audit(self, rows=(), **kwargs):
        return m.audit_load_bearing_words(self.text, frame='f', occurrences=self.occ, evidence=rows, **kwargs)
    def test_distinct_occurrences(self):
        r=self.audit([self.row(),self.row('b',binding='AMBIGUOUS')],coverage_source='census')
        self.assertEqual([x['status'] for x in r['findings']],['EXACT_RELATIVE','OVERLOADED'])
        self.assertEqual(r['residuals'],('b',))
    def test_relative_coverage(self):
        rows=[self.row(),self.row('b',role='NON_BEARING')]
        self.assertEqual(self.audit(rows)['status'],'OPEN')
        self.assertEqual(self.audit(rows,coverage_source='census')['status'],'PASS_RELATIVE')
    def test_all_five_conditions(self):
        for support,status in [('EXACT','EXACT_RELATIVE'),('PARTIAL','PARTIAL'),('KNOWN_OPEN','KNOWN_UNRESOLVED'),('ABSENT','UNREPRESENTED'),('OPEN','OPEN')]:
            with self.subTest(support=support):
                self.assertEqual(self.audit([self.row(support=support)])['findings'][0]['status'],status)
    def test_conflict_and_missing(self):
        r=self.audit([self.row(),self.row(sense='different')])
        self.assertEqual([x['status'] for x in r['findings']],['CONFLICTING_EVIDENCE','OPEN'])
    def test_stale_or_invalid_evidence(self):
        for row in [self.row()[:-2]+('bad','f'),self.row()[:-1]+('bad',),self.row(sense=None),self.row(artifact=None),self.row('unknown')]:
            with self.assertRaises(ValueError): self.audit([row])
    def test_empty_inventory_is_open(self):
        self.assertEqual(m.audit_load_bearing_words(self.text,frame='f',occurrences=[],coverage_source='census')['status'],'OPEN')
    def test_bad_spans(self):
        for rows in [[('a',0,0)],[('a',True,8)],[('a',0,8),('b',0,8)],[('a',0,100)]]:
            with self.assertRaises(ValueError): m.audit_load_bearing_words(self.text,frame='f',occurrences=rows)
    def test_unbound_exact_stays_open(self):
        self.assertEqual(self.audit([self.row(binding='OPEN')])['findings'][0]['status'],'OPEN')

if __name__=='__main__': unittest.main()
