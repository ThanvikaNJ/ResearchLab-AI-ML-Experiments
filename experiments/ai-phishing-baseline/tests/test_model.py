import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from train import build_model

class ModelTests(unittest.TestCase):
    def test_pipeline_trains_and_predicts(self):
        model = build_model()
        model.fit(
            ["urgent verify password now", "meeting notes for tomorrow",
             "claim reward enter credentials", "project agenda attached"],
            ["phishing", "legitimate", "phishing", "legitimate"]
        )
        self.assertIn(model.predict(["verify your password"])[0], {"phishing", "legitimate"})

if __name__ == "__main__":
    unittest.main()