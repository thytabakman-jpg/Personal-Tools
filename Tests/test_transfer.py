import unittest
from Tools.transfer import Proposal, assess
class TestTransfer(unittest.TestCase):
    def test_open(self): self.assertEqual(assess(Proposal('s','t','i','j','p'))['status'],'OPEN')
    def test_proposal(self):
        r=assess(Proposal('s','t','i','j','p','PASS','PASS','PASS','FAIL','PASS')); self.assertEqual(r['status'],'PROPOSED_RELATIVE'); self.assertFalse(r['mutation_authorized'])
    def test_reject(self): self.assertEqual(assess(Proposal('s','t','i','j','p',license='FAIL'))['status'],'REJECT')
    def test_covered(self): self.assertEqual(assess(Proposal('s','t','i','j','p',existing='PASS'))['status'],'ALREADY_COVERED')
