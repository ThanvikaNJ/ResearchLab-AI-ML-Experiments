import unittest

from audit import audit_config, audit_redirect_uri


class RedirectUriAuditTests(unittest.TestCase):
    def test_https_callback_is_accepted(self):
        self.assertEqual(audit_redirect_uri("https://app.example.test/oauth/callback"), [])

    def test_wildcard_is_reported(self):
        codes = {x["code"] for x in audit_redirect_uri("https://*.example.test/callback")}
        self.assertIn("WILDCARD_REDIRECT_URI", codes)

    def test_http_production_is_reported(self):
        codes = {x["code"] for x in audit_redirect_uri("http://app.example.test/callback")}
        self.assertIn("NON_HTTPS_REDIRECT", codes)

    def test_loopback_http_development_is_allowed(self):
        self.assertEqual(audit_redirect_uri("http://127.0.0.1:8000/callback", "development"), [])

    def test_fragment_and_userinfo_are_reported(self):
        codes = {x["code"] for x in audit_redirect_uri("https://user:pass@app.example.test/callback#token")}
        self.assertEqual(codes, {"USERINFO_IN_URI", "FRAGMENT_PRESENT"})

    def test_empty_registration_is_reported(self):
        findings = audit_config({"clients": [{"name": "demo", "redirect_uris": []}]})
        self.assertEqual(findings[0]["code"], "NO_REDIRECT_URIS")


if __name__ == "__main__":
    unittest.main()
