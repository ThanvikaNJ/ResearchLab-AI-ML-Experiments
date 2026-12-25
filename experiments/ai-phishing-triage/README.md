# AI-Assisted Phishing Triage

A small, explainable phishing-email triage lab for defensive learning. It extracts simple indicators from a supplied email text and assigns a transparent heuristic score. An optional scikit-learn model can be trained from the included synthetic CSV.

## Features
- URL, urgency, credential-request, attachment and sender-mismatch indicators.
- Explainable score and evidence list; no automatic blocking or email sending.
- Optional TF-IDF + Logistic Regression baseline.
- Synthetic training data only; do not upload real emails or personal data.

## Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python triage.py "Urgent: verify your account at http://example.test"
```
Train optional model:
```bash
python train_model.py
```
Run tests: `python -m unittest discover -s tests -v`

## Limitations and safety
This is an educational triage aid, not a production email-security product. Heuristics can produce false positives/negatives. Verify links in an isolated environment; never open suspicious links or attachments on a work/personal device. Use only synthetic or authorised data.
