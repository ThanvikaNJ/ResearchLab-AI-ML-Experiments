# Offline CORS Policy Review Lab

A small Python tool that reviews **saved, synthetic CORS configuration** and reports risky policy patterns. It is a defensive VAPT learning exercise; it does not send HTTP requests or scan hosts.

## Purpose

Practice reviewing Cross-Origin Resource Sharing (CORS) policy settings, recording evidence, prioritizing findings, and recommending fixes.

## Features

- Detects wildcard origins, including wildcard plus credential allowance.
- Flags the special `null` origin and the TRACE method.
- Notes broad request-header allowance when credentials are enabled.
- Produces JSON findings with severity, evidence, and remediation.
- Includes synthetic examples and regression tests.

## Scope and authorization

Input is a local JSON file only. Use synthetic fixtures or configuration files you are explicitly authorized to review. No target URL, network connection, exploit, or real user data is required.

## Setup and run

Python 3.9+; no third-party packages are needed.

```bash
cd experiments/cors-policy-review
python audit.py sample_policies.json
python audit.py sample_policies.json --output findings.json
python -m unittest -v
```

## Example

The sample includes:
- `demo-public-api`: High — wildcard origin with credentials enabled.
- `demo-internal-dashboard`: no finding for its specific origin and narrow methods.
- `demo-legacy-service`: Medium — null origin and TRACE are allowed.

Severity is a learning triage label, not a CVSS score. Actual impact depends on application behavior, browser enforcement, authentication, and exposed data.

## Evidence, remediation, and retesting

1. Preserve the exact policy file/version and the generated JSON report as evidence.
2. Confirm the finding against the application owner's intended origin, methods, headers, and credential requirements.
3. Replace broad origins with an explicit allowlist; remove unused methods and headers; avoid enabling credentials unless necessary.
4. Re-run this offline audit against the corrected configuration.
5. Separately validate browser behavior in an authorized staging environment; this tool alone cannot prove exploitability or effective server behavior.

## Limitations

This is a static configuration review, not a full CORS implementation test. It does not parse server code, evaluate origin reflection, inspect response headers, or model browser behavior. It may produce false positives where a broad setting is intentional and appropriately isolated.

## Ethical and safety notes

Review only configurations you own or have written permission to assess. Do not test public services or send crafted requests to third-party systems. Sanitize secrets and internal hostnames before publishing evidence.
