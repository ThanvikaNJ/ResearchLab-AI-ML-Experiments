import importlib.util
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "audit.py"
spec = importlib.util.spec_from_file_location("audit", MODULE)
audit_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_module)


class HeaderAuditTests(unittest.TestCase):
    def test_missing_headers_are_reported(self):
        findings = audit_module.audit({"Content-Type": "text/html"})
        names = {item["header"] for item in findings}
        self.assertIn("strict-transport-security", names)
        self.assertIn("content-security-policy", names)

    def test_case_insensitive_header_names_and_safe_values(self):
        findings = audit_module.audit({
            "X-Content-Type-Options": "nosniff",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            "Content-Security-Policy": "default-src 'self'",
            "Strict-Transport-Security": "max-age=31536000",
            "X-Frame-Options": "DENY",
            "Permissions-Policy": "camera=(), microphone=()",
        })
        self.assertEqual(findings, [])

    def test_weak_values_are_reported(self):
        findings = audit_module.audit({
            "x-content-type-options": "maybe",
            "referrer-policy": "unsafe-url",
        })
        self.assertEqual({x["header"] for x in findings},
                         {"x-content-type-options", "referrer-policy"})


if __name__ == "__main__":
    unittest.main()
