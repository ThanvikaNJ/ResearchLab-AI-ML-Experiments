from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).parent / "data" / "sample_flows.csv"
FEATURES = [
    "bytes_sent",
    "bytes_received",
    "packets",
    "duration_seconds",
    "destination_port",
    "failed_connections",
]
TARGET = "is_risky"

def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)

def build_model() -> Pipeline:
    return Pipeline(
        [
            ("scale", StandardScaler()),
            ("model", LogisticRegression(random_state=42, max_iter=1000)),
        ]
    )

def main() -> None:
    df = load_data()
    X = df[FEATURES]
    y = df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    model = build_model()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(classification_report(y_test, predictions, zero_division=0))
    coefficients = model.named_steps["model"].coef_[0]
    print("Feature influence (standardised logistic coefficients):")
    for feature, value in sorted(zip(FEATURES, coefficients), key=lambda item: abs(item[1]), reverse=True):
        print(f"- {feature}: {value:.3f}")

if __name__ == "__main__":
    main()
