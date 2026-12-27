import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from audit_headers import EXPECTED

class HeaderAuditTests(unittest.TestCase):
    def test_expected_headers_are_defined(self):
        self.assertIn("content-security-policy", EXPECTED)
        self.assertIn("strict-transport-security", EXPECTED)
    def test_all_recommendations_are_nonempty(self):
        self.assertTrue(all(value.strip() for value in EXPECTED.values()))

if __name__ == "__main__":
    unittest.main()