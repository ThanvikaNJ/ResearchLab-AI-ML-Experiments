"""Offline security-header review for sanitized, authorized assessment captures."""
import argparse
import json
from pathlib import Path

RULES = {
    "strict-transport-security": ("High", "Enable HSTS on HTTPS responses after confirming all subdomains support HTTPS."),
    "content-security-policy": ("Medium", "Define a restrictive Content-Security-Policy; start with report-only and remove unsafe allowances."),
    "x-content-type-options": ("Low", "Set X-Content-Type-Options: nosniff."),
    "x-frame-options": ("Medium", "Use frame-ancestors in CSP; consider X-Frame-Options for legacy browser support."),
    "referrer-policy": ("Low", "Set a privacy-conscious Referrer-Policy such as strict-origin-when-cross-origin."),
    "permissions-policy": ("Low", "Explicitly disable browser features the application does not need."),
}


def audit(headers):
    normalized = {str(k).strip().lower(): str(v).strip() for k, v in headers.items()}
    findings = []
    for name, (severity, remediation) in RULES.items():
        value = normalized.get(name, "")
        reason = ""
        if not value:
            reason = f"Missing {name} response header."
        elif name == "x-content-type-options" and value.lower() != "nosniff":
            reason = f"Unexpected value for {name}: {value!r}."
        elif name == "referrer-policy" and value.lower() in {"unsafe-url", "no-referrer-when-downgrade"}:
            reason = f"Potentially over-permissive {name}: {value!r}."
        if reason:
            findings.append({
                "header": name,
                "severity": severity,
                "evidence": reason,
                "remediation": remediation,
            })
    return findings


def main():
    parser = argparse.ArgumentParser(description="Audit a local JSON file of sanitized HTTP response headers.")
    parser.add_argument("input", type=Path, help="JSON object containing response headers")
    parser.add_argument("--json-out", type=Path, help="Optional path for JSON findings")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not all(isinstance(k, str) for k in data):
            raise ValueError("Input must be a JSON object mapping header names to string values.")
        if not all(isinstance(v, (str, int, float)) for v in data.values()):
            raise ValueError("Header values must be strings or simple numbers.")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    findings = audit(data)
    report = {"finding_count": len(findings), "findings": findings}
    print(json.dumps(report, indent=2))
    if args.json_out:
        args.json_out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
