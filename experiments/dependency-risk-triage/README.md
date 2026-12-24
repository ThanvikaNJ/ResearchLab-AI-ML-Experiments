# Offline Dependency Risk Triage

A defensive VAPT support tool that ranks dependency findings from a local JSON export. It combines advisory severity, known-exploitation status, internet exposure and fix availability into a transparent review score.

## Scope and safety
- Offline only: no network calls, scans, package installation or exploitation.
- Input is a sanitised JSON list exported from an approved dependency scanner or synthetic fixture.
- Never include secrets, private package names or customer data in public sample files.
- Scores are prioritisation hints, not CVSS scores or proof of exploitability.

## Input format
Each finding contains `package`, `version`, `severity` (critical/high/medium/low), `kev` (boolean), `internet_exposed` (boolean) and `fix_available` (boolean).

## Run
From the repository root:

```bash
python experiments/dependency-risk-triage/triage.py
python experiments/dependency-risk-triage/triage.py experiments/dependency-risk-triage/sample_findings.json output.json
python -m unittest discover -s experiments/dependency-risk-triage -p 'test_*.py' -v
```

The tool prints JSON when no output path is supplied, or writes ranked JSON to the requested path.

## Scoring model
Base severity points: Critical 40, High 30, Medium 20, Low 10. Add 30 for a KEV flag, 15 for internet exposure and 5 when a fix is available. Scores are capped at 100. Results sort by descending score.

## Analyst workflow
1. Confirm the scanner export and asset/package identity.
2. Verify advisory and KEV metadata against trusted vendor/CISA sources.
3. Confirm whether the vulnerable component is actually present and reachable.
4. Review compensating controls and business context.
5. Apply a vendor-supported fix in a test environment.
6. Retest the finding and record evidence, owner and due date.

## Limitations
This is a deterministic rules baseline, not an AI model, CVSS calculator or substitute for dependency-scanner validation. The KEV field must be populated from a current trusted source by the analyst. A score must never trigger automatic patching or blocking.
