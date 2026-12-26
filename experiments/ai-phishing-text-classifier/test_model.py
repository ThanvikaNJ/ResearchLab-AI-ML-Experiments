import unittest
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


class ModelSmokeTests(unittest.TestCase):
    def test_pipeline_fits_and_predicts(self):
        texts = [
            "normal team meeting notes",
            "project review agenda",
            "urgent verify password now",
            "send bank password immediately",
        ]
        labels = ["legitimate", "legitimate", "phishing", "phishing"]
        model = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("classifier", LogisticRegression(max_iter=500)),
        ])
        model.fit(texts, labels)
        self.assertIn(model.predict(["urgent verify password"])[0],
                      {"phishing", "legitimate"})


if __name__ == "__main__":
    unittest.main()
