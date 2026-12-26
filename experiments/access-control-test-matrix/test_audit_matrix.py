import csv
import tempfile
import unittest
from pathlib import Path

from audit_matrix import audit_rows, load_csv

class AccessControlMatrixTests(unittest.TestCase):
    def test_flags_unexpected_access(self):
        rows = [{"principal":"alice","resource":"user:bob","action":"read","expected":"deny","actual":"allow"}]
        report = audit_rows(rows)
        self.assertEqual(report["tests"], 1)
        self.assertEqual(report["findings"][0]["severity"], "high")
        self.assertEqual(report["findings"][0]["finding"], "unexpected_access_granted")

    def test_matching_results_have_no_findings(self):
        rows = [{"principal":"viewer","resource":"admin","action":"write","expected":"deny","actual":"deny"}]
        self.assertEqual(audit_rows(rows)["findings"], [])

    def test_invalid_decision_rejected(self):
        rows = [{"principal":"x","resource":"y","action":"z","expected":"maybe","actual":"allow"}]
        with self.assertRaises(ValueError):
            audit_rows(rows)

    def test_csv_schema_validation(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            path.write_text("name,actual\na,allow\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_csv(path)

if __name__ == "__main__":
    unittest.main()
