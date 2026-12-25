"""Offline read-only checks for common OpenAPI security design risks."""
import json
import sys
from pathlib import Path

def review(spec):
    findings = []
    for server in spec.get("servers", []):
        url = str(server.get("url", ""))
        if url.startswith("http://"):
            findings.append({"id":"OAS-001","severity":"High","title":"Insecure HTTP API server URL","evidence":url,"recommendation":"Use HTTPS and verify TLS configuration."})
    for name, scheme in spec.get("components", {}).get("securitySchemes", {}).items():
        if scheme.get("type") == "apiKey" and scheme.get("in") == "query":
            findings.append({"id":"OAS-002","severity":"High","title":"API key configured in URL query","evidence":name,"recommendation":"Prefer an Authorization header or approved secret transport; rotate exposed keys."})
    methods = {"get","post","put","patch","delete","options","head","trace"}
    for path, item in spec.get("paths", {}).items():
        if not isinstance(item, dict):
            continue
        for method, operation in item.items():
            if method.lower() not in methods or not isinstance(operation, dict):
                continue
            evidence = f"{method.upper()} {path}"
            if "security" not in operation and "security" not in spec:
                findings.append({"id":"OAS-003","severity":"Medium","title":"Operation has no declared security requirement","evidence":evidence,"recommendation":"Declare intended security globally or per operation; confirm public endpoints are intentional."})
            elif operation.get("security") == []:
                findings.append({"id":"OAS-004","severity":"Medium","title":"Operation explicitly overrides security to anonymous","evidence":evidence,"recommendation":"Verify the endpoint must be public; otherwise remove the empty security override."})
    return findings

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python review_openapi.py <local-openapi.json>")
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    findings = review(spec)
    print(json.dumps({"finding_count":len(findings),"findings":findings}, indent=2))
    raise SystemExit(1 if findings else 0)

if __name__ == "__main__":
    main()
