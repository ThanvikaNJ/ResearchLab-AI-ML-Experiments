"""Passive OpenAPI JSON security hygiene review. No network requests."""
import json
import sys
from pathlib import Path

def review(spec):
    findings = []
    for server in spec.get("servers", []):
        url = server.get("url", "")
        if url.startswith("http://"):
            findings.append({"severity":"medium","check":"insecure_server_url","detail":url})
    components = spec.get("components", {}).get("securitySchemes", {})
    global_security = spec.get("security")
    if not global_security:
        findings.append({"severity":"high","check":"no_global_security","detail":"No top-level security requirement"})
    paths = spec.get("paths", {})
    for route, item in paths.items():
        for method, operation in item.items():
            if method.lower() not in {"get","post","put","patch","delete","options","head","trace"}:
                continue
            if "security" not in operation and not global_security:
                findings.append({"severity":"high","check":"operation_without_security","detail":f"{method.upper()} {route}"})
    referenced = set()
    for requirement in (global_security or []):
        referenced.update(requirement.keys())
    for item in paths.values():
        for operation in item.values():
            if isinstance(operation, dict):
                for requirement in operation.get("security", []):
                    referenced.update(requirement.keys())
    for name in components:
        if name not in referenced:
            findings.append({"severity":"low","check":"unused_security_scheme","detail":name})
    return findings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python api_review.py openapi.json")
    document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(review(document), indent=2))
