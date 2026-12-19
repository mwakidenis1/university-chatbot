import unittest

import think
from think import infer_intent, think


EXPECTED_KEYS = {
    "response",
    "intent",
    "confidence",
    "corrected",
    "suggestions",
    "clarity",
}


class ThinkTests(unittest.TestCase):
    def test_think_module_has_no_flask_or_database_dependency(self):
        self.assertNotIn("flask", think.__dict__)
        self.assertNotIn("database", think.__dict__)

    def test_bsc_shorthand_returns_undergraduate_catalogue(self):
        result = think("bsc")

        self.assertEqual(set(result), EXPECTED_KEYS)
        self.assertEqual(result["intent"], "undergraduate_programmes")
        self.assertIn("BSc Computer Science", result["response"])
        self.assertEqual(result["corrected"], "undergraduate")

    def test_typo_is_corrected_and_matches_programme(self):
        result = think("omputer sci")

        self.assertEqual(result["corrected"], "computer science")
        self.assertIn("BSc Computer Science", result["response"])

    def test_abbreviations_are_corrected(self):
        self.assertEqual(think("prog")["corrected"], "programmes")
        self.assertEqual(think("feez")["corrected"], "fees")
        self.assertEqual(infer_intent("comp")["corrected"], "computer")

    def test_fees_without_a_programme_asks_which_one(self):
        result = think("fee")

        self.assertEqual(result["intent"], "fees")
        self.assertIsNotNone(result["clarity"])
        self.assertIn("programme", result["clarity"])

    def test_fee_query_uses_the_named_programme(self):
        result = think("feez for BSc Computer Science")

        self.assertEqual(result["intent"], "fees")
        self.assertIn("BSc Computer Science", result["response"])
        self.assertIn("Ksh. 45,000", result["response"])

    def test_follow_up_uses_previous_user_topic(self):
        result = think(
            "What are the requirements?",
            context=[
                {"role": "user", "content": "Computer Science"},
                {"role": "assistant", "content": "Here are programmes."},
            ],
        )

        self.assertIn("at least C", result["response"])
        self.assertIsNone(result["clarity"])

    def test_diploma_follow_up_uses_previous_programme(self):
        result = think(
            "diploma",
            context=[{"role": "user", "content": "Computer Science"}],
        )

        self.assertIn("alternative entry route", result["response"])
        self.assertNotIn("these diploma programmes", result["response"])

    def test_unknown_query_requests_clarification(self):
        result = think("spaceship repair")

        self.assertEqual(result["intent"], "clarification")
        self.assertIsInstance(result["clarity"], str)
        self.assertTrue(result["suggestions"])
        self.assertEqual(set(result), EXPECTED_KEYS)

    def test_greeting_gets_a_welcoming_response(self):
        result = think("Hi!")

        self.assertEqual(result["intent"], "greeting")
        self.assertIn("Hi!", result["response"])
        self.assertIn("Welcome to the Meru University Chatbot.", result["response"])
        self.assertTrue(result["suggestions"])
        self.assertEqual(set(result), EXPECTED_KEYS)


if __name__ == "__main__":
    unittest.main()
