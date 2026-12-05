"""Train a simple, explainable baseline for synthetic authentication anomalies."""
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).parent / "data" / "auth_events.csv"

FEATURES = ["failed_attempts", "login_hour", "source_reputation", "device_known"]

def load_data(path=DATA_PATH):
    frame = pd.read_csv(path)
    return frame[FEATURES], frame["label"]

def build_model():
    return Pipeline([
        ("scale", StandardScaler()),
        ("model", LogisticRegression(random_state=42, max_iter=500)),
    ])

def main():
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.33, random_state=42, stratify=y
    )
    model = build_model()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("Classification report")
    print(classification_report(y_test, predictions, zero_division=0))
    print("Confusion matrix")
    print(confusion_matrix(y_test, predictions))

    example = pd.DataFrame([{
        "failed_attempts": 4,
        "login_hour": 1,
        "source_reputation": 0,
        "device_known": 0,
    }])
    print("Example prediction:", model.predict(example)[0])

if __name__ == "__main__":
    main()
