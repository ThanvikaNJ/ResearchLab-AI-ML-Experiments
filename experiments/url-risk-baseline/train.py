"""Train and evaluate a small, explainable URL classification baseline."""
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from features import extract_features

HERE = Path(__file__).resolve().parent
DATA_PATH = HERE / "sample_urls.csv"


def main() -> None:
    data = pd.read_csv(DATA_PATH)
    required = {"url", "label"}
    if not required.issubset(data.columns):
        raise ValueError(f"Dataset must contain columns: {sorted(required)}")
    if data[list(required)].isna().any().any():
        raise ValueError("Dataset contains missing URL or label values")
    if set(data["label"].unique()) != {"benign", "suspicious"}:
        raise ValueError("Labels must contain exactly 'benign' and 'suspicious'")

    feature_frame = pd.DataFrame([extract_features(url) for url in data["url"]])
    labels = data["label"].map({"benign": 0, "suspicious": 1})

    x_train, x_test, y_train, y_test = train_test_split(
        feature_frame,
        labels,
        test_size=0.25,
        random_state=42,
        stratify=labels,
    )
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    print("URL Risk Classification — educational baseline")
    print(f"Training examples: {len(x_train)} | Test examples: {len(x_test)}")
    print("\nClassification report (0=benign, 1=suspicious):")
    print(classification_report(y_test, predictions, target_names=["benign", "suspicious"], zero_division=0))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print("\nReminder: synthetic-data metrics are not evidence of real-world detection quality.")


if __name__ == "__main__":
    main()
