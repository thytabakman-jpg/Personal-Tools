from dataclasses import dataclass
from pathlib import Path
import json
import tempfile
import unittest

from Core.collaboration import Application, CollaborationSession, read_delivery_packet


class DurableReceiptTests(unittest.TestCase):
    def test_full_packet_survives_session_and_preserves_nested_results_and_inputs(self):
        @dataclass(frozen=True)
        class Detail:
            findings: tuple
            source: str

        result = {'status': 'OPEN', 'detail': Detail(('fix A', 'fix B'), 'x' * 20000)}
        def parent(session, request):
            session.invoke('child', basis='source', purpose='inspect', arguments={'request': request})
            return result
        def child(session, request):
            return {'status': 'OPEN', 'hidden': {'recommendation': request}}
        def fail(session):
            raise ValueError('failure detail')
        session = CollaborationSession((Application('parent', 'Architect', '1', 'parent', parent),
                                        Application('child', 'Goal', '1', 'child', child),
                                        Application('fail', 'Verify', '1', 'fail', fail)))
        session.invoke('parent', basis='source', purpose='inspect', arguments={'request': 'fix C'})
        session.invoke('fail', basis='source', purpose='test')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'receipt.json'
            partial = session.write_delivery_packet(Path(directory) / 'partial.json', (2,))
            self.assertEqual(partial['excluded_ids'], (1, 3))
            self.assertEqual(read_delivery_packet(partial['path'], expected_sha256=partial['sha256'])['packet']['included_ids'], [2])
            locator = session.write_delivery_packet(path)
            with self.assertRaises(FileExistsError):
                session.write_delivery_packet(path)
            del session
            full = read_delivery_packet(path, expected_sha256=locator['sha256'])
            packet = full['packet']; rows = packet['receipts']
            self.assertEqual(packet['included_ids'], [1, 2, 3])
            self.assertEqual(packet['excluded_ids'], [])
            self.assertEqual(packet['semantic_review'], 'NOT_ESTABLISHED')
            self.assertEqual(json.loads(rows[0]['arguments_json']), {'request': 'fix C'})
            self.assertEqual(rows[0]['result']['detail']['findings'], ['fix A', 'fix B'])
            self.assertEqual(rows[0]['result']['detail']['source'], 'x' * 20000)
            self.assertEqual(rows[1]['parent_id'], 1)
            self.assertEqual(rows[1]['result']['hidden']['recommendation'], 'fix C')
            self.assertEqual(rows[2]['status'], 'ERROR')
            self.assertIn('failure detail', rows[2]['error'])
            path.write_bytes(path.read_bytes() + b' ')
            with self.assertRaisesRegex(ValueError, 'RECEIPT_DIGEST_MISMATCH'):
                read_delivery_packet(path, expected_sha256=locator['sha256'])

    def test_unsupported_value_does_not_write_a_lossy_report(self):
        session = CollaborationSession((Application('a', 'A', '1', 'test', lambda s: {1: 'not a JSON key'}),))
        session.invoke('a', basis='source', purpose='test')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'receipt.json'
            with self.assertRaisesRegex(ValueError, 'UNSUPPORTED_RECEIPT_VALUE'):
                session.write_delivery_packet(path)
            self.assertFalse(path.exists())
            self.assertEqual(session.receipt(1).result, {1: 'not a JSON key'})
            with self.assertRaisesRegex(ValueError, 'ABSOLUTE_PRIVATE_RECEIPT_PATH_REQUIRED'):
                session.write_delivery_packet('relative.json')

    def test_active_session_cannot_claim_complete_export(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'receipt.json'
            def active(session):
                with self.assertRaisesRegex(ValueError, 'ACTIVE_SESSION_EXPORT_NOT_COMPLETE'):
                    session.write_delivery_packet(path)
                return 'done'
            session = CollaborationSession((Application('a', 'A', '1', 'test', active),))
            result = session.invoke('a', basis='source', purpose='test')
            self.assertEqual(result.status, 'RETURNED')
            self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()
