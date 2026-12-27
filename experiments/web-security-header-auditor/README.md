# Web Security Header Auditor

A small Python tool for checking common HTTP security response headers on a web application you own or are explicitly authorised to assess.

## Checks
- Content-Security-Policy
- Strict-Transport-Security
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy
- X-Frame-Options (informational; CSP frame-ancestors is preferred)

## Run
```bash
python src/audit_headers.py https://your-authorised-lab.example
python -m unittest discover -s tests -v
```
Uses Python standard library only. It performs a single HTTP GET and does not crawl, fuzz, exploit, or submit forms.

## Output and limitations
Reports missing headers as review recommendations, not confirmed vulnerabilities. Header requirements depend on application architecture and deployment. HSTS is meaningful only over HTTPS. A present header can still be misconfigured; inspect its value manually.

## Authorisation
Only test systems you own or have written permission to assess. Do not point this tool at third-party systems without authorisation.