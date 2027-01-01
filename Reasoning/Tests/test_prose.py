import unittest
from Tools.prose import assess
class TestProse(unittest.TestCase):
    def test_open(self): self.assertEqual(assess('A B')['status'],'OPEN')
    def test_forbidden(self): self.assertEqual(assess('A B',forbidden=['b'])['status'],'FAIL')
    def test_order(self): self.assertEqual(assess('B A',ordered=['A','B'])['status'],'FAIL')
    def test_pass(self): self.assertEqual(assess('A B',semantic_evidence=[(x,'PASS','s') for x in ('meaning','claim_strength','no_inflation')])['status'],'PASS_RELATIVE')

    def test_scalar_constraints_and_malformed_evidence_rejected(self):
        for field in ('forbidden','ordered'):
            for value in ('ab',b'ab'):
                with self.subTest(field=field,value=value), self.assertRaises(ValueError):
                    assess('A B',**{field:value})
        for row in (([],'PASS','s'),('meaning',[],'s')):
            with self.assertRaises(ValueError):
                assess('A B',semantic_evidence=[row])
        self.assertEqual(assess('A B',ordered=['A B'])['status'],'OPEN')


from fractions import Fraction
from Tools.prose import coverage, compare, profile_checks


class TestCommunication(unittest.TestCase):
    def test_exact_coverage(self):
        r = coverage([('a', 2, 'CORRECT'), ('b', 1, 'OPEN'), ('c', 1, 'INCORRECT')])
        self.assertEqual(r['coverage'], (Fraction(1, 2), Fraction(3, 4)))
        self.assertEqual(r['loss'], (Fraction(1, 4), Fraction(1, 2)))
        self.assertEqual(r['status'], 'OPEN')
        self.assertEqual(coverage([])['status'], 'OPEN')
        self.assertEqual(coverage([('a', 1, 'OPEN')])['coverage'], (0, 1))
        self.assertEqual(coverage([('a', 1, 'CORRECT')])['status'], 'RESOLVED_RELATIVE')

    def test_invalid_coverage(self):
        for rows in [[('a', 0, 'OPEN')], [('a', True, 'OPEN')], [('a', 0.5, 'OPEN')], [('a', 1, 'BAD')], [('a', 1, 'OPEN'), ('a', 1, 'CORRECT')]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                coverage(rows)

    def test_compare(self):
        def run(a, b, ls='PASS_RELATIVE', rs='PASS_RELATIVE'):
            return compare(dict(zip(('s', 'v'), a)), dict(zip(('s', 'v'), b)), left_status=ls, right_status=rs, criteria=('s', 'v'))['status']
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)]), 'DOMINATES')
        self.assertEqual(run([(0, 1), (1, 1)], [(2, 3), (1, 1)]), 'DOMINATED')
        self.assertEqual(run([(2, 2), (0, 0)], [(1, 1), (1, 1)]), 'TRADE_OFF')
        self.assertEqual(run([(1, 1), (1, 1)], [(1, 1), (1, 1)]), 'EQUIVALENT_ON_DECLARED_CRITERIA')
        self.assertEqual(run([(0, 2), (1, 1)], [(1, 3), (1, 1)]), 'OPEN')
        self.assertEqual(run([(2, 3), None], [(0, 1), (1, 1)]), 'OPEN')
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)], 'FAIL'), 'INELIGIBLE')
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)], 'OPEN'), 'OPEN')

    def test_profile_diagnostics(self):
        rules = ('AFFIRMATIVE_FIRST', 'NUMERIC_YEAR_DATES_ONLY', 'QUESTION_TERMINATES_PARAGRAPH', 'READER_LOAD')
        r = profile_checks('No evidence. What happened? More words in the fifth century.', rules=rules)
        self.assertEqual({x[0] for x in r['findings']}, set(rules[:3]))
        self.assertEqual(profile_checks('No evidence.', rules=rules, allowed_negative_spans=('No evidence',))['findings'], ())
        self.assertEqual(profile_checks('The evidence is clear.', rules=rules)['status'], 'OPEN')

    def test_affirmative_order_and_scoped_exception(self):
        rules = ('AFFIRMATIVE_FIRST',)
        self.assertEqual(profile_checks('We can improve Prose without expanding its scope.', rules=rules)['findings'], ())
        self.assertTrue(profile_checks('It is not necessary to expand Prose.', rules=rules)['findings'])
        self.assertTrue(profile_checks('No evidence supports that claim.', rules=rules, allowed_negative_spans=('that claim',))['findings'])



from Tools.prose import voice_profile, voice_diagnostics, assess_voice


