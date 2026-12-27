# AI Phishing Email Baseline

A reproducible machine-learning baseline that classifies short email text as phishing or legitimate using TF-IDF features and Logistic Regression.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/train.py
```

## What it demonstrates
- Text cleaning and TF-IDF feature extraction
- Train/test split with stratification
- Logistic Regression classification
- Precision, recall, F1 and confusion matrix
- A small synthetic teaching dataset

## Important limitations
The dataset is intentionally tiny and synthetic; reported metrics are not evidence of real-world performance. Do not use this model as an email gateway or make automatic blocking decisions. Expand and validate with consented, representative, labelled data before any operational use. Inspect URLs and attachments in a controlled environment; this project does not open links or attachments.