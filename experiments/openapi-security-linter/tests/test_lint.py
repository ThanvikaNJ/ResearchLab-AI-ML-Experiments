import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lint_openapi import lint

class LinterTests(unittest.TestCase):
    def test_flags_http_and_missing_security(self):
        findings = lint({"servers": [{"url": "http://localhost"}],
                         "paths": {"/x": {"get": {"summary": "Read"}}}})
        issues = {f["issue"] for f in findings}
        self.assertIn("Non-TLS server URL", issues)
        self.assertIn("No security requirement declared", issues)

    def test_secure_documented_operation(self):
        findings = lint({"paths": {"/x": {"get": {
            "description": "Rate limit applies", "security": [{"Bearer": []}]
        }}}})
        self.assertEqual(findings, [])

if __name__ == "__main__":
    unittest.main()
