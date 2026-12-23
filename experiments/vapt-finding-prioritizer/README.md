# AI-Assisted VAPT Finding Prioritizer

A beginner-friendly machine-learning experiment that classifies vulnerability finding descriptions into **Critical, High, Medium, or Low** review queues. It uses TF-IDF text features and Logistic Regression, then prints a human-readable triage record.

> This is a portfolio/learning baseline trained on a small synthetic dataset. It is not a vulnerability scanner, CVSS calculator, exploit tool, or production risk engine.

## What it demonstrates
- Text preprocessing with scikit-learn TF-IDF
- Supervised multi-class classification with Logistic Regression
- Model confidence output for analyst review
- CSV input/output and repeatable local execution
- Human-in-the-loop VAPT reporting workflow

## Requirements
- Python 3.10+
- scikit-learn 1.3+
- pandas 2.0+

Install:
```bash
python -m pip install -r experiments/vapt-finding-prioritizer/requirements.txt
```

## Run from repository root
```bash
python experiments/vapt-finding-prioritizer/triage.py
```

To classify your own authorised assessment findings:
```bash
python experiments/vapt-finding-prioritizer/triage.py --input path/to/findings.csv --output triage-results.csv
```

Input CSV must contain a `description` column. An optional `finding_id` column is preserved. Use generic, redacted descriptions; do not include credentials, personal data, or confidential client details.

## Example output
```text
V-001 | High | model confidence 0.78 | Analyst review required
Reason: predicted from the finding description; validate impact, exposure and evidence.
```
The exact confidence depends on the installed library version and training data.

## Workflow
1. Record a finding from an authorised VAPT assessment.
2. Remove secrets and identifying client information.
3. Provide a concise description in the CSV.
4. Run the classifier to suggest a review queue.
5. Independently validate severity using CVSS, exploitability, business impact, asset exposure and evidence.
6. Write the final report only after analyst verification.

## Limitations
- The included dataset is synthetic and intentionally small.
- Model predictions can be wrong, biased by wording, and poorly calibrated.
- It does not inspect targets, verify vulnerabilities, map CVEs automatically, or calculate CVSS.
- A predicted class is not a severity verdict. Use vendor advisories, CVSS, CWE/OWASP context and assessment evidence.
- Do not use this model to suppress findings or make automatic remediation decisions.

## Ethical use
Use only findings from systems you own or are explicitly authorised to assess. Never include real secrets or client-sensitive evidence in this public repository. A qualified human reviewer must make the final severity decision.
