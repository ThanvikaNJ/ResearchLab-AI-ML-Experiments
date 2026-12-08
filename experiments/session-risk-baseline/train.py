"""Train an explainable baseline for synthetic session-risk triage."""

from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).parent / "data" / "sample_sessions.csv"
FEATURES = [
    "session_duration_min",
    "failed_logins",
    "new_device",
    "unusual_hour",
    "geo_distance_km",
]
TARGET = "review_required"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = set(FEATURES + [TARGET])
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    return df


def build_pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        [("numeric", StandardScaler(), FEATURES)],
        remainder="drop",
    )
    return Pipeline(
        [
            ("preprocessor", preprocessor),
            ("model", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )


def main() -> None:
    df = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        df[FEATURES],
        df[TARGET],
        test_size=0.25,
        random_state=42,
        stratify=df[TARGET],
    )
    model = build_pipeline()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print(f"Rows: {len(df)}")
    print(f"Features: {len(FEATURES)}")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.3f}")
    print(classification_report(y_test, predictions, zero_division=0))


if __name__ == "__main__":
    main()
