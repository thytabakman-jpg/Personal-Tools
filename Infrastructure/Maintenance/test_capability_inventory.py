import tempfile
import unittest
from pathlib import Path
from Infrastructure.Maintenance.capability_inventory import KB, reconcile_inventory, check_consumption, acknowledge_inventory


class CapabilityInventoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.doc = self.root / KB
        self.doc.parent.mkdir(parents=True)
        self.source = self.root / 'Reasoning' / 'Tools' / 'example.py'
        self.source.parent.mkdir(parents=True)
        self.source.write_text('pass\n')
        self.paths = ['Reasoning/Tools/example.py']
        self.write('CLAIM-A')

    def write(self, *ids):
        self.doc.write_text('### 3.1 Stable core route-claim register\n' + ''.join(
            '| ' + key + ' | a | b | c | d | e | f | g | h |\n' for key in ids), encoding='utf-8')

    def run_inventory(self, previous=None, commit='a'*40):
        return reconcile_inventory(self.root, self.paths, commit, previous)

    def test_idempotent_baseline_and_unknown_availability(self):
        state = self.run_inventory()
        self.assertEqual(self.run_inventory(state), state)
        self.assertEqual(state['external_availability'], 'UNKNOWN')
        self.assertEqual(check_consumption(state, document_blob=state['last_known']['document_blob'], claim_ids=['CLAIM-A']), 'PASS_RELATIVE')

    def test_added_removed_and_sticky_pending(self):
        state = self.run_inventory()
        self.write('CLAIM-B')
        current = self.run_inventory(state, 'b'*40)
        self.assertEqual({e['disposition'] for e in current['pending'].values()}, {'ADDED', 'REMOVED', 'CHANGED'})
        self.assertEqual(current, self.run_inventory(current, 'b'*40))
        self.assertEqual(check_consumption(current, document_blob=current['last_known']['document_blob'], claim_ids=['CLAIM-B']), 'OPEN')

    def test_changed_source(self):
        state = self.run_inventory()
        self.source.write_text('x=1\n')
        current = self.run_inventory(state, 'b'*40)
        self.assertEqual(next(iter(current['pending'].values()))['disposition'], 'CHANGED')
        self.assertEqual(check_consumption(current, document_blob=current['last_known']['document_blob'], claim_ids=['CLAIM-A']), 'OPEN')

    def test_failed_probe_preserves_historical_data(self):
        state = self.run_inventory()
        self.doc.unlink()
        current = self.run_inventory(state, 'b'*40)
        self.assertEqual(current['status'], 'OPEN')
        self.assertEqual(current['last_known'], state['last_known'])
        self.assertEqual(check_consumption(current, document_blob=state['last_known']['document_blob'], claim_ids=['CLAIM-A']), 'OPEN')

    def test_stale_basis_and_unknown_claim(self):
        state = self.run_inventory()
        self.assertEqual(check_consumption(state, document_blob='0'*40, claim_ids=['CLAIM-A']), 'STALE')
        self.assertEqual(check_consumption(state, document_blob=state['last_known']['document_blob'], claim_ids=['CLAIM-B']), 'OPEN')

    def test_duplicate_rejected(self):
        self.write('CLAIM-A', 'CLAIM-A')
        self.assertEqual(self.run_inventory()['status'], 'OPEN')

    def test_review_does_not_clear_unrelated_events_or_accept_stale_basis(self):
        state = self.run_inventory()
        self.write('CLAIM-B')
        current = self.run_inventory(state, 'b'*40)
        ids = list(current['pending'])
        with self.assertRaises(ValueError):
            acknowledge_inventory(current, ids, document_blob='0'*40, review_receipt='review')
        partial = acknowledge_inventory(current, ids[:1], document_blob=current['last_known']['document_blob'], review_receipt='review')
        self.assertEqual(len(partial['pending']), len(ids)-1)
        self.assertEqual(len(partial['reviewed']), 1)
        done = acknowledge_inventory(partial, ids[1:], document_blob=current['last_known']['document_blob'], review_receipt='review')
        self.assertEqual(check_consumption(done, document_blob=current['last_known']['document_blob'], claim_ids=['CLAIM-B']), 'PASS_RELATIVE')
