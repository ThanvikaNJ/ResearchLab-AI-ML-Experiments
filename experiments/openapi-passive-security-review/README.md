# OpenAPI Passive Security Review

A Python standard-library checker for a local OpenAPI JSON document. It flags documentation-level security gaps without sending requests to an API.

## Checks
- HTTP (non-TLS) server URLs
- Operations without an operation-level or global security declaration
- Missing descriptions for operations
- Missing documented rate-limit response (informational)
- Missing declared API key / HTTP / OAuth2 security schemes

## Run
```bash
python3 review.py sample_openapi.json
```

Python 3.9+; no third-party dependencies. The sample is intentionally small and contains findings.

## Limitations
This is a passive static review, not a penetration test. It cannot establish whether authentication, authorization, rate limits or input validation are correctly enforced at runtime. Test only APIs you own or are explicitly authorised to assess.
