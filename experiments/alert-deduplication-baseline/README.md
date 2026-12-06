# Alert Deduplication Baseline

A small, defensive machine-learning experiment for SOC triage. It learns from synthetic alert examples and predicts whether a new alert is likely a duplicate of an earlier alert.

## Purpose

SOC teams often receive repeated alerts for the same underlying activity. This baseline demonstrates how simple text and metadata features can support analyst triage without automatically closing or suppressing alerts.

## Features

- Synthetic CSV data using documentation-only TEST-NET IP ranges
- TF-IDF features from the alert message
- One-hot encoded rule and username metadata
- Logistic Regression baseline
- Classification report and one example prediction
- Dataset schema tests

## Setup and run

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python experiments/alert-deduplication-baseline/train.py
pytest experiments/alert-deduplication-baseline/test_features.py -q
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`.

## Example usage

The training script prints evaluation metrics and predicts whether the example message is likely a duplicate:

```text
Example prediction: 1
```

## Limitations

- The dataset is tiny and synthetic; metrics are not production evidence.
- Duplicate status depends on time windows, event correlation and analyst context that are not modeled here.
- The model may learn wording or username patterns instead of true incident relationships.
- No alert is automatically closed, deleted or suppressed.

## Ethical and safety notes

Use only synthetic or authorised security data. Do not upload confidential logs, personal data or customer information to a public repository. Treat predictions as triage hints that require analyst validation and preserve the original evidence.
