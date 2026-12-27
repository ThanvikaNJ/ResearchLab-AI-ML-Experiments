import unittest
from datetime import date
from triage import assess

class TlsTriageTests(unittest.TestCase):
    def test_near_expiry_is_medium(self):
        result = assess({"subject":"api.lab","not_after":"2026-12-30",
                         "chain_valid":True,"hostname_match":True,
                         "signature_algorithm":"sha256"}, date(2026,12,27))
        self.assertEqual(result["findings"][0]["id"], "TLS-004")
        self.assertEqual(result["findings"][0]["severity"], "Medium")

    def test_expired_untrusted_mismatch_and_weak_signature(self):
        result = assess({"subject":"old.lab","not_after":"2026-01-01",
                         "chain_valid":False,"hostname_match":False,
                         "signature_algorithm":"sha1"}, date(2026,12,27))
        self.assertEqual({x["id"] for x in result["findings"]},
                         {"TLS-001","TLS-002","TLS-003","TLS-005"})

    def test_healthy_metadata_has_no_flags(self):
        result = assess({"subject":"ok.lab","not_after":"2027-12-01",
                         "chain_valid":True,"hostname_match":True,
                         "signature_algorithm":"sha256"}, date(2026,12,27))
        self.assertEqual(result["status"], "no_metadata_flags")
        self.assertEqual(result["findings"], [])

if __name__ == "__main__":
    unittest.main()
