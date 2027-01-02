import unittest
from audit import audit

SAFE = {
    "signature_verification": True,
    "reject_none_algorithm": True,
    "issuer_validation": True,
    "audience_validation": True,
    "expiration_validation": True,
    "allowed_algorithms": ["RS256"],
    "clock_skew_seconds": 30,
}

class AuditTests(unittest.TestCase):
    def test_safe_policy_has_no_findings(self):
        self.assertEqual(audit(SAFE), [])

    def test_missing_signature_verification_is_reported(self):
        cfg = dict(SAFE, signature_verification=False)
        self.assertIn("JWT001", [f["id"] for f in audit(cfg)])

    def test_none_algorithm_not_rejected_is_critical(self):
        cfg = dict(SAFE, reject_none_algorithm=False)
        finding = next(f for f in audit(cfg) if f["id"] == "JWT002")
        self.assertEqual(finding["severity"], "critical")

    def test_empty_algorithm_allowlist_is_reported(self):
        cfg = dict(SAFE, allowed_algorithms=[])
        self.assertIn("JWT006", [f["id"] for f in audit(cfg)])

    def test_excessive_clock_skew_is_reported(self):
        cfg = dict(SAFE, clock_skew_seconds=300)
        self.assertIn("JWT007", [f["id"] for f in audit(cfg)])

if __name__ == "__main__":
    unittest.main()
