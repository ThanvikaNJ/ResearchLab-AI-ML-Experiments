# AI-Assisted SOC Alert Explainer

A beginner-friendly, offline SOC lab that converts structured security events into explainable triage scores. It is a **transparent rule-based baseline**, not a trained AI model or production SIEM.

## Features
- Reads JSON Lines (one event per line).
- Scores events using explicit indicators: repeated authentication failures, privileged account activity, endpoint protection changes, and unusual outbound connections.
- Outputs severity, score, matched reasons, and suggested analyst checks.
- Keeps the original event ID for traceability.
- Includes synthetic events and unit tests.

## Requirements
- Python 3.10+
- No third-party dependencies.

## Run
```bash
python src/triage.py data/sample_events.jsonl
python -m unittest discover -s tests -v
```

## Example output
Each event is printed as JSON with `severity`, `score`, `reasons`, and `next_steps`.

## How scoring works
The baseline adds points for observable indicators. Scores are capped at 100:
- 3+ failed logins in the event: +25
- Privileged account involved: +20
- Endpoint protection disabled or tampered with: +35
- Unusual outbound connection: +20

Severity: Critical (75+), High (50–74), Medium (25–49), Low (0–24).

These are demonstration thresholds, not calibrated risk probabilities. Tune them against labelled, representative data before operational use.

## Analyst workflow
1. Validate the source and time range.
2. Correlate with identity, endpoint, DNS, proxy, and firewall logs.
3. Check whether the activity is expected and authorised.
4. Preserve relevant evidence.
5. Escalate according to the organisation's incident-response process.

## Limitations and safety
- Uses synthetic examples only; it does not connect to a SIEM or endpoint.
- Rule scores can produce false positives and false negatives.
- Do not upload real credentials, personal data, or sensitive logs.
- Human analyst review is required; the score is not proof of compromise.
