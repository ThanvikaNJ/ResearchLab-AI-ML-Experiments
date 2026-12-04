# URL Risk Classification — ML Mini Project

An educational machine-learning baseline that extracts explainable lexical features from URLs and trains a Logistic Regression classifier to distinguish synthetic benign and suspicious examples.

> **Safety note:** This is a learning demonstration, not a phishing verdict or a browser protection product. It does not visit URLs, resolve domains, download content, or contact external services. Never open suspicious links to test this project.

## What it demonstrates

- URL parsing with Python's standard library
- Feature engineering: HTTPS usage, host/IP format, subdomains, URL length, query length, encoded characters, digit ratio and suspicious keyword indicators
- A scikit-learn preprocessing and Logistic Regression pipeline
- A stratified train/test split and precision, recall, F1 and confusion-matrix reporting
- Unit tests for URL feature extraction

## Dataset

`sample_urls.csv` contains synthetic examples created for this exercise. The labels are illustrative, not ground truth from a threat-intelligence provider. The dataset is intentionally small; metrics will not generalise to real-world traffic.

## Requirements

Python 3.10+ and the parent repository's requirements:

```bash
pip install -r requirements.txt
```

## Run

From the repository root:

```bash
python experiments/url-risk-baseline/train.py
```

Run the unit tests:

```bash
pytest experiments/url-risk-baseline/test_features.py -q
```

## How it works

1. Read the synthetic URL dataset.
2. Convert each URL into numeric, interpretable features.
3. Split examples into stratified training and test sets.
4. Fit a StandardScaler + LogisticRegression pipeline on the training split only.
5. Print evaluation metrics and a confusion matrix.

The model output is a research exercise. A suspicious-looking URL can be benign, and a harmful URL can look ordinary. Do not use this classifier to make security decisions without a representative, independently labelled dataset, validation, calibration and human review.

## Limitations

- Small synthetic dataset; not suitable for production or benchmarking.
- Lexical features cannot inspect page content, redirects, certificates or reputation.
- URL parsing and feature rules can be evaded or trigger false positives.
- No network requests are made.

## Ethical use

Use only for education and defensive analysis. Do not use the output to accuse users, block domains automatically, or make high-impact decisions. Do not paste private URLs containing tokens or personal information into public datasets.

## Files

- `features.py` — deterministic URL feature extraction
- `train.py` — model training and evaluation
- `sample_urls.csv` — synthetic labelled examples
- `test_features.py` — feature extraction tests
