"""Audit a saved CORS configuration JSON file; does not send network requests."""
import json
import sys

def audit(config: dict) -> list[str]:
    findings = []
    origins = config.get("allowed_origins", [])
    credentials = bool(config.get("allow_credentials", False))
    if "*" in origins:
        findings.append("HIGH: wildcard origin is allowed")
    if credentials and "*" in origins:
        findings.append("HIGH: wildcard origin combined with credentials")
    if not origins:
        findings.append("MEDIUM: no allowed origins are documented")
    if config.get("allow_methods") == ["*"]:
        findings.append("MEDIUM: wildcard HTTP methods are allowed")
    if config.get("allow_headers") == ["*"]:
        findings.append("LOW: wildcard request headers are allowed")
    if not findings:
        findings.append("INFO: no flagged patterns in this configuration")
    return findings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python audit_cors.py sample_config.json")
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    print("\n".join(audit(data)))
