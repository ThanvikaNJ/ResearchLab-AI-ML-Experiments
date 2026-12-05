# Log Anomaly Baseline

A small, reproducible cybersecurity ML experiment that classifies synthetic authentication events as **normal** or **suspicious** using explainable lexical features and Logistic Regression.

## Purpose

This project demonstrates a beginner-friendly SOC workflow:

1. Load labelled authentication events.
2. Extract simple features such as failed attempts, source reputation, and login hour.
3. Train a baseline classifier.
4. Print precision, recall, and a confusion matrix.

## Run

From the repository root:

```bash
python experiments/log-anomaly-baseline/train.py
pytest experiments/log-anomaly-baseline/test_features.py -q
```

No network requests are made and no real credentials or infrastructure are required.

## Example

The included dataset contains safe, synthetic events such as repeated failed logins, unusual hours, and known internal sources. The script prints a short evaluation summary and a prediction for one example event.

## Limitations

- Synthetic data is intentionally small and does not represent production traffic.
- Features are deliberately simple and can miss real attacks or generate false positives.
- Metrics are educational only; they must not be used as an automated blocking decision.
- A real SOC pipeline would require stronger validation, drift monitoring, analyst review, and privacy controls.

## Ethical and safety notes

Use this experiment only with synthetic data or logs you are authorised to analyse. Do not use it to monitor people without appropriate consent, policy, and legal approval. It is a defensive learning project and does not perform scanning, exploitation, or credential attacks.
