import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('native_state_store.sh')


class NativeStateStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.remote = root / 'remote.git'
        self.repo = root / 'repo'
        self.state = root / 'state'
        self.run_git('init', '--bare', str(self.remote), cwd=root)
        self.run_git('clone', str(self.remote), str(self.repo), cwd=root)
        self.run_git('config', 'user.name', 'Test')
        self.run_git('config', 'user.email', 'test@example.invalid')
        (self.repo / 'state.json').write_text('{"schema":1}\n')
        self.run_git('add', 'state.json')
        self.run_git('commit', '-m', 'Original state')
        self.run_git('push', 'origin', 'HEAD:refs/heads/execution-state')

    def run_git(self, *args, cwd=None):
        return subprocess.run(['git', *args], cwd=cwd or self.repo, check=True,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()

    def run_store(self, *args, check=True):
        return subprocess.run(['bash', str(SCRIPT), *map(str, args)], cwd=self.repo,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=check)

    def test_migrates_history_without_changes_and_updates_tag(self):
        old = self.run_git('rev-parse', 'HEAD')
        recovered = self.run_store('recover', self.state).stdout.strip()
        self.assertEqual(recovered, '')
        self.run_store('persist', self.state, recovered)
        self.assertEqual(self.run_git('rev-parse', 'refs/tags/persistent-native-state', cwd=self.remote), old)
        self.run_git('worktree', 'remove', str(self.state))
        recovered = self.run_store('recover', self.state).stdout.strip()
        self.assertEqual(recovered, old)
        (self.state / 'state.json').write_text('{"schema":1,"next":true}\n')
        self.run_store('persist', self.state, recovered)
        new = self.run_git('rev-parse', 'refs/tags/persistent-native-state', cwd=self.remote)
        self.assertNotEqual(new, old)
        self.run_git('merge-base', '--is-ancestor', old, new, cwd=self.remote)

    def test_rejects_concurrent_state_update(self):
        self.run_store('recover', self.state)
        self.run_store('persist', self.state, '')
        self.run_git('worktree', 'remove', str(self.state))
        expected = self.run_store('recover', self.state).stdout.strip()
        (self.repo / 'new.txt').write_text('new')
        self.run_git('add', 'new.txt')
        self.run_git('commit', '-m', 'Concurrent update')
        self.run_git('push', '--force', 'origin', 'HEAD:refs/tags/persistent-native-state')
        (self.state / 'state.json').write_text('{"schema":1,"changed":true}\n')
        self.assertNotEqual(self.run_store('persist', self.state, expected, check=False).returncode, 0)

    def test_missing_state_fails_closed(self):
        self.run_git('push', 'origin', ':refs/heads/execution-state')
        self.assertNotEqual(self.run_store('recover', self.state, check=False).returncode, 0)


if __name__ == '__main__':
    unittest.main()
