import tempfile
import unittest
from pathlib import Path

import pandas as pd

from triage import classify_findings, train_model


class VaptTriageTests(unittest.TestCase):
    def test_model_learns_expected_training_labels(self):
        model = train_model()
        predictions = model.predict([
            "Unauthenticated remote code execution on an exposed server",
            "Minor server banner information disclosure",
        ])
        self.assertEqual(predictions[0], "Critical")
        self.assertEqual(predictions[1], "Low")

    def test_csv_triage_writes_review_fields(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "input.csv"
            output = Path(temp_dir) / "output.csv"
            pd.DataFrame([{
                "finding_id": "TEST-1",
                "description": "Stored cross site scripting affects administrator browser",
            }]).to_csv(source, index=False)

            result = classify_findings(source, output)
            self.assertTrue(output.exists())
            self.assertIn("suggested_severity", result.columns)
            self.assertIn("model_confidence", result.columns)
            self.assertEqual(result.iloc[0]["finding_id"], "TEST-1")

    def test_missing_description_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "bad.csv"
            output = Path(temp_dir) / "out.csv"
            pd.DataFrame([{"title": "missing description"}]).to_csv(source, index=False)
            with self.assertRaises(ValueError):
                classify_findings(source, output)


if __name__ == "__main__":
    unittest.main()
