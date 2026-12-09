"""Tests of persistent retry, deduplication and bounded job admission."""
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch
from Maintenance import portfolio_runner as q


class QueueTests(unittest.TestCase):
    def test_pending(self):
        f = {job: "new" for job in q.JOBS}
        state = {"jobs": {}}
        self.assertEqual(q.pending(state, f), list(q.JOBS))
        state["jobs"] = {job: {"fingerprint": "new", "status": "PASS", "attempts": 1}
                         for job in q.JOBS}
        self.assertEqual(q.pending(state, f), [])
        row = state["jobs"][q.JOBS[0]]
        row.update(status="FAIL")
        self.assertEqual(q.pending(state, f), [q.JOBS[0]])
        row.update(attempts=q.MAX_ATTEMPTS)
        self.assertEqual(q.pending(state, f), [])
        f[q.JOBS[0]] = "changed"
        self.assertEqual(q.pending(state, f), [q.JOBS[0]])

    def test_persist_resume_and_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp)
            calls = []
            def execute(root, job):
                calls.append(job)
                return job != q.JOBS[0], {"test": True}
            with patch.object(q, "selected_paths", return_value=[]), \
                 patch.object(q, "fingerprint", return_value="pin"), \
                 patch.object(q, "git", return_value=b"abc"):
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertCountEqual(calls, q.JOBS)
                calls.clear()
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertEqual(calls, [q.JOBS[0]])
                calls.clear()
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertEqual(calls, [])
                self.assertEqual(q.load_state(state_dir / "state.json")["jobs"][q.JOBS[0]]["attempts"], 2)

    def test_reject_invalid_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "state.json"
            q.atomic_json(p, {"schema": 999, "jobs": {}})
            with self.assertRaises(ValueError):
                q.load_state(p)

    def test_only_known_commands(self):
        with self.assertRaises(ValueError):
            q.execute(Path("."), "arbitrary shell command")


if __name__ == "__main__":
    unittest.main()
