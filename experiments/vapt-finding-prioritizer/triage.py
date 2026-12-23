"""AI-assisted VAPT finding triage using a small synthetic training set."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = BASE_DIR / "data" / "sample_findings.csv"
DEFAULT_OUTPUT = BASE_DIR / "triage_results.csv"


def build_model() -> Pipeline:
    """Build a reproducible text-classification pipeline."""
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
    ])


def train_model(training_csv: Path = DEFAULT_INPUT) -> Pipeline:
    data = pd.read_csv(training_csv)
    required = {"description", "severity"}
    if not required.issubset(data.columns):
        raise ValueError("Training CSV must contain description and severity columns.")
    if data[list(required)].isna().any().any():
        raise ValueError("Training descriptions and labels cannot be empty.")
    model = build_model()
    model.fit(data["description"].astype(str), data["severity"].astype(str))
    return model


def classify_findings(input_csv: Path, output_csv: Path) -> pd.DataFrame:
    data = pd.read_csv(input_csv)
    if "description" not in data.columns:
        raise ValueError("Input CSV must contain a description column.")
    if data["description"].isna().any():
        raise ValueError("Finding descriptions cannot be empty.")

    model = train_model()
    probabilities = model.predict_proba(data["description"].astype(str))
    predicted = model.predict(data["description"].astype(str))
    confidence = probabilities.max(axis=1)

    results = data.copy()
    if "finding_id" not in results.columns:
        results.insert(0, "finding_id", [f"F-{i:03d}" for i in range(1, len(results) + 1)])
    results["suggested_severity"] = predicted
    results["model_confidence"] = confidence.round(3)
    results["analyst_action"] = "Validate evidence, CVSS, exposure and business impact"
    results.to_csv(output_csv, index=False)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify authorised VAPT finding descriptions.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    results = classify_findings(args.input, args.output)
    for row in results.itertuples(index=False):
        print(
            f"{row.finding_id} | {row.suggested_severity} | "
            f"confidence {row.model_confidence:.3f} | analyst validation required"
        )
    print(f"\nSaved {len(results)} triage records to {args.output}")


if __name__ == "__main__":
    main()
