import unittest
from github_maintenance import plan


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        self.r = dict(full_name='owner/repo', default_branch='main',
                      default_sha='a'*40, visibility='public', private=False,
                      delete_branch_on_merge=False)
        self.b = dict(name='repair/test', sha='b'*40, protected=False,
                      open_pr=False, ahead_by=0, default_sha='a'*40)

    def test_eligible(self):
        p = plan(self.r, [self.b], public_runner_authorized=True)
        self.assertEqual(p['eligible'], {'repair/test': 'b'*40})
        self.assertTrue(p['runner_allowed'])
        self.assertEqual(p['settings_action'], 'enable')

    def test_private_and_unknown(self):
        for delta in ({'private': True}, {'visibility': 'private'}, {'private': None}):
            self.assertFalse(plan(self.r | delta, [self.b], public_runner_authorized=True)['runner_allowed'])
        self.assertFalse(plan(self.r, [self.b])['runner_allowed'])

    def test_retains_unsafe_candidates(self):
        for delta in ({'name':'main'}, {'protected':True}, {'protected':None},
                      {'open_pr':True}, {'open_pr':None}, {'ahead_by':1},
                      {'ahead_by':False}, {'default_sha':'c'*40}, {'sha':'bad'}):
            self.assertFalse(plan(self.r, [self.b | delta], public_runner_authorized=True)['eligible'])

    def test_rejects_invalid_and_duplicate(self):
        for name in ('../main', 'bad;command', '-option', 'x/.hidden', 'x.lock'):
            with self.assertRaises(ValueError):
                plan(self.r, [self.b | {'name':name}])
        with self.assertRaises(ValueError):
            plan(self.r, [self.b, self.b])

    def test_unknown_settings(self):
        self.assertEqual(plan(self.r | {'delete_branch_on_merge':None}, [])['settings_action'], 'verify')

    def test_workflow(self):
        from github_maintenance import workflow
        s = workflow(self.r, [self.b], 'maintenance/cleanup-123', public_runner_authorized=True)
        self.assertIn("branches: ['maintenance/cleanup-123']", s)
        self.assertIn('repair/test ' + 'b'*40, s)
        self.assertIn('--force-with-lease', s)
        self.assertIn('base=$branch', s)
        self.assertIn('base=$temp', s)
        self.assertIn('timeout-minutes: 5', s)
        for repo, branch, auth in ((self.r, 'main', True), (self.r, 'maintenance/cleanup-123', False),
                                  (self.r | {'private':True}, 'maintenance/cleanup-123', True)):
            with self.assertRaises(ValueError):
                workflow(repo, [self.b], branch, public_runner_authorized=auth)
