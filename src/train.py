"""Run the complete reproducible model-comparison experiment.

From the repository root:
    python -m src.train
"""

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.data import load_dataset
from src.evaluation import (
    evaluate_model,
    save_confusion_matrices,
    save_roc_curves,
)
from src.preprocessing import build_models

RANDOM_STATE = 42
TEST_SIZE = 0.20
OUTPUT_DIR = Path("results")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    X, y, target_names = load_dataset()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )

    evaluations = []
    metric_rows = []
    report_sections = []

    for name, model in build_models(RANDOM_STATE).items():
        print(f"Training {name}...")
        model.fit(X_train, y_train)
        metrics, report, predictions, probabilities = evaluate_model(
            name, model, X_test, y_test, target_names, OUTPUT_DIR
        )
        metric_rows.append(metrics)
        evaluations.append({
            "name": name,
            "predictions": predictions,
            "probabilities": probabilities,
        })
        report_sections.append(f"## {name}\n{report}")
        print(f"  F1-score: {metrics['f1_score']:.3f} | ROC-AUC: {metrics['roc_auc']:.3f}")

    results = pd.DataFrame(metric_rows).sort_values("f1_score", ascending=False)
    results.to_csv(OUTPUT_DIR / "model_comparison.csv", index=False)
    (OUTPUT_DIR / "classification_reports.txt").write_text(
        "\n\n".join(report_sections), encoding="utf-8"
    )
    save_confusion_matrices(evaluations, y_test, OUTPUT_DIR)
    save_roc_curves(evaluations, y_test, OUTPUT_DIR)

    print("\nModel comparison:")
    print(results.to_string(index=False, float_format=lambda value: f"{value:.3f}"))
    print(f"\nOutputs saved in: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
