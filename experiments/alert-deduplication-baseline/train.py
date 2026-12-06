"""Train a small, explainable baseline for duplicate SOC alert triage."""

from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "sample_alerts.csv"

def build_pipeline() -> Pipeline:
    text = TfidfVectorizer(ngram_range=(1, 2), lowercase=True)
    categorical = OneHotEncoder(handle_unknown="ignore")
    features = ColumnTransformer(
        [("message", text, "message"), ("metadata", categorical, ["rule_name", "username"])]
    )
    return Pipeline([("features", features), ("model", LogisticRegression(max_iter=1000, random_state=42))])

def main() -> None:
    df = pd.read_csv(DATA)
    required = {"message", "rule_name", "username", "duplicate_label"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    X = df[["message", "rule_name", "username"]]
    y = df["duplicate_label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = build_pipeline()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(classification_report(y_test, predictions, zero_division=0))
    print("Example prediction:", int(model.predict(pd.DataFrame([{
        "message": "5 failed logins from same source",
        "rule_name": "Repeated Login Failures",
        "username": "alice",
    }]))[0]))

if __name__ == "__main__":
    main()
