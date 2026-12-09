import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from Core.activation import verify_release
from Tools.repair import audit_load_bearing_terms


class ContinuityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root/'Tools').mkdir()
        self.file = self.root/'Tools/example.py'
        data = b'def x(): return 1\n'
        self.file.write_bytes(data)
        self.commit = 'a'*40
        self.manifest = self.root/'manifest.json'
        self.manifest.write_text(json.dumps({'source_commit':self.commit,'python_files_git_blob_sha1':{'Tools/example.py':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}}))

    def test_exact_release(self):
        r=verify_release(self.root,expected_commit=self.commit)
        self.assertEqual((r['status'],r['verified_files']),('VERIFIED_RELATIVE',1))

    def test_tamper(self):
        self.file.write_text('changed')
        with self.assertRaisesRegex(ValueError,'DIGEST_MISMATCH'):
            verify_release(self.root)

    def test_extra_python(self):
        (self.root/'Tools/extra.py').write_text('pass')
        with self.assertRaisesRegex(ValueError,'INVENTORY_MISMATCH'):
            verify_release(self.root)

    def test_wrong_commit(self):
        with self.assertRaisesRegex(ValueError,'SOURCE_COMMIT_MISMATCH'):
            verify_release(self.root,expected_commit='b'*40)

    def test_wrong_manifest_hash(self):
        with self.assertRaisesRegex(ValueError,'MANIFEST_DIGEST_MISMATCH'):
            verify_release(self.root,expected_manifest_sha256='0'*64)

    def test_term_spans_and_boundary(self):
        r=audit_load_bearing_terms({'x':'Full fullish FULL\ncomplete','empty':''},terms=('full','complete'))
        self.assertEqual(r['file_counts'],{'empty':0,'x':3})
        self.assertEqual(r['occurrences'][1]['id'],('x',1,14,'full'))
        self.assertEqual(r['semantic_status'],'OPEN')

    def test_shift_in_one_chain(self):
        source={'x':'Full\nfull'}
        claims=[dict(occurrence=('x',1,1,'full'),chain='inference',sense='transport',evidence='first line'),dict(occurrence=('x',2,1,'full'),chain='inference',sense='semantic',evidence='second line')]
        r=audit_load_bearing_terms(source,terms=('full',),sense_claims=claims)
        self.assertEqual(len(r['sense_shift_candidates']),1)
        claims[1]['chain']='different inference'
        self.assertFalse(audit_load_bearing_terms(source,terms=('full',),sense_claims=claims)['sense_shift_candidates'])

    def test_unmatched_claim(self):
        with self.assertRaisesRegex(ValueError,'UNMATCHED'):
            audit_load_bearing_terms({'x':'Full'},terms=('full',),sense_claims=[dict(occurrence=('x',1,2,'full'),chain='a',sense='b',evidence='c')])
