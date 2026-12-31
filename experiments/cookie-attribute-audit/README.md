# Cookie Attribute Audit (Offline VAPT Lab)

A beginner-friendly Python checker that reviews **synthetic** HTTP `Set-Cookie` header values for common cookie-hardening gaps. It does not make HTTP requests, contact hosts, or inspect real browser sessions.

## Purpose
Practice evidence-led checks for cookie attributes as part of an authorized web application assessment. Cookie misconfiguration can weaken session confidentiality and browser-side protections.

## Features
- Checks `Secure`, `HttpOnly`, and `SameSite`.
- Flags `SameSite=None` without `Secure`.
- Reviews the special `__Secure-` and `__Host-` prefix requirements.
- Gives severity labels, finding codes, and remediation suggestions.
- Uses only Python's standard library and offline JSON fixtures.

## Scope and authorization
Scope is limited to the supplied JSON file. Use only synthetic examples or cookie headers captured from an application you are explicitly authorized to assess. Do not paste live session tokens into this repository or public issue trackers.

## Setup and run
Python 3.9+ is recommended. No third-party packages are required.

```bash
cd experiments/cookie-attribute-audit
python audit.py
python -m unittest -v
```

To review another offline fixture:
```bash
python audit.py path/to/your-sanitized-fixture.json
```

## Example output (illustrative)
The sample includes a fully configured cookie and deliberately weak synthetic examples. The checker reports codes such as `COOKIE_NO_SECURE`, `COOKIE_NO_HTTPONLY`, and `COOKIE_SAMESITE_NONE_WITHOUT_SECURE`.

## Severity rationale
- **High:** invalid prefix requirements or `SameSite=None` without `Secure`.
- **Medium:** missing `Secure` or `HttpOnly`.
- **Low:** missing or unrecognized `SameSite`.
These are educational defaults, not a CVSS score. Actual severity depends on cookie purpose, transport, application context, and exploitability.

## Remediation and retesting
1. Set `Secure` for cookies used over HTTPS.
2. Set `HttpOnly` for session cookies not intended for JavaScript access.
3. Choose `SameSite=Lax` or `Strict` where possible; use `None` only with `Secure` when cross-site use is required.
4. For `__Host-`, require `Secure`, `Path=/`, and no `Domain` attribute.
5. Re-capture sanitized response headers in the authorized test environment and rerun the checker. Confirm the expected findings disappear without breaking login or required cross-site flows.

## Limitations
This is a static string checker. It cannot determine whether a cookie is actually transmitted over HTTPS, whether application flows require cross-site cookies, whether a session is rotated safely, or whether a finding is exploitable. It does not validate browser behavior or replace manual testing.

## Ethical and safety notes
Only assess systems with explicit authorization. Never commit real cookies, credentials, personal data, or session identifiers. Examples in this lab are fake. No network scanning or exploitation is performed.

## Reference
See the OWASP Top 10:2025 category **A02 Security Misconfiguration** and OWASP guidance on cookie attributes.