class TestAuthorVoice(unittest.TestCase):
    def test_genre_profiles_and_sample_provenance(self):
        academic = voice_profile("academic")
        conversational = voice_profile("CONVERSATIONAL")
        email = voice_profile("email")
        self.assertEqual(academic["profile_id"], "USER_AUTHORIAL_VOICE")
        self.assertEqual(academic["profile_version"], "1.1")
        self.assertEqual(academic["profile_status"], "PROVISIONAL")
        self.assertIn("central question or conceptual tension", " ".join(academic["explicit_preferences"]))
        self.assertIn("Assistant-generated drafts", " ".join(academic["sample_exclusions"]))
        self.assertIn("speech fillers", " ".join(academic["sample_exclusions"]).lower())
        self.assertNotEqual(academic["explicit_preferences"], conversational["explicit_preferences"])
        self.assertIn("professional email", " ".join(email["sample_basis"]))
        with self.assertRaises(ValueError):
            voice_profile("UNIVERSAL")

    def test_diagnostics_are_descriptive_not_a_similarity_score(self):
        text = (
            "We need to define the question first. The evidence matters, although its implications depend on context.\n\n"
            "Why does that distinction matter?"
        )
        result = voice_diagnostics(text)
        self.assertEqual(result["status"], "DESCRIPTIVE_ONLY")
        self.assertEqual(result["profile_status"], "PROVISIONAL")
        self.assertEqual(result["sentence_length_summary"]["count"], 3)
        self.assertEqual(len(result["paragraph_word_counts"]), 2)
        self.assertEqual(result["counts"]["questions"], 1)
        self.assertEqual(result["connective_marker_counts"]["although"], 1)
        self.assertNotIn("similarity_score", result)
        self.assertEqual(len(result["candidate_sha256"]), 64)

    def test_contextual_review_signals_and_canadian_spelling(self):
        text = (
            "No conclusion follows. The claim is not merely uncertain, but unsupported.\n\n"
            "The behavior matters: its colour changes the analysis."
        )
        result = voice_diagnostics(text)
        codes = [row[0] for row in result["review_signals"]]
        self.assertIn("NEGATIVE_SENTENCE_OPENING_REVIEW", codes)
        self.assertIn("NEGATIVE_FIRST_CONTRAST_REVIEW", codes)
        self.assertIn("COLON_REVIEW", codes)
        self.assertIn("behavior", [row[0] for row in result["american_spelling_candidates"]])
        self.assertNotIn("color", [row[0] for row in result["american_spelling_candidates"]])

    def test_voice_assessment_requires_complete_candidate_bound_evidence(self):
        text = "The argument turns on a distinction worth examining."
        diagnostic = voice_diagnostics(text, genre="ACADEMIC")
        gates = ("voice_fidelity", "idea_progression", "register_fit", "claim_precision", "audience_fit")
        evidence = [
            (gate, "PASS", "independent semantic review", diagnostic["candidate_sha256"], "1.1")
            for gate in gates
        ]
        result = assess_voice(text, semantic_evidence=evidence)
        self.assertEqual(result["status"], "PASS_RELATIVE")
        self.assertEqual(result["open"], ())
        self.assertEqual(len(result["evidence"]), 5)
        self.assertEqual(assess_voice(text)["status"], "OPEN")

    def test_voice_assessment_fails_on_a_failed_gate(self):
        text = "The argument turns on a distinction worth examining."
        diagnostic = voice_diagnostics(text)
        gates = ("voice_fidelity", "idea_progression", "register_fit", "claim_precision", "audience_fit")
        evidence = [
            (gate, "FAIL" if gate == "voice_fidelity" else "PASS", "review",
             diagnostic["candidate_sha256"], diagnostic["profile_version"])
            for gate in gates
        ]
        self.assertEqual(assess_voice(text, semantic_evidence=evidence)["status"], "FAIL")

    def test_stale_or_malformed_voice_evidence_is_rejected(self):
        text = "The argument is clear."
        diagnostic = voice_diagnostics(text)
        base = ("voice_fidelity", "PASS", "review", diagnostic["candidate_sha256"], diagnostic["profile_version"])
        stale_hash = (base[0], base[1], base[2], "0" * 64, base[4])
        stale_profile = (base[0], base[1], base[2], base[3], "1.0")
        for row in (stale_hash, stale_profile, ("unknown", *base[1:]), (base[0], "MAYBE", *base[2:]), ("voice_fidelity", "PASS", "review")):
            with self.subTest(row=row), self.assertRaises(ValueError):
                assess_voice(text, semantic_evidence=[row])
        with self.assertRaises(ValueError):
            voice_diagnostics("  ")
