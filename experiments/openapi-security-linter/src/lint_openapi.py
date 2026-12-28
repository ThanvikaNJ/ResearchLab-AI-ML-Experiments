"""Offline checks for common OpenAPI security documentation gaps."""
import json
import sys
from pathlib import Path

def lint(spec: dict) -> list[dict]:
    findings = []
    servers = spec.get("servers", [])
    for server in servers:
        if str(server.get("url", "")).lower().startswith("http://"):
            findings.append({"severity": "medium", "issue": "Non-TLS server URL", "location": server.get("url")})
    paths = spec.get("paths", {})
    for path, item in paths.items():
        for method, operation in item.items():
            if method.lower() not in {"get", "post", "put", "patch", "delete", "options", "head"} or not isinstance(operation, dict):
                continue
            location = f"{method.upper()} {path}"
            if not operation.get("security", spec.get("security")):
                findings.append({"severity": "high", "issue": "No security requirement declared", "location": location})
            text = (operation.get("description", "") + " " + operation.get("summary", "")).lower()
            if "rate limit" not in text and "throttl" not in text:
                findings.append({"severity": "info", "issue": "Rate-limit guidance not documented", "location": location})
            body = operation.get("requestBody", {}).get("content", {})
            if body and not any(v.get("schema") for v in body.values()):
                findings.append({"severity": "low", "issue": "Request body has no documented schema", "location": location})
    return findings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python src/lint_openapi.py path/to/openapi.json")
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(lint(data), indent=2))
