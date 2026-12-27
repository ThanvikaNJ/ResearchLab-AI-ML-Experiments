# TLS Certificate Metadata Triage

A beginner-friendly, offline VAPT helper that reviews exported TLS certificate metadata and flags common certificate hygiene issues. It does **not** connect to hosts, scan networks, or validate a live TLS handshake.

## Scope and authorization
Use only certificate metadata collected from systems you own or are explicitly authorized to assess. The included fixture is synthetic. This tool is a triage aid, not a replacement for a full TLS configuration assessment.

## Checks
- Untrusted or incomplete certificate chain (High)
- Hostname/SAN mismatch (High)
- Expired certificate (High)
- Expiry within 30 days (Medium)
- MD5 or SHA-1 signature algorithm (High)

Severity is a starter rubric. Confirm business context and exploitability before assigning final VAPT severity.

## Requirements and run
Python 3.9+; no third-party packages.

```bash
python3 triage.py sample_certificates.json --today 2026-12-27
python3 -m unittest -v
```

The `--today` option makes expiry checks reproducible. Input is a JSON array with `subject`, `not_after` (YYYY-MM-DD), `chain_valid`, `hostname_match`, and `signature_algorithm`.

## Expected sample observations
- `api.lab.example`: certificate expires in 19 days; Medium renewal finding.
- `legacy.lab.example`: expired, untrusted chain, hostname mismatch, and SHA-1; multiple High findings.

These are observations from synthetic metadata, not results from a real server.

## Evidence, remediation, and retest
Preserve the certificate subject, validity dates, SAN/hostname result, chain-validation result, signature algorithm, collection date, and authorized asset identifier. Avoid publishing private keys or personal data.

After remediation, collect fresh metadata and rerun the tool. Confirm the new validity period, hostname match, trusted chain, and modern signature algorithm. Separately perform an authorized live TLS configuration test to assess protocol versions, cipher suites, and handshake behavior.

## Limitations and safety
Metadata can be inaccurate or incomplete; this script does not parse certificates, verify revocation, inspect OCSP/CRL, test protocols/ciphers, or establish trust independently. It makes no network requests. Never use it as proof that a live endpoint is secure.
