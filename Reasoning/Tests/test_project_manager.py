import unittest
from Tools.project_manager import Work, frontier
class TestProjectManager(unittest.TestCase):
    def test_frontier(self): self.assertEqual(frontier([Work('a'),Work('b',('a',))])['ready'],('a',))
    def test_authority(self): self.assertIn('AUTHORITY',frontier([Work('a',mutation=True)])['blocked']['a'])
    def test_evidence(self): self.assertEqual(frontier([Work('a',status='DONE')])['status'],'OPEN')
    def test_done(self): self.assertEqual(frontier([Work('a',status='DONE',evidence='receipt')])['status'],'COMPLETE_RELATIVE')

    def test_scalar_dependencies_cannot_unlock_work(self):
        done=Work('a',status='DONE',evidence='receipt')
        with self.assertRaises(ValueError): frontier([done,Work('b','a')])
    def test_invalid_work_inventory(self):
        for row in [Work(' ',()),Work('a',mutation=1),Work('a',evidence=None),Work('a',dependencies=(None,)),None]:
            with self.assertRaises(ValueError): frontier([row])
    def test_dependency_iterator_snapshot(self):
        self.assertEqual(frontier([Work('a',iter(('b',)))])['blocked']['a'],('DEPENDENCY:b',))
