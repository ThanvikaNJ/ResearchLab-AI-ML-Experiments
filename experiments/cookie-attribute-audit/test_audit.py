import unittest
from audit import audit_cookie

class CookieAuditTests(unittest.TestCase):
    def test_secure_cookie_no_findings(self):
        result = audit_cookie("sid=abc; Path=/; Secure; HttpOnly; SameSite=Lax")
        self.assertEqual(result["findings"], [])
    def test_missing_flags_and_samesite(self):
        codes = {f["code"] for f in audit_cookie("sid=abc")["findings"]}
        self.assertEqual(codes, {"COOKIE_NO_SECURE", "COOKIE_NO_HTTPONLY", "COOKIE_NO_SAMESITE"})
    def test_none_without_secure_is_high(self):
        finding = audit_cookie("sid=abc; SameSite=None")["findings"]
        self.assertIn("High", [f["severity"] for f in finding])
    def test_host_prefix_requirements(self):
        codes = {f["code"] for f in audit_cookie("__Host-sid=abc; Path=/; HttpOnly")["findings"]}
        self.assertIn("HOST_PREFIX_SECURE", codes)
    def test_invalid_header_rejected(self):
        with self.assertRaises(ValueError):
            audit_cookie("not-a-cookie")
if __name__ == "__main__":
    unittest.main()
