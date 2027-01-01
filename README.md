# ResearchLab: AI & ML Experiments

A collection of reproducible machine-learning experiments, model comparisons and practical research exercises using Python.

## Experiments

### 1. Classification model comparison
Compare Logistic Regression, Random Forest and SVM on scikit-learn's Wisconsin Diagnostic Breast Cancer dataset using a reproducible stratified split. See the existing `src/` pipeline and research report.

This public educational dataset is for learning and research practice only; it is **not a medical diagnostic tool**.

### 2. URL Risk Classification — ML Mini Project
A self-contained educational experiment that extracts explainable lexical features from synthetic URLs and trains a Logistic Regression baseline. It includes a synthetic CSV dataset, a reproducible train/test split and unit tests.

Run from the repository root:

```bash
python experiments/url-risk-baseline/train.py
pytest experiments/url-risk-baseline/test_features.py -q
```

The URL experiment makes no network requests and must not be treated as a production phishing detector. See [its README](experiments/url-risk-baseline/README.md) for setup, methods, limitations and ethical-use guidance.

### 3. Authentication Log Anomaly Baseline
A defensive, synthetic cybersecurity ML experiment using explainable authentication features and Logistic Regression. See [its README](experiments/log-anomaly-baseline/README.md).

Run it with:

```bash
python experiments/log-anomaly-baseline/train.py
pytest experiments/log-anomaly-baseline/test_features.py -q
```

### 4. Alert Deduplication Baseline
A synthetic SOC-triage experiment that uses TF-IDF alert text features and metadata to estimate whether an alert is a duplicate. It provides a small reproducible dataset, unit tests and analyst-first safety guidance. See [its README](experiments/alert-deduplication-baseline/README.md).

Run it with:

```bash
python experiments/alert-deduplication-baseline/train.py
pytest experiments/alert-deduplication-baseline/test_features.py -q
```

### 5. Network Flow Risk Scoring Baseline
A defensive tabular-ML experiment using synthetic network-flow metadata to estimate whether a record should be reviewed. It uses explainable features, Logistic Regression, unit tests and no network access. See [its README](experiments/network-flow-risk-baseline/README.md).

### 6. Session Risk Baseline
A synthetic session-level triage experiment using explainable login context such as failed attempts, new-device status and unusual-hour signals. It uses a Logistic Regression pipeline, sample data and unit tests. See [its README](experiments/session-risk-baseline/README.md).

Run it with:

```bash
python experiments/session-risk-baseline/train.py
pytest experiments/session-risk-baseline/test_features.py -q
```

Run it with:

```bash
python experiments/network-flow-risk-baseline/train.py
pytest experiments/network-flow-risk-baseline/test_features.py -q
```

## Repository setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/ThanvikaNJ/ResearchLab-AI-ML-Experiments.git
cd ResearchLab-AI-ML-Experiments
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Existing model-comparison experiment

Run the original experiment:

```bash
python -m src.train
```

It creates model metrics, classification reports and visualisations in `results/`. Preprocessing is fitted within scikit-learn pipelines to avoid leakage from the held-out test set.

## Reproducibility and limitations

Experiments use fixed random seeds where applicable. Small or synthetic datasets are useful for learning code structure, but do not establish real-world model performance. Review each experiment's documentation before interpreting metrics.

## Author

Thanvika N J  
Atria Institute of Technology, Bengaluru  
Computer Science and Design

### 7. AI-Assisted VAPT Finding Prioritizer
A supervised NLP experiment that uses TF-IDF and Logistic Regression to suggest Critical/High/Medium/Low review queues for authorised VAPT finding descriptions. Includes synthetic training data, CLI input/output, tests and human-review safeguards. See [the project README](experiments/vapt-finding-prioritizer/README.md).

Run from the repository root:

```bash
python -m pip install -r experiments/vapt-finding-prioritizer/requirements.txt
python experiments/vapt-finding-prioritizer/triage.py
python -m unittest discover -s experiments/vapt-finding-prioritizer -p 'test_*.py' -v
```

The model is a small learning baseline, not a production severity engine or a substitute for CVSS and analyst validation.

### 8. Offline Dependency Risk Triage (VAPT)
A local-only tool that ranks sanitised dependency findings using severity, KEV status, internet exposure and fix availability. Includes synthetic JSON input, explainable scoring, unit tests and analyst retest guidance. See [project README](experiments/dependency-risk-triage/README.md).

Run it with:

```bash
python experiments/dependency-risk-triage/triage.py
python -m unittest discover -s experiments/dependency-risk-triage -p 'test_*.py' -v
```

### 9. OAuth Redirect URI Audit (Offline VAPT Lab)
A local JSON configuration checker for wildcard callbacks, non-HTTPS production redirect URIs, embedded user information, fragments and missing callback registrations. It makes no network requests and includes synthetic fixtures and unit tests. See [project README](experiments/oauth-redirect-uri-audit/README.md).

Run it with:

```bash
python experiments/oauth-redirect-uri-audit/audit.py experiments/oauth-redirect-uri-audit/samples/clients.json
python -m unittest discover -s experiments/oauth-redirect-uri-audit -p 'test_*.py' -v
```

This static review does not prove OAuth protocol security; validate state, PKCE and exact-match behavior separately in an authorised test tenant.
