#!/usr/bin/env python3
"""Offline checklist scorer for defensive agentic-AI security reviews."""
import json
import sys
from pathlib import Path

CONTROLS = {
    "least_privilege_tools": ("Tool permissions are restricted to the minimum required", "Remove unused tools and scope each tool to the minimum required actions."),
    "human_approval": ("Human approval gates consequential actions", "Require an explicit human approval step before sensitive or irreversible actions."),
    "untrusted_input_isolation": ("Untrusted content is isolated from trusted instructions", "Treat retrieved pages, files and user content as data; delimit and validate them."),
    "secrets_managed_securely": ("Secrets are stored outside prompts and source code", "Use a secrets manager and short-lived credentials; never place secrets in prompts."),
    "audit_logging": ("Agent actions and tool calls are logged", "Log identity, tool, timestamp, decision and outcome while protecting sensitive data."),
    "egress_restricted": ("Outbound network access is allow-listed", "Restrict outbound destinations and monitor unusual model/API traffic."),
    "supply_chain_reviewed": ("Dependencies, models and agent extensions are reviewed", "Pin dependencies, verify provenance and review agent configuration changes."),
}

def assess(data):
    controls = data.get("controls", {})
    if not isinstance(controls, dict):
        raise ValueError("'controls' must be a JSON object")
    results = []
    for key, (label, fix) in CONTROLS.items():
        passed = controls.get(key) is True
        results.append({"control": key, "label": label, "status": "PASS" if passed else "GAP", "recommendation": None if passed else fix})
    passed = sum(item["status"] == "PASS" for item in results)
    return {"assessment": data.get("name", "Unnamed AI agent"), "score": f"{passed}/{len(results)}", "results": results}

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 assessor.py assessment.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        report = assess(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
