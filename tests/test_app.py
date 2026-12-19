import unittest
from unittest.mock import patch

from app import app


EXPECTED_KEYS = {
    "response",
    "intent",
    "confidence",
    "corrected",
    "suggestions",
    "clarity",
}


class MessageRouteTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    @patch("app.get_knowledge_entries", return_value=[])
    def test_message_route_returns_think_schema(self, _database_entries):
        response = self.client.post(
            "/message",
            json={
                "message": "What about the fees?",
                "context": [{"role": "user", "content": "BSc Computer Science"}],
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.get_json()), EXPECTED_KEYS)
        self.assertIn("Ksh. 45,000", response.get_json()["response"])

    def test_invalid_context_returns_same_schema(self):
        response = self.client.post(
            "/message",
            json={"message": "fees", "context": ["invalid"]},
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(set(response.get_json()), EXPECTED_KEYS)

    def test_home_includes_contextual_chat_controls(self):
        response = self.client.get("/")
        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("followups", html)
        self.assertIn("chat context", html.lower())
        self.assertIn("Or type your own question", html)
        self.assertIn('type="text"', html)
        self.assertIn("static/chat.js", html)

    def test_chat_javascript_is_served_locally(self):
        response = self.client.get("/static/chat.js")

        self.assertEqual(response.status_code, 200)
        script = response.get_data(as_text=True)
        self.assertIn('fetch("/message"', script)
        self.assertIn("form.addEventListener(\"submit\", handleManualSubmit)", script)
        self.assertIn("sendMessage(input.value)", script)
        response.close()


if __name__ == "__main__":
    unittest.main()
