# Offline OpenAPI Security Review

A beginner-friendly VAPT helper that reviews a **local JSON OpenAPI document** for security-design signals. It is offline: it does not resolve hosts, send requests, authenticate, fuzz endpoints, or exploit anything.

## Scope and authorization
Use only specifications you own or are explicitly authorized to assess. The included fixture is synthetic. This is a design/configuration review, not proof that a deployed API is vulnerable.

## Checks
- **OAS-001 — High:** API server URL uses plain HTTP.
- **OAS-002 — High:** API key is declared in a URL query parameter.
- **OAS-003 — Medium:** operation has no declared security requirement at operation or root level.
- **OAS-004 — Medium:** operation explicitly sets an empty security array, overriding inherited security.

Severity is a triage suggestion, not a CVSS score. An intentionally public health endpoint may be correct, and deployment TLS may differ from the specification.

## Requirements and run
Python 3.9+; standard library only.

    python review_openapi.py sample_openapi.json

Exit status is 1 when findings exist and 0 when none are found. The sample is intentionally misconfigured.

Run tests:

    python -m unittest -v

## Example finding

    {
      "id": "OAS-002",
      "severity": "High",
      "title": "API key configured in URL query",
      "evidence": "legacyKey",
      "recommendation": "Prefer an Authorization header or approved secret transport; rotate exposed keys."
    }

## VAPT workflow
1. Record written authorization, API owner, specification version, date, exclusions and approved environment.
2. Obtain a sanitized OpenAPI JSON export; remove tokens, credentials, internal hostnames and personal data.
3. Run this offline reviewer and preserve the original input securely.
4. Validate each observation with the API owner. Confirm which operations are intentionally public and where TLS terminates.
5. Remediate: enforce HTTPS, avoid query-string secrets, and explicitly declare intended authentication requirements.
6. Retest the updated specification; separately verify runtime controls only within authorized scope.

## Limitations
This heuristic checker does not fully validate schemas, resolve references, inspect YAML, prove authorization enforcement, evaluate OAuth scopes, test object-level access control, or assess TLS certificates. False positives and false negatives are possible. Do not use output as certification or as the sole basis for severity.

## Safety
Offline local-file processing only. Do not probe public systems. Keep evidence sanitized and obtain explicit written permission before live testing.

## References
- OWASP Top 10:2025: https://top10.owasp.org/
- OWASP Web Security Testing Guide: https://github.com/OWASP/wstg
The WSTG project is developing version 5.0; pin versioned scenario references in formal reports.
