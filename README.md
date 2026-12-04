# ResearchLab: AI & ML Experiments

A reproducible machine-learning experiment for comparing classification models, evaluating their performance, and generating research-ready outputs using Python.

## Research question

How do Logistic Regression, Random Forest, and Support Vector Machine (SVM) compare on the Wisconsin Diagnostic Breast Cancer dataset when evaluated with the same stratified train/test split?

## Objectives

- Load and inspect a well-known public dataset.
- Build repeatable preprocessing and training pipelines.
- Compare multiple baseline classification algorithms.
- Evaluate models with accuracy, precision, recall, F1-score, ROC-AUC, and confusion matrices.
- Export machine-readable metrics and visualisations.

## Dataset

The project uses the Wisconsin Diagnostic Breast Cancer dataset distributed with scikit-learn. It contains 569 observations and 30 numeric features. The target has two classes: malignant and benign.

This is a public educational dataset. **This project is for learning and research practice only; it is not a medical diagnostic tool.**

## Repository structure

```text
ResearchLab-AI-ML-Experiments/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── README.md
├── docs/
│   └── research_report.md
├── notebooks/
│   └── README.md
├── results/
│   └── .gitkeep
└── src/
    ├── __init__.py
    ├── data.py
    ├── evaluation.py
    ├── preprocessing.py
    └── train.py
```

## Setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/ThanvikaNJ/ResearchLab-AI-ML-Experiments.git
cd ResearchLab-AI-ML-Experiments

python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows
# .venv\Scripts\activate

pip install -r requirements.txt
```

## Run the experiment

From the repository root:

```bash
python -m src.train
```

The script uses a fixed random seed and stratified split so the comparison is repeatable. It creates:

- `results/model_comparison.csv` — evaluation metrics for each model.
- `results/classification_reports.txt` — detailed precision/recall/F1 reports.
- `results/confusion_matrices.png` — confusion-matrix visualisations.
- `results/roc_curves.png` — ROC curves.

## Methods

1. Load the dataset from scikit-learn.
2. Split into training and test sets (80:20), preserving class proportions.
3. Standardise features inside model pipelines to prevent test-data leakage.
4. Train Logistic Regression, Random Forest, and SVM classifiers.
5. Evaluate all models on the same held-out test set.

## Reproducibility

- Fixed random seed: `42`
- Stratified train/test split
- Preprocessing fitted only on training data through scikit-learn pipelines
- Dependency versions specified in `requirements.txt`

## Limitations and next steps

This is a baseline experiment on one dataset and one split. A stronger study could add repeated stratified cross-validation, confidence intervals, hyperparameter tuning, feature selection, calibration, and an external validation dataset. Results should be interpreted in the context of class balance, dataset size, and possible dataset bias.

## Author

Thanvika N J  
Atria Institute of Technology, Bengaluru  
Computer Science and Design
