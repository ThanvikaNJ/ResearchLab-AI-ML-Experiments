"""Optional TF-IDF baseline trained only on the bundled synthetic examples."""
import csv
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

data = list(csv.DictReader(Path("data/synthetic_emails.csv").open(encoding="utf-8")))
model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(max_iter=500))
model.fit([r["text"] for r in data], [r["label"] for r in data])
print("Synthetic-data baseline trained. Example prediction:")
print(model.predict(["Urgent: verify your password immediately"])[0])
