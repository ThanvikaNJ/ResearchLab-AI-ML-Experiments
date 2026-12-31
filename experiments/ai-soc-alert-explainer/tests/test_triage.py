import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from triage import triage

class TriageTests(unittest.TestCase):
    def test_repeated_login_failures_raise_medium(self):
        result = triage({"event_id": "A1", "failed_logins": 3})
        self.assertEqual(result["severity"], "Medium")
        self.assertEqual(result["score"], 25)

    def test_multiple_indicators_raise_critical(self):
        result = triage({
            "event_id": "B2",
            "failed_logins": 5,
            "privileged_account": True,
            "endpoint_protection": "disabled",
            "unusual_outbound": True,
        })
        self.assertEqual(result["severity"], "Critical")
        self.assertEqual(result["score"], 100)

    def test_clean_event_is_low(self):
        result = triage({"event_id": "C3"})
        self.assertEqual(result["severity"], "Low")
        self.assertEqual(result["score"], 0)

if __name__ == "__main__":
    unittest.main()
