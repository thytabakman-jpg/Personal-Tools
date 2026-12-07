import unittest
from dataclasses import replace
from itertools import product
from Tools.repair import TextEdit, make_text_patch, rehydrate_text_patch
from Tools.repair import run_repair


class RepairTests(unittest.TestCase):
    def test_gain_and_regression(self):
        r = run_repair('bad keep', {'good': 'good keep', 'regression': 'good'},
                       {'correct': lambda s: 'good' in s, 'keep': lambda s: 'keep' in s}, ['keep'])
        self.assertEqual(r['accepted'], ('good',))
        self.assertEqual(r['defects'], ('correct',))
        self.assertEqual(r['assessments']['regression']['status'], 'REJECTED')
        self.assertEqual(r['global_status'], 'OPEN')

    def test_unknown_and_exception(self):
        def fail(s):
            raise RuntimeError('unavailable')
        r = run_repair('bad', {'good': 'good'}, {'correct': lambda s: s == 'good', 'unknown': lambda s: None, 'error': fail})
        self.assertEqual(r['accepted'], ())
        self.assertEqual(r['before']['error'], ('BLOCKED', 'RuntimeError'))
        self.assertEqual(r['assessments']['good']['status'], 'OPEN')

    def test_no_defect_and_invalid_protection(self):
        self.assertEqual(run_repair('a', {}, {'ok': lambda s: True})['status'], 'NO_DEFECT_IN_FRAME')
        with self.assertRaises(ValueError):
            run_repair('a', {}, {'ok': lambda s: True}, ['missing'])

    def test_partial_gain_and_prior_protection_failure(self):
        checks = {'a': lambda s: 'a' in s, 'b': lambda s: 'b' in s}
        r = run_repair('', {'a': 'a'}, checks)
        self.assertEqual(r['accepted'], ('a',))
        self.assertEqual(r['assessments']['a']['checks']['b'][0], 'FAIL')
        self.assertEqual(run_repair('', {'a': 'a'}, checks, ['a'])['accepted'], ())


class RepairTextPatchTests(unittest.TestCase):
    def test_unicode_insert_delete_and_inverse(self):
        original = "🌱abc"
        patch = make_text_patch(original, [TextEdit(4, "", "!"), TextEdit(0, "🌱", "")])
        candidate, inverse = rehydrate_text_patch(original, patch)
        self.assertEqual(candidate, "abc!")
        self.assertEqual(rehydrate_text_patch(candidate, inverse), (original, patch))
        self.assertEqual(original, "🌱abc")

    def test_stale_and_wrong_snapshots_and_spans_are_rejected(self):
        original = "abc"
        patch = make_text_patch(original, [TextEdit(1, "b", "B")])
        with self.assertRaisesRegex(ValueError, "STALE_BASE"):
            rehydrate_text_patch("xbc", patch)
        with self.assertRaisesRegex(ValueError, "TARGET_MISMATCH"):
            rehydrate_text_patch(original, replace(patch, after_sha256=patch.before_sha256))
        with self.assertRaisesRegex(ValueError, "SOURCE_SPAN_MISMATCH"):
            make_text_patch(original, [TextEdit(1, "B", "d")])
        with self.assertRaisesRegex(ValueError, "SPANS_NOT_SEPARATED"):
            make_text_patch(original, [TextEdit(0, "ab", "A"), TextEdit(1, "b", "B")])
        with self.assertRaisesRegex(ValueError, "SPANS_NOT_SEPARATED"):
            make_text_patch(original, [TextEdit(0, "a", "A"), TextEdit(1, "", "!")])

    def test_exact_patch_still_requires_nonregression(self):
        original = "keep;wrong"
        patch = make_text_patch(original, [TextEdit(0, "keep;wrong", "right")])
        candidate, _ = rehydrate_text_patch(original, patch)
        result = run_repair(original, {"local": candidate},
                            {"fixed": lambda text: "right" in text,
                             "protected": lambda text: "keep" in text},
                            protections=("protected",))
        self.assertEqual(result["assessments"]["local"]["status"], "REJECTED")
        self.assertEqual(result["accepted"], ())

    def test_round_trips_match_descending_splice_reference(self):
        original = "abcdefg"
        options = ("unchanged", "insert", "delete", "replace")
        for modes in product(options, repeat=3):
            edits = []
            for i, mode in zip((0, 3, 6), modes):
                if mode == "insert":
                    edits.append(TextEdit(i, "", "🧪!"))
                elif mode == "delete":
                    edits.append(TextEdit(i, original[i], ""))
                elif mode == "replace":
                    edits.append(TextEdit(i, original[i], "XY"))
            if not edits:
                continue
            expected = original
            for e in reversed(edits):
                expected = expected[:e.start] + e.new + expected[e.start + len(e.old):]
            patch = make_text_patch(original, reversed(edits))
            candidate, inverse = rehydrate_text_patch(original, patch)
            self.assertEqual(candidate, expected, modes)
            self.assertEqual(rehydrate_text_patch(candidate, inverse), (original, patch), modes)


class RepairPredicateOracleTests(unittest.TestCase):
    def test_every_two_predicate_before_after_and_protection_case(self):
        keys = ("a", "b")
        states = (False, True, None, "error")
        for values in product(states, repeat=4):
            before, after = dict(zip(keys, values[:2])), dict(zip(keys, values[2:]))
            def predicate(key):
                def check(text):
                    value = (before if text == "before" else after)[key]
                    if value == "error":
                        raise RuntimeError("fixture")
                    return value
                return check
            for flags in product((False, True), repeat=2):
                protection = tuple(k for k,f in zip(keys, flags) if f)
                known = all(type(v) is bool for v in values)
                passed_before = {k for k in keys if before[k] is True}
                passed_after = {k for k in keys if after[k] is True}
                expected = known and passed_before < passed_after and set(protection) <= passed_before
                r = run_repair("before", {"c":"after"}, {k:predicate(k) for k in keys}, protection)
                self.assertEqual(bool(r["accepted"]), expected, (values, flags))

    def test_protection_ids_reject_scalar_bytes_and_invalid_members(self):
        for invalid in (b'', b'a', 'a', None, (1,), ('',), ([],)):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, 'INVALID_PROTECTIONS'):
                    run_repair('bad', {'fix': 'good'}, {'a': lambda s: s == 'good'}, invalid)
