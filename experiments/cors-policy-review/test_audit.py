import unittest

from audit import audit_policy


class CorsAuditTests(unittest.TestCase):
    def test_wildcard_with_credentials_is_high(self):
        findings = audit_policy({"name": "demo", "allow_origins": ["*"], "allow_credentials": True})
        self.assertEqual(findings[0]["severity"], "High")
        self.assertIn("credentials", findings[0]["issue"])

    def test_specific_origin_is_not_flagged(self):
        findings = audit_policy({"allow_origins": ["https://app.example.test"],
                                 "allow_credentials": True, "allow_methods": ["GET"]})
        self.assertEqual(findings, [])

    def test_null_origin_is_flagged(self):
        findings = audit_policy({"allow_origins": ["null"]})
        self.assertEqual(findings[0]["severity"], "Medium")

    def test_trace_is_flagged(self):
        findings = audit_policy({"allow_methods": ["GET", "TRACE"]})
        self.assertTrue(any(item["issue"] == "TRACE method is allowed by policy" for item in findings))

    def test_malformed_fields_are_reported(self):
        findings = audit_policy({"allow_origins": "*"})
        self.assertEqual(findings[0]["issue"], "Malformed policy fields")


if __name__ == "__main__":
    unittest.main()
