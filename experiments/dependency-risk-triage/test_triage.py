import unittest
from triage import rank_findings, score_finding


class TriageTests(unittest.TestCase):
    def test_kev_exposed_critical_ranks_highest(self):
        findings = [
            {"package": "a", "severity": "low", "kev": False, "internet_exposed": False, "fix_available": False},
            {"package": "b", "severity": "critical", "kev": True, "internet_exposed": True, "fix_available": True},
        ]
        ranked = rank_findings(findings)
        self.assertEqual(ranked[0]["package"], "b")
        self.assertEqual(ranked[0]["priority_score"], 90)

    def test_score_is_capped(self):
        item = {"severity": "critical", "kev": True, "internet_exposed": True, "fix_available": True}
        self.assertEqual(score_finding(item)["priority_score"], 90)

    def test_invalid_severity_rejected(self):
        with self.assertRaises(ValueError):
            score_finding({"severity": "urgent", "kev": False, "internet_exposed": False, "fix_available": False})

    def test_boolean_fields_are_required(self):
        with self.assertRaises(ValueError):
            score_finding({"severity": "high", "kev": "yes", "internet_exposed": False, "fix_available": True})


if __name__ == "__main__":
    unittest.main()
