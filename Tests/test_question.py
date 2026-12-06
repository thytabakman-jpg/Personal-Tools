import unittest
from Tools.question import Candidate, select
class TestQuestion(unittest.TestCase):
    def test_dominance(self):
        a=Candidate('a','A?',(1,1,1,1),(0,0),('e',)); b=Candidate('b','B?',(0,1,1,1),(0,1),('e',))
        self.assertEqual(select([a,b])['selected'],('a',))
    def test_tie(self):
        rows=[Candidate(i,i,(1,0,0,0),(0,0),('e',)) for i in ('a','b')]
        self.assertEqual(select(rows)['status'],'TIE')
    def test_no_evidence(self):
        self.assertEqual(select([Candidate('a','A?',(1,1,1,1),(0,0),())])['status'],'OPEN')
    def test_duplicate(self):
        a=Candidate('a','A?',(1,1,1,1),(0,0),('e',))
        with self.assertRaises(ValueError): select([a,a])

    def test_scalar_or_mapping_evidence_remains_pending(self):
        for evidence in ('e',{'e':True},None,1):
            with self.subTest(evidence=evidence):
                self.assertEqual(select([Candidate('a','A?',(1,1,1,1),(0,0),evidence)])['status'],'OPEN')
    def test_invalid_identity_and_blocked_flag(self):
        for identity,question,blocked in ((' ','A?',False),('a',' ',False),(1,'A?',False),('a','A?',0)):
            with self.subTest(identity=identity,question=question,blocked=blocked), self.assertRaises(ValueError):
                select([Candidate(identity,question,(1,1,1,1),(0,0),('e',),blocked)])
