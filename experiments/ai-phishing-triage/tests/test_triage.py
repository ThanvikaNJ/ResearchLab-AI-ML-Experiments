import unittest
from triage import triage

class TriageTests(unittest.TestCase):
    def test_suspicious_text_scores_higher(self):
        result = triage("URGENT verify your account password at http://example.test")
        self.assertGreaterEqual(result["score"], 4)
        self.assertIn("url_present", result["evidence"])

    def test_plain_text_is_low(self):
        result = triage("Meeting notes attached for tomorrow.")
        self.assertEqual(result["level"], "low")

    def test_no_network_or_auto_action(self):
        result = triage("hello")
        self.assertIn("analyst verification", result["disclaimer"])

if __name__ == "__main__":
    unittest.main()
