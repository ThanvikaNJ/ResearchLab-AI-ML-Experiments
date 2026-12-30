import tempfile
import unittest
from pathlib import Path
from review import review


class ReviewTests(unittest.TestCase):
    def test_detects_configured_patterns_without_secret_values(self):
        source = """
import hashlib, pickle, subprocess
eval('1 + 1')
subprocess.run('echo x', shell=True)
pickle.loads(b'x')
hashlib.sha1(b'x')
api_token = 'do-not-print-this'
"""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.py"
            path.write_text(source, encoding="utf-8")
            findings = review(path)
        rules = {item["rule_id"] for item in findings}
        self.assertEqual(rules, {"PY001", "PY002", "PY003", "PY004", "PY005"})
        self.assertNotIn("do-not-print-this", str(findings))

    def test_clean_code_returns_no_findings(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "clean.py"
            path.write_text("print('hello')\n", encoding="utf-8")
            self.assertEqual(review(path), [])


if __name__ == "__main__":
    unittest.main()
