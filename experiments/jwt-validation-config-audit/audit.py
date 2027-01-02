"""Offline review of JWT validation configuration (never parses or sends tokens)."""
import argparse
import json
from pathlib import Path

RULES = [
    ("JWT001", "signature_verification", True, "high", "Require cryptographic signature verification."),
    ("JWT002", "reject_none_algorithm", True, "critical", "Reject the unsecured 'none' algorithm."),
    ("JWT003", "issuer_validation", True, "high", "Validate the expected token issuer."),
    ("JWT004", "audience_validation", True, "high", "Validate the intended token audience."),
    ("JWT005", "expiration_validation", True, "high", "Require and validate token expiration."),
    ("JWT006", "allowed_algorithms", "nonempty_list", "high", "Allow-list only approved signing algorithms."),
]

def audit(config):
    findings = []
    for rule_id, key, expected, severity, remediation in RULES:
        value = config.get(key)
        failed = (not isinstance(value, list) or not value) if expected == "nonempty_list" else value is not expected
        if failed:
            findings.append({
                "id": rule_id, "severity": severity, "setting": key,
                "observed": value, "remediation": remediation,
            })
    skew = config.get("clock_skew_seconds", 0)
    if not isinstance(skew, (int, float)) or isinstance(skew, bool) or skew < 0 or skew > 60:
        findings.append({
            "id": "JWT007", "severity": "medium", "setting": "clock_skew_seconds",
            "observed": skew, "remediation": "Use a small, documented clock-skew allowance (0–60 seconds).",
        })
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path, help="JSON validation-policy file")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        parser.error("configuration root must be a JSON object")
    findings = audit(config)
    print(json.dumps({"findings": findings, "count": len(findings)}, indent=2))
    raise SystemExit(1 if findings else 0)

if __name__ == "__main__":
    main()
