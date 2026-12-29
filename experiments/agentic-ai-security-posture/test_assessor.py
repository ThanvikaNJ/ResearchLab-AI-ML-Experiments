import unittest
from assessor import assess

class AssessorTests(unittest.TestCase):
    def test_all_controls_pass(self):
        data = {"controls": {key: True for key in (
            "least_privilege_tools", "human_approval", "untrusted_input_isolation",
            "secrets_managed_securely", "audit_logging", "egress_restricted",
            "supply_chain_reviewed")}}
        report = assess(data)
        self.assertEqual(report["score"], "7/7")
        self.assertTrue(all(row["status"] == "PASS" for row in report["results"]))

    def test_missing_controls_are_gaps(self):
        report = assess({"controls": {}})
        self.assertEqual(report["score"], "0/7")
        self.assertTrue(all(row["recommendation"] for row in report["results"]))

    def test_invalid_controls_type(self):
        with self.assertRaises(ValueError):
            assess({"controls": []})

if __name__ == "__main__":
    unittest.main()
