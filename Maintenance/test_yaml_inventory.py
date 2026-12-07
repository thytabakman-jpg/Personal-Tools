import tempfile
import subprocess
import unittest
from pathlib import Path

from yaml_inventory import scan_repository, write_reports


class YAMLInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.repo = self.base / "Reaserch"
        self.repo.mkdir()
        self._git("init")
        self._git("config", "user.email", "inventory@example.invalid")
        self._git("config", "user.name", "Inventory Test")
        self._write(".github/workflows/build.yml", "name: build\non: [push]\njobs: {}\n")
        self._write(
            "Research Operations/STATE.yaml",
            "purpose: Current portfolio state\nowner: Research Operations\n"
            "authority: operational_state\nstatus: active\nnested:\n  work_status: active\n",
        )
        self._write("archive/old.yml", "description: Historical record\n")
        self._write("a/STATE.yaml", "status: retired\n")
        self._write("b/STATE.yaml", "status: current\n")
        self._write("settings/config.yml", "description: Runtime configuration\n")
        self._write(
            "docs/README.md",
            "[state](../Research%20Operations/STATE.yaml)\n"
            "Historical source: archive/old.yml\nAmbiguous mention: STATE.yaml\n",
        )
        self._write(
            "tools/loader.py",
            "import yaml\ndata = yaml.safe_load(stream)\n"
            "for path in root.rglob('*.yaml'):\n    pass\n",
        )
        self._git("add", ".")
        self._git("commit", "-m", "test fixture")
        self._write("untracked/new.yml", "purpose: untracked file\n")

    def tearDown(self):
        self.temp.cleanup()

    def _git(self, *args):
        result = subprocess.run(
            ["git", "-C", str(self.repo), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        if result.returncode:
            raise AssertionError(result.stderr.decode("utf-8", errors="replace"))

    def _write(self, relative, content):
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_inventory_counts_tracked_and_untracked(self):
        report = scan_repository(self.repo)
        self.assertEqual(report["summary"]["yaml_total_count"], 7)
        self.assertEqual(report["summary"]["yaml_tracked_count"], 6)
        self.assertEqual(report["summary"]["yaml_untracked_count"], 1)
        self.assertEqual(report["summary"]["work_queue_count"], 7)
        self.assertEqual(len({x["work_item_id"] for x in report["work_queue"]}), 7)
        self.assertTrue(all(x["pipeline_state"] == "DISCOVERED" for x in report["work_queue"]))
        self.assertTrue(report["source"]["commit"])

    def test_tracked_only_excludes_untracked(self):
        report = scan_repository(self.repo, tracked_only=True)
        self.assertEqual(report["summary"]["yaml_total_count"], 6)
        self.assertEqual(report["summary"]["yaml_untracked_count"], 0)

    def test_workflow_and_historical_classification(self):
        report = scan_repository(self.repo, skip_reference_scan=True)
        by_path = {item["path"]: item for item in report["files"]}
        self.assertEqual(by_path[".github/workflows/build.yml"]["primary_category"],
                         "workflow_definition")
        self.assertEqual(by_path["archive/old.yml"]["primary_category"],
                         "historical_or_provenance_candidate")
        self.assertIn("historical_path_signal", by_path["archive/old.yml"]["role_tags"])

    def test_metadata_and_status_are_evidence_not_activity(self):
        report = scan_repository(self.repo, skip_reference_scan=True)
        item = next(x for x in report["files"]
                    if x["path"] == "Research Operations/STATE.yaml")
        self.assertEqual(item["owner"], "Research Operations")
        self.assertEqual(item["authority"], "operational_state")
        self.assertEqual(item["metadata_fields"]["purpose"], "Current portfolio state")
        self.assertEqual(item["root_status_signals"][0]["value"], "active")
        self.assertEqual(item["primary_category"], "state_or_currentness")

    def test_encoded_path_reference_candidate(self):
        report = scan_repository(self.repo)
        matches = [x for x in report["dependency_candidates"]
                   if x["target_path"] == "Research Operations/STATE.yaml"
                   and x["source_path"] == "docs/README.md"
                   and x["reference_kind"] == "url_encoded_path"]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["reference_kind"], "url_encoded_path")
        self.assertEqual(matches[0]["line"], 1)

    def test_basename_reference_is_marked_ambiguous(self):
        report = scan_repository(self.repo)
        matches = [x for x in report["dependency_candidates"]
                   if x["source_path"] == "docs/README.md"
                   and x["reference_kind"] == "basename_only"]
        self.assertEqual(
            {x["target_path"] for x in matches},
            {"Research Operations/STATE.yaml", "a/STATE.yaml", "b/STATE.yaml"},
        )
        self.assertTrue(all(x["ambiguous_alias"] for x in matches))

    def test_dynamic_yaml_consumers_are_separate_signals(self):
        report = scan_repository(self.repo)
        signals = {x["signal"] for x in report["dynamic_yaml_consumer_signals"]}
        self.assertIn("yaml_parser_call", signals)
        self.assertIn("yaml_glob", signals)

    def test_size_limit_is_reported_without_losing_path(self):
        report = scan_repository(self.repo, max_file_bytes=10, skip_reference_scan=True)
        self.assertGreater(report["summary"]["yaml_size_limited_count"], 0)
        self.assertFalse(report["summary"]["content_inspection_complete"])
        self.assertTrue(any(x["path"] == ".github/workflows/build.yml"
                            for x in report["files"]))

    def test_output_files_are_versioned_and_outside_target(self):
        report = scan_repository(self.repo, skip_reference_scan=True)
        outputs = write_reports(report, self.base / "reports")
        self.assertTrue(all(Path(path).is_file() for path in outputs.values()))
        self.assertTrue(all("v1.0" in Path(path).name for path in outputs.values()))
        self.assertTrue(Path(outputs["work_queue"]).is_file())
        self.assertFalse((self.repo / "YAML Responsibility Inventory v1.0.json").exists())

    def test_output_inside_target_repository_is_rejected(self):
        report = scan_repository(self.repo, skip_reference_scan=True)
        with self.assertRaisesRegex(ValueError, "OUTSIDE_SCANNED_REPOSITORY"):
            write_reports(report, self.repo / "inventory")

    def test_missing_tracked_yaml_is_preserved_as_open_row(self):
        (self.repo / "Research Operations/STATE.yaml").unlink()
        report = scan_repository(self.repo, skip_reference_scan=True)
        item = next(x for x in report["files"]
                    if x["path"] == "Research Operations/STATE.yaml")
        self.assertEqual(item["working_tree_state"], "MISSING_FROM_WORKTREE")
        self.assertEqual(report["summary"]["yaml_missing_from_worktree_count"], 1)

    def test_scan_does_not_modify_target_files(self):
        before = (self.repo / "archive/old.yml").read_bytes()
        scan_repository(self.repo)
        self.assertEqual(before, (self.repo / "archive/old.yml").read_bytes())


if __name__ == "__main__":
    unittest.main()
