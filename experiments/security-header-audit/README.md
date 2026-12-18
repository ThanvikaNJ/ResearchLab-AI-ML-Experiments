# Offline Security Header Audit Lab

A beginner-friendly VAPT helper that reviews a **saved HTTP response-header JSON file** and produces prioritized findings with remediation guidance.

## Scope and safety
- Offline only: the tool reads a local JSON fixture or a response captured during an explicitly authorized assessment.
- It does not send HTTP requests, crawl sites, scan hosts, exploit vulnerabilities, or collect credentials.
- Use only evidence you are authorized to assess. Remove cookies, tokens, personal data, and internal hostnames before committing evidence.

## Features
- Checks HSTS, Content-Security-Policy, X-Content-Type-Options, X-Frame-Options, Referrer-Policy and Permissions-Policy.
- Reports missing or weak settings with severity rationale and remediation.
- JSON output suitable for attaching to a VAPT report.
- Standard-library-only implementation and unit tests.

## Setup and run
Python 3.10+.

```bash
python experiments/security-header-audit/audit.py experiments/security-header-audit/sample_headers.json
```

Save machine-readable output:
```bash
python experiments/security-header-audit/audit.py experiments/security-header-audit/sample_headers.json --json-out report.json
```

Run tests from repository root:
```bash
python -m unittest discover -s experiments/security-header-audit/tests -v
```

## Example
The included fixture intentionally omits CSP and HSTS and uses a weak Referrer-Policy. The tool should flag these as findings. This is a demonstration fixture, not evidence from a live target.

## Severity approach
- **High:** Missing HSTS on a site known to be HTTPS-only may enable downgrade exposure in some threat models.
- **Medium:** Missing CSP or clickjacking protection can increase impact of other weaknesses.
- **Low:** Missing hardening headers such as Referrer-Policy or Permissions-Policy.
Severity is a triage suggestion, not a CVSS score or proof of exploitability. Context, browser support, application behavior and compensating controls matter.

## VAPT workflow
1. Confirm written scope and authorization.
2. Capture response headers from the approved test environment using an approved method.
3. Sanitize and save only the relevant headers in the JSON format shown in the sample.
4. Run the audit and validate each result manually.
5. Record endpoint, timestamp, evidence, impact, severity rationale and remediation.
6. Apply fixes in a controlled environment and retest the same response path.

## Limitations
- Header presence does not prove correct configuration or effective protection.
- Does not inspect TLS certificates, redirects, cookies, CSP quality, application code or browser behavior.
- Some headers are deprecated or context-dependent; review findings before reporting.
- No automatic network access.

## Ethical use
Only assess systems with explicit permission. Never run this against public targets without authorization. Do not publish real response headers if they contain secrets or sensitive infrastructure details.
