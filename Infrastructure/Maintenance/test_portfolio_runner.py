"""Tests of persistent retry, deduplication and bounded job admission."""
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch
from Infrastructure.Maintenance import portfolio_runner as q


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
                 patch.object(q, "project_jobs", return_value={}), \
                 patch.object(q, "fingerprint", return_value="pin"), \
                 patch.object(q, "git", return_value=b"a" * 40):
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertCountEqual(calls, q.JOBS)
                calls.clear()
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertEqual(calls, [q.JOBS[0]])
                calls.clear()
                self.assertEqual(q.run(Path("."), state_dir, execute), 1)
                self.assertEqual(calls, [])
                self.assertEqual(q.load_state(state_dir / "state.json")["jobs"][q.JOBS[0]]["attempts"], 2)

    def test_project_intake_and_recovery(self):
        row = {"id": "project-exporter", "repository": "AI-Conversation-Exporter",
               "commit": "a" * 40, "operation": "exporter-regression-preflight",
               "route": "public-standard-read-only"}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / q.INTAKE
            path.parent.mkdir(parents=True)
            path.write_text(__import__("json").dumps({"schema": 1, "jobs": [row]}))
            self.assertEqual(q.project_jobs(root), {row["id"]: row})
            calls = []
            def project_execute(job):
                calls.append(job)
                return True, {"test": True}
            with patch.object(q, "selected_paths", return_value=[]), \
                 patch.object(q, "fingerprint", return_value="pin"), \
                 patch.object(q, "project_fingerprint", return_value="project-pin"), \
                 patch.object(q, "git", return_value=b"a" * 40):
                self.assertEqual(q.run(root, root / "state", lambda *_: (True, {}), project_execute), 0)
                self.assertEqual(q.run(root, root / "state", lambda *_: (True, {}), project_execute), 0)
            self.assertEqual(calls, [row])
            self.assertEqual(q.load_state(root / "state/state.json")["jobs"][row["id"]]["status"], "PASS")
            self.assertTrue((root / "state/project-exporter.json").is_file())
            for invalid in (dict(row, repository="Research-System"), dict(row, commit="main"),
                            dict(row, route="private-hosted"), dict(row, id="../bad")):
                path.write_text(__import__("json").dumps({"schema": 1, "jobs": [invalid]}))
                with self.assertRaises(ValueError):
                    q.project_jobs(root)

    def test_capability_inventory_persists_and_reopens_on_changed_claim(self):
        from Infrastructure.Maintenance.capability_inventory import KB, check_consumption
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            doc = root / KB
            doc.parent.mkdir(parents=True)
            def write(value):
                doc.write_text("### 3.1 Stable core route-claim register\n| CLAIM-A | " + value + " | b | c | d | e | f | g | h |\n")
            write("first")
            with patch.object(q, "selected_paths", return_value=[KB]), \
                 patch.object(q, "project_jobs", return_value={}), \
                 patch.object(q, "fingerprint", return_value="pin"), \
                 patch.object(q, "git", return_value=b"a" * 40):
                self.assertEqual(q.run(root, root / "state", lambda *_: (True, {})), 0)
                first = q.load_state(root / "state/state.json")["capability_inventory"]
                self.assertEqual(first["status"], "OBSERVED_RELATIVE")
                write("changed")
                self.assertEqual(q.run(root, root / "state", lambda *_: (True, {})), 0)
                second = q.load_state(root / "state/state.json")["capability_inventory"]
                self.assertEqual(len(second["pending"]), 2)
                self.assertEqual(check_consumption(second, document_blob=second["last_known"]["document_blob"], claim_ids=["CLAIM-A"]), "OPEN")
                self.assertEqual(q.run(root, root / "state", lambda *_: (True, {})), 0)
                self.assertEqual(q.load_state(root / "state/state.json")["capability_inventory"], second)

    def test_project_preflight_scope(self):
        row = {"id": "project-paperforge", "repository": "PaperForge",
               "commit": "b" * 40, "operation": "paperforge-regression-preflight",
               "route": "public-standard-read-only"}
        def fetch(repo, commit, path):
            self.assertEqual((repo, commit), ("PaperForge", "b" * 40))
            return b'{"scripts":{"test:run":"vitest run"}}' if path == "package.json" else b"test"
        ok, receipt = q.execute_project(row, fetch=fetch)
        self.assertTrue(ok)
        self.assertEqual(len(receipt["source_sha256"]), 3)
        self.assertIn("not executed", receipt["scope"])
        self.assertFalse(q.execute_project(row, fetch=lambda *_: b"bad JSON")[0])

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
