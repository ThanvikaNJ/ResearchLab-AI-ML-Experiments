"""Train a teaching baseline for phishing-text classification."""
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]

def build_model():
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
    ])

def main():
    data = pd.read_csv(ROOT / "data" / "emails.csv")
    x_train, x_test, y_train, y_test = train_test_split(
        data["text"], data["label"], test_size=0.33, random_state=42, stratify=data["label"]
    )
    model = build_model()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(classification_report(y_test, predictions, zero_division=0))
    print("Confusion matrix (label order from sklearn):")
    print(confusion_matrix(y_test, predictions))
    for sample in ["Verify your password urgently", "Meeting notes are ready"]:
        print(f"{sample!r} -> {model.predict([sample])[0]}")

if __name__ == "__main__":
    main()