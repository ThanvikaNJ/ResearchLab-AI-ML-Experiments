# Offline CORS Policy Auditor

A small VAPT learning tool that reviews a saved JSON representation of a CORS policy and flags risky combinations.

## Checks
- Wildcard allowed origins.
- Wildcard origin with credential support.
- Wildcard methods and request headers.
- Missing allowed-origin configuration.

## Run
```bash
python audit_cors.py sample_config.json
```

## Sample finding
The supplied sample should flag wildcard origins and wildcard origin combined with credentials.

## Limitations
This tool reviews a local JSON file only. It does not crawl or test a live website, validate browser behaviour, or prove exploitability. Confirm findings manually against the application's actual HTTP responses and business requirements.

## Safe use
Only assess configurations you own or have permission to review. Do not use this tool to probe third-party systems.
