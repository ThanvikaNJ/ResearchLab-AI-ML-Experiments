# Network Flow Risk Scoring Baseline

A small, defensive machine-learning experiment that estimates whether a **synthetic network flow record** should be reviewed by an analyst.

## Purpose

This project demonstrates a beginner-friendly tabular ML workflow for cybersecurity:

- create a documented synthetic dataset
- engineer explainable network features
- train a Logistic Regression baseline
- evaluate precision, recall and F1
- inspect the most influential features

The dataset is synthetic and does not represent real traffic.

## Features

- No network connections or packet capture
- Reproducible train/test split
- Explainable features: bytes, packets, duration, destination port and failed connection count
- Basic unit tests for schema and label validity
- Defensive-only safety guidance

## Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\\Scripts\\activate  # Windows PowerShell
pip install -r requirements.txt
```

## Run

```bash
python experiments/network-flow-risk-baseline/train.py
pytest experiments/network-flow-risk-baseline/test_features.py -q
```

The script prints evaluation metrics and the learned feature coefficients.

## Example interpretation

A high-risk prediction is only a review hint. It is not proof of malware, compromise or policy violation. Analysts should validate the underlying telemetry, asset role, business context and time sequence before taking action.

## Limitations

- Synthetic data is too small to estimate production performance.
- Labels are illustrative and may encode the assumptions used to generate the sample.
- Logistic Regression is a baseline, not a complete detection system.
- Class imbalance, drift and encrypted traffic are not modelled.

## Ethical and safety notes

Use only synthetic data or logs you are authorised to analyse. Do not capture, scan or interfere with networks you do not own or administer. Do not use this baseline to automatically block traffic or make high-impact decisions without human review.
