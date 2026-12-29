#!/usr/bin/env python3
"""Passive checks for an OpenAPI JSON document; never sends network requests."""
import json
import sys
from pathlib import Path

def review(spec):
    findings = []
    servers = spec.get("servers", [])
    for server in servers:
        url = server.get("url", "") if isinstance(server, dict) else ""
        if isinstance(url, str) and url.lower().startswith("http://"):
            findings.append(("HIGH", "HTTP_SERVER", f"Server URL uses HTTP: {url}"))
    schemes = spec.get("components", {}).get("securitySchemes", {})
    if not schemes:
        findings.append(("MEDIUM", "NO_SECURITY_SCHEMES", "No security schemes are documented under components.securitySchemes"))
    global_security = spec.get("security")
    for path, path_item in spec.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        for method, operation in path_item.items():
            if method.lower() not in {"get", "post", "put", "patch", "delete", "options", "head", "trace"} or not isinstance(operation, dict):
                continue
            operation_id = operation.get("operationId", f"{method.upper()} {path}")
            if "security" not in operation and not global_security:
                findings.append(("HIGH", "UNDOCUMENTED_AUTH", f"{operation_id}: no security requirement is declared"))
            if not operation.get("description"):
                findings.append(("INFO", "MISSING_DESCRIPTION", f"{operation_id}: add a security-relevant operation description"))
            responses = operation.get("responses", {})
            if not any(str(code) in {"429", "503"} for code in responses):
                findings.append(("INFO", "RATE_LIMIT_RESPONSE_UNDOCUMENTED", f"{operation_id}: document 429/503 behaviour if applicable"))
    return findings

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 review.py openapi.json", file=sys.stderr)
        return 2
    try:
        spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        if not isinstance(spec, dict):
            raise ValueError("OpenAPI document root must be an object")
        findings = review(spec)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps([{"severity": s, "code": c, "detail": d} for s, c, d in findings], indent=2))
    print(f"\nTotal findings: {len(findings)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
