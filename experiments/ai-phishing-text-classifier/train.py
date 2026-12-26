"""Offline educational TF-IDF + Logistic Regression phishing classifier."""
from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

# Synthetic examples only; expand with carefully reviewed, consented data.
EXAMPLES = [
    ("Your account statement is ready in the secure portal", "legitimate"),
    ("Team meeting moved to 3 PM, updated calendar attached", "legitimate"),
    ("Your parcel delivery preference has been saved", "legitimate"),
    ("Please review the project notes before tomorrow", "legitimate"),
    ("URGENT verify your password now or account will close", "phishing"),
    ("You won a reward click here and enter your bank details", "phishing"),
    ("Mailbox storage full sign in immediately to avoid deletion", "phishing"),
    ("Unusual login detected confirm credentials at this link", "phishing"),
    ("Invoice is attached for the purchase order you requested", "legitimate"),
    ("IT maintenance window begins tonight at 11 PM", "legitimate"),
    ("Immediate action required send your one time code", "phishing"),
    ("Claim refund now provide card number to release payment", "phishing"),
    ("Please find the agenda for the weekly review", "legitimate"),
    ("Your payment receipt is available in the usual app", "legitimate"),
]

def main():
    texts, labels = zip(*EXAMPLES)
    x_train, x_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.30, random_state=42, stratify=labels
    )
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(classification_report(y_test, predictions, zero_division=0))
    output = Path("phishing_text_model.joblib")
    joblib.dump(model, output)
    print(f"Saved model to {output.resolve()}")

if __name__ == "__main__":
    main()
