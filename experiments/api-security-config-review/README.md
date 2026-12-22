# Offline API Security Configuration Review

A small Python standard-library tool that reviews a **saved, synthetic API configuration snapshot** for common security misconfigurations. It performs no network requests and does not probe a live API.

## Scope and authorization
Use only synthetic fixtures or configuration snapshots you are authorized to assess. This tool is an offline checklist aid, not a penetration-testing scanner or proof that an API is secure.

## Checks
- Missing authentication declaration (High)
- Wildcard CORS combined with credential support (High; confirm actual browser/server behavior)
- Insecure session-cookie flags (High/Medium)
- Debug mode enabled (Medium)
- Missing declared rate limiting (Medium)

Severity labels are triage suggestions, not CVSS scores. Validate business context and exploitability before assigning a final rating.

## Run
Requires Python 3.9+; no third-party packages.

```bash
python review.py sample_snapshot.json
python review.py sample_snapshot.json --output report.json
python -m unittest -v
```

## Example output
The supplied fixture is expected to report AUTH-01, CORS-01, DEBUG-01, COOKIE-01, COOKIE-02, COOKIE-03 and RATE-01. Exact findings depend on the input JSON.

## Remediation and retest
Require authentication on protected routes; replace wildcard CORS with an explicit allowlist; disable debug output; set Secure, HttpOnly and an appropriate SameSite cookie policy; configure route-aware rate limits. Retest using a staging environment and an approved test account, inspect actual response headers and verify unauthorized requests are denied.

## Limitations
The tool trusts the supplied snapshot, does not validate runtime behavior, does not inspect source code, and may produce false positives or miss application-specific controls. A missing field is not automatically treated as a confirmed vulnerability.

## Safety
Do not submit secrets, personal data, production tokens or customer configuration. Do not use this tool as authorization to access or test any system.
