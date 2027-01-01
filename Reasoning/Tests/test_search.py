import unittest
from Tools.search import Document, search
class TestSearch(unittest.TestCase):
    def test_rank(self):
        r=search('red blue',['a','b'],[Document('a','red','s'),Document('b','red blue','t')]); self.assertEqual(r['matches'][0][0].id,'b')
    def test_missing(self): self.assertEqual(search('red',['a'],[])['status'],'OPEN')
    def test_no_match(self): self.assertEqual(search('red',['a'],[Document('a','blue','s')])['matches'],())

    def test_scalar_corpus_cannot_certify_false_coverage(self):
        with self.assertRaises(ValueError):
            search('red', 'ab', [Document('a','red','s'),Document('b','red','s')])
    def test_malformed_query_ids_and_provenance(self):
        for query, ids, docs in [(None,['a'],[]),('red',[[]],[]),('red',['a'],[Document('a','red',None)])]:
            with self.assertRaises(ValueError): search(query,ids,docs)
