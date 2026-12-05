import unittest
from Tools.project_manager import Work, frontier
class TestProjectManager(unittest.TestCase):
    def test_frontier(self): self.assertEqual(frontier([Work('a'),Work('b',('a',))])['ready'],('a',))
    def test_authority(self): self.assertIn('AUTHORITY',frontier([Work('a',mutation=True)])['blocked']['a'])
    def test_evidence(self): self.assertEqual(frontier([Work('a',status='DONE')])['status'],'OPEN')
    def test_done(self): self.assertEqual(frontier([Work('a',status='DONE',evidence='receipt')])['status'],'COMPLETE_RELATIVE')
