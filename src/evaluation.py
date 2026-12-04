"""Evaluation and visualisation helpers."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    ConfusionMatrixDisplay,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    RocCurveDisplay,
)


def evaluate_model(name, model, X_test, y_test, target_names, output_dir):
    """Evaluate one fitted model; class 1 (malignant) is the positive class."""
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    metrics = {
        "model": name,
        "accuracy": accuracy_score(y_test, predictions),
        "precision_malignant": precision_score(y_test, predictions, zero_division=0),
        "recall_malignant": recall_score(y_test, predictions, zero_division=0),
        "f1_malignant": f1_score(y_test, predictions, zero_division=0),
        "roc_auc_malignant": roc_auc_score(y_test, probabilities),
    }
    report = classification_report(
        y_test, predictions, target_names=target_names, zero_division=0
    )
    return metrics, report, predictions, probabilities


def save_confusion_matrices(evaluations, y_test, output_dir):
    """Save a panel of confusion matrices."""
    output_dir = Path(output_dir)
    fig, axes = plt.subplots(1, len(evaluations), figsize=(5 * len(evaluations), 4))
    if len(evaluations) == 1:
        axes = [axes]
    for axis, item in zip(axes, evaluations):
        ConfusionMatrixDisplay.from_predictions(
            y_test, item["predictions"], display_labels=["benign", "malignant"],
            cmap="Blues", ax=axis, colorbar=False
        )
        axis.set_title(item["name"])
    fig.tight_layout()
    fig.savefig(output_dir / "confusion_matrices.png", dpi=160)
    plt.close(fig)


def save_roc_curves(evaluations, y_test, output_dir):
    """Save ROC curves for all evaluated models."""
    fig, axis = plt.subplots(figsize=(7, 6))
    for item in evaluations:
        RocCurveDisplay.from_predictions(
            y_test, item["probabilities"], name=item["name"], ax=axis
        )
    axis.plot([0, 1], [0, 1], linestyle="--", label="Chance")
    axis.set_title("ROC curve comparison (malignant class positive)")
    fig.tight_layout()
    fig.savefig(Path(output_dir) / "roc_curves.png", dpi=160)
    plt.close(fig)
