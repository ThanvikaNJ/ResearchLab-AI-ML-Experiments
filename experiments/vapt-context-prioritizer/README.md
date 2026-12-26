# Context-Aware VAPT Finding Prioritizer

A small, explainable Python tool that ranks **authorised assessment findings** using severity, internet exposure, known-exploitation status and asset criticality. It is a triage aid, not an exploit tool or a replacement for CVSS or analyst judgement.

## Features
- Reads findings from CSV; never scans a target or makes network requests.
- Produces a transparent 0–100 priority score and rationale.
- Gives extra weight to confirmed exploitation, exposed assets and critical business systems.
- Includes synthetic sample findings and unit tests.

## Run
Requires Python 3.10+; standard library only.

```bash
python experiments/vapt-context-prioritizer/prioritize.py \
  experiments/vapt-context-prioritizer/sample_findings.csv \
  --output prioritized_findings.csv
python -m unittest discover -s experiments/vapt-context-prioritizer -p 'test_*.py' -v
```

## CSV fields
`id,title,severity,internet_exposed,known_exploited,asset_criticality`

Allowed severity: Critical, High, Medium, Low, Informational. Boolean fields: true/false. Asset criticality: critical/high/medium/low.

## Scoring model
Base severity contributes 10/25/45/60/70 points for Informational/Low/Medium/High/Critical. Context adds up to 30 points: internet exposure (+10), known exploitation (+15), and criticality (+5). Scores are capped at 100. This deliberately simple model is documented and editable.

## Limitations & safe use
- Use only on findings from systems you are authorised to assess.
- Synthetic sample data contains no real targets, credentials or personal data.
- Scores are prioritisation hints; validate evidence, CVSS, business context and remediation feasibility manually.
- No exploit payloads, active probing, or external API calls are included.
