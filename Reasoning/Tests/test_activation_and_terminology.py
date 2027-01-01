import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from Core.activation import verify_release, describe_operations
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

    def test_extra_benchmark_python(self):
        (self.root/'Benchmarks').mkdir()
        (self.root/'Benchmarks'/'extra.py').write_text('pass')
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


    def test_optional_operation_descriptions_preserve_unknowns(self):
        data = b'"""Example module."""\ndef x(a: int = 1) -> int:\n    """Return a value."""\n    return a\n\ndef y():\n    return 2\n'
        self.file.write_bytes(data)
        m=json.loads(self.manifest.read_text())
        m['python_files_git_blob_sha1']['Tools/example.py']=hashlib.sha1(
            b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        self.manifest.write_text(json.dumps(m))
        r=verify_release(self.root,expected_commit=self.commit)
        report=describe_operations(self.root,r,{'Tools.example':['x','y','dynamic']})
        self.assertEqual(report['status'],'SOURCE_RELATIVE')
        module=report['modules']['Tools.example']
        self.assertEqual(module['module_summary'],'Example module.')
        x,y,dynamic=module['operations']
        self.assertEqual(x['signature'],'x(a: int=1) -> int')
        self.assertEqual(x['summary'],'Return a value.')
        self.assertEqual(x['source_line'],2)
        self.assertIsNone(y['summary'])
        self.assertEqual(dynamic['source_status'],'OPEN')
        with self.assertRaisesRegex(ValueError,'OUTSIDE_VERIFIED'):
            describe_operations(self.root,r,{'Tools.unverified':['x']})

    def test_describe_cli_is_additive_in_isolated_process(self):
        import subprocess
        import sys
        activation=Path(__file__).resolve().parents[1]/'Core'/'activation.py'
        args=[sys.executable,'-I','-B',str(activation),'--root',str(self.root),
              '--expected-commit',self.commit]
        baseline=json.loads(subprocess.check_output(args,text=True))
        described=json.loads(subprocess.check_output(args+['--describe'],text=True))
        self.assertEqual(baseline['operations'],described['operations'])
        self.assertNotIn('operation_details',baseline)
        self.assertEqual(described['operation_details']['modules']['Tools.example']['operations'][0]['name'],'x')
        self.assertEqual(described['fresh_chat'],'OPEN')

    def test_compact_scoped_activation(self):
        import subprocess
        import sys
        activation=Path(__file__).resolve().parents[1]/'Core'/'activation.py'
        args=[sys.executable,'-I','-B',str(activation),'--root',str(self.root),
              '--expected-commit',self.commit]
        compact=json.loads(subprocess.check_output(args+['--verify-only','--compact'],text=True))
        self.assertEqual(compact['verified_files'],1)
        self.assertEqual(compact['python_file_count'],1)
        self.assertNotIn('python_files',compact)
        self.assertNotIn('operations',compact)
        targeted=json.loads(subprocess.check_output(args+['--module','Tools.example','--describe','--compact'],text=True))
        self.assertEqual(targeted['operations'],{'Tools.example':['x']})
        self.assertEqual(targeted['fresh_chat'],'OPEN')
        unknown=subprocess.run(args+['--module','Tools.unknown','--compact'],capture_output=True,text=True)
        self.assertNotEqual(unknown.returncode,0)
        self.assertEqual(json.loads(unknown.stdout)['reason'],'MODULE_OUTSIDE_VERIFIED_INVENTORY')

    def test_scoped_discovery_does_not_import_unselected_tool_or_development_files(self):
        import subprocess
        import sys
        data=b'raise RuntimeError("unexpected import")\n'
        m=json.loads(self.manifest.read_text())
        for name in ('Tools/unselected.py','Tests/test_never.py','Benchmarks/never.py'):
            f=self.root/name
            f.parent.mkdir(exist_ok=True)
            f.write_bytes(data)
            m['python_files_git_blob_sha1'][name]=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        self.manifest.write_text(json.dumps(m))
        activation=Path(__file__).resolve().parents[1]/'Core'/'activation.py'
        args=[sys.executable,'-I','-B',str(activation),'--root',str(self.root),
              '--expected-commit',self.commit,'--module','Tools.example','--compact']
        result=json.loads(subprocess.check_output(args,text=True))
        self.assertEqual(result['verified_files'],4)
        self.assertEqual(result['operations'],{'Tools.example':['x']})
