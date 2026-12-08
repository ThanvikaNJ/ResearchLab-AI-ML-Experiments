# Session Risk Baseline

A small defensive machine-learning experiment that estimates whether a synthetic login session should receive analyst review.

## Purpose

The experiment demonstrates a reproducible, explainable baseline using session-level features:

- session duration
- failed login count
- new-device flag
- unusual-hour flag
- geographic distance from the user's normal location

It intentionally uses synthetic data and makes no network requests.

## Features

- Logistic Regression baseline
- Deterministic train/test split
- Feature scaling in a scikit-learn pipeline
- Synthetic CSV sample data
- Unit tests for schema and feature encoding
- Analyst-first limitations and safety guidance

## Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

## Run

```bash
python experiments/session-risk-baseline/train.py
pytest experiments/session-risk-baseline/test_features.py -q
```

The script prints accuracy, precision, recall and a confusion matrix. Metrics are for learning only and are not production claims.

## Example

```text
$ python experiments/session-risk-baseline/train.py
Rows: 24
Features: 5
Target: review_required
```

## Limitations

- The dataset is small and synthetic.
- Labels represent a teaching scenario, not confirmed compromise.
- Geographic distance and device indicators can be noisy or privacy-sensitive.
- The output is a triage hint, not an automated access decision.
- Thresholds are not calibrated for any real organisation.

## Ethical and safety notes

Use only synthetic or authorised data. Do not use this project to profile people, deny access automatically, or make employment, financial, medical or legal decisions. Human review and least-privilege controls should remain in place.
