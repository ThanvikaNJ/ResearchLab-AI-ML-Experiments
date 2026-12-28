# OpenAPI Security Linter

An offline VAPT helper that reviews an OpenAPI JSON document for common API security documentation gaps.

## Checks
- Operations without declared security requirements.
- HTTP (non-TLS) server URLs.
- Missing rate-limit guidance in descriptions.
- Operations that accept request bodies without a documented schema.

## Run
```bash
python -m unittest discover -s tests -v
python src/lint_openapi.py samples/api.json
```

Only inspect API specifications you own or are authorized to assess. This tool parses a local file and does not send requests to an API.

## Limitations
This is a documentation linter, not a penetration tester. A declared security scheme does not prove correct authorization enforcement. Validate findings manually and test the running API in an approved environment.
