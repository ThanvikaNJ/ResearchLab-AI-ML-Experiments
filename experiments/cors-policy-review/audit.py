"""Offline CORS policy review for JSON fixtures; never sends network requests."""
import argparse
import json
from pathlib import Path


def audit_policy(policy):
    findings = []
    name = policy.get("name", "unnamed-service")
    origins = policy.get("allow_origins", [])
    credentials = policy.get("allow_credentials", False)
    methods = policy.get("allow_methods", [])
    headers = policy.get("allow_headers", [])

    if not isinstance(origins, list) or not isinstance(methods, list) or not isinstance(headers, list):
        return [{"service": name, "severity": "High", "issue": "Malformed policy fields",
                 "evidence": "Origins, methods and headers must be JSON arrays.",
                 "remediation": "Correct the policy schema and review it again."}]

    if "*" in origins and credentials is True:
        findings.append({"service": name, "severity": "High",
                         "issue": "Wildcard origin combined with credentials",
                         "evidence": "allow_origins contains '*' and allow_credentials is true.",
                         "remediation": "Allow only explicitly trusted origins; keep credentials disabled unless required."})
    elif "*" in origins:
        findings.append({"service": name, "severity": "Medium",
                         "issue": "Wildcard origin",
                         "evidence": "allow_origins contains '*'.",
                         "remediation": "Replace '*' with the smallest required origin allowlist."})

    if "null" in origins:
        findings.append({"service": name, "severity": "Medium",
                         "issue": "Null origin is trusted",
                         "evidence": "allow_origins contains 'null'.",
                         "remediation": "Remove the null origin unless a documented, isolated use case requires it."})

    if "*" in headers and credentials is True:
        findings.append({"service": name, "severity": "Low",
                         "issue": "Broad request-header allowance with credentials",
                         "evidence": "allow_headers contains '*' while credentials are enabled.",
                         "remediation": "List only the request headers the application needs."})

    if "TRACE" in [str(method).upper() for method in methods]:
        findings.append({"service": name, "severity": "Medium",
                         "issue": "TRACE method is allowed by policy",
                         "evidence": "allow_methods contains TRACE.",
                         "remediation": "Remove TRACE unless there is a documented requirement."})

    return findings


def main():
    parser = argparse.ArgumentParser(description="Review saved CORS policy JSON without contacting a server.")
    parser.add_argument("input", help="Path to a JSON file containing a policies array")
    parser.add_argument("--output", help="Optional path for a JSON findings report")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    findings = [finding for policy in data.get("policies", []) for finding in audit_policy(policy)]
    report = {"scope": "offline configuration review", "findings_count": len(findings), "findings": findings}
    rendered = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
