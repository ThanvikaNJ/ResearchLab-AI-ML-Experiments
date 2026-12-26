# AI Phishing Text Classifier

A reproducible beginner-friendly NLP baseline that classifies short email subjects and message snippets as `phishing` or `legitimate`. It uses TF-IDF features and Logistic Regression from scikit-learn.

## Run
From the repository root (Python 3.10+):
```bash
pip install pandas scikit-learn
python experiments/ai-phishing-text-classifier/train.py
```

The script uses a small, clearly labelled synthetic dataset embedded in the source so the experiment runs offline. It prints a classification report and saves the trained pipeline locally as `phishing_text_model.joblib`.

## Method
1. Split the labelled examples into train/test sets with a fixed random seed.
2. Convert text to word and character TF-IDF features.
3. Train Logistic Regression.
4. Evaluate precision, recall and F1; inspect false positives and false negatives before considering any deployment.

## Limitations and safe use
- This is a toy educational dataset; its scores do not predict real-world performance.
- Do not upload private emails, credentials, personal data or confidential company messages.
- A model score is not proof of maliciousness. Analysts should verify sender authentication, headers, URLs, context and user reports.
- No messages are sent, no URLs are opened and no network requests are made.
