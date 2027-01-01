import unittest

try:
    from .library_release import LibraryEntry, decide_publication
except ImportError:
    from library_release import LibraryEntry, decide_publication

SHA_A = "a" * 64
SHA_B = "b" * 64


def entry(name, sha, suffix="x"):
    return LibraryEntry(name, "file_" + suffix, "libfile_" + suffix, sha, "2026-12-09T00:00:00Z")


class LibraryReleaseTests(unittest.TestCase):
    def decide(self, name="Personal Tools v1.41.zip", sha=SHA_A, entries=(), **kw):
        return decide_publication(
            name, sha, entries,
            inventory_complete=kw.pop("inventory_complete", True),
            exclusive_publisher=kw.pop("exclusive_publisher", True),
            attempt_state=kw.pop("attempt_state", "NOT_STARTED"),
        )

    def test_exact_canonical_hash_reuses_without_upload(self):
        row = entry("Personal Tools v1.41.zip", SHA_A)
        result = self.decide(entries=(row,))
        self.assertEqual((result.status, result.action, result.reuse_entry), ("REUSE_EXISTING", "REUSE", row))

    def test_same_version_suffix_hash_reuses_and_offers_rename(self):
        row = entry("Personal Tools v1.41(2).zip", SHA_A)
        result = self.decide(entries=(row,))
        self.assertEqual(result.action, "REUSE")
        self.assertEqual(result.rename_entry, row)

    def test_same_version_different_hash_blocks(self):
        result = self.decide(entries=(entry("Personal Tools v1.41.zip", SHA_B),))
        self.assertEqual(result.status, "BLOCKED")
        self.assertIn("SAME_VERSION_DIFFERENT_CONTENT", result.blockers)

    def test_same_version_unknown_hash_blocks(self):
        result = self.decide(entries=(entry("Personal Tools v1.41.zip", None),))
        self.assertEqual(result.action, "MATERIALIZE_AND_HASH")

    def test_incomplete_inventory_blocks_new_upload(self):
        result = self.decide(inventory_complete=False)
        self.assertEqual(result.action, "COMPLETE_LIBRARY_INVENTORY")

    def test_missing_exclusive_publisher_blocks_new_upload(self):
        result = self.decide(exclusive_publisher=False)
        self.assertEqual(result.action, "ESTABLISH_SINGLE_PUBLISHER")

    def test_new_release_allows_exactly_one_upload(self):
        result = self.decide()
        self.assertEqual((result.status, result.action), ("UPLOAD_ONCE", "UPLOAD_ONCE"))

    def test_ambiguous_upload_never_retries(self):
        result = self.decide(attempt_state="UNKNOWN_OUTCOME")
        self.assertEqual((result.status, result.action), ("RECONCILE_ONLY", "RELIST_AND_VERIFY"))

    def test_matching_copy_resolves_ambiguous_upload(self):
        row = entry("Personal Tools v1.41(1).zip", SHA_A)
        result = self.decide(entries=(row,), attempt_state="UNKNOWN_OUTCOME")
        self.assertEqual(result.action, "REUSE")
        self.assertEqual(result.reuse_entry, row)

    def test_duplicate_exact_bytes_are_reported_not_deleted(self):
        first = entry("Personal Tools v1.41(1).zip", SHA_A, "a")
        second = entry("Personal Tools v1.41(2).zip", SHA_A, "b")
        result = self.decide(entries=(first, second))
        self.assertEqual(result.action, "REUSE")
        self.assertEqual(len(result.exact_duplicate_entries), 1)
        self.assertEqual(result.exact_duplicate_entries[0], second)

    def test_same_bytes_under_prior_version_prevent_republication(self):
        old = entry("Personal Tools v1.40.zip", SHA_A)
        result = self.decide(entries=(old,))
        self.assertEqual(result.action, "REUSE")
        self.assertEqual(result.reuse_entry, old)

    def test_old_version_same_bytes_reuses_without_renaming_or_deleting(self):
        old = entry("Personal Tools v1.40.zip", SHA_A)
        result = self.decide(entries=(old,))
        self.assertEqual(result.action, "REUSE")
        self.assertIsNone(result.rename_entry)
        self.assertEqual(result.exact_duplicate_entries, ())

    def test_same_version_conflict_blocks_even_if_old_version_matches(self):
        current = entry("Personal Tools v1.41.zip", SHA_B, "current")
        old = entry("Personal Tools v1.40.zip", SHA_A, "old")
        result = self.decide(entries=(current, old))
        self.assertEqual(result.action, "RESOLVE_VERSION_CONFLICT")

    def test_invalid_name_hash_and_entry_rejected(self):
        with self.assertRaisesRegex(ValueError, "CANONICAL_RELEASE_NAME_REQUIRED"):
            self.decide(name="Personal Tools v1.41(1).zip")
        with self.assertRaisesRegex(ValueError, "CANDIDATE_SHA256_REQUIRED"):
            self.decide(sha="not-a-hash")
        with self.assertRaisesRegex(ValueError, "LIBRARY_ENTRY_INVALID"):
            self.decide(entries=(LibraryEntry("Personal Tools v1.41.zip", "", "id", SHA_A),))

    def test_absence_proven_allows_retry_after_pre_dispatch_failure(self):
        result = self.decide(attempt_state="FAILED_BEFORE_DISPATCH")
        self.assertEqual(result.action, "UPLOAD_ONCE")


if __name__ == "__main__":
    unittest.main()
