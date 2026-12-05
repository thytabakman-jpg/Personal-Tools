import unittest
from Tools.search import Document, search
class TestSearch(unittest.TestCase):
    def test_rank(self):
        r=search('red blue',['a','b'],[Document('a','red','s'),Document('b','red blue','t')]); self.assertEqual(r['matches'][0][0].id,'b')
    def test_missing(self): self.assertEqual(search('red',['a'],[])['status'],'OPEN')
    def test_no_match(self): self.assertEqual(search('red',['a'],[Document('a','blue','s')])['matches'],())
