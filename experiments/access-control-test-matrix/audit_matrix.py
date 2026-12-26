#!/usr/bin/env python3
"""Review recorded authorization test outcomes from a CSV file (offline only)."""
import argparse
import csv
import json
from pathlib import Path

REQUIRED = {"principal", "resource", "action", "expected", "actual"}

def audit_rows(rows):
    findings = []
    for line, row in enumerate(rows, start=2):
        expected = row["expected"].strip().lower()
        actual = row["actual"].strip().lower()
        if expected not in {"allow", "deny"} or actual not in {"allow", "deny"}:
            raise ValueError(f"row {line}: expected and actual must be allow or deny")
        if expected == "deny" and actual == "allow":
            findings.append({
                "row": line,
                "principal": row["principal"],
                "resource": row["resource"],
                "action": row["action"],
                "finding": "unexpected_access_granted",
                "severity": "high",
                "recommendation": "Enforce server-side authorization for this principal, resource, and action; add a negative regression test."
            })
        elif expected == "allow" and actual == "deny":
            findings.append({
                "row": line,
                "principal": row["principal"],
                "resource": row["resource"],
                "action": row["action"],
                "finding": "expected_access_denied",
                "severity": "review",
                "recommendation": "Review role and ownership policy; confirm the test expectation before changing controls."
            })
    return {"tests": len(rows), "passed": len(rows) - len(findings), "findings": findings}

def load_csv(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not REQUIRED.issubset(reader.fieldnames):
            missing = sorted(REQUIRED - set(reader.fieldnames or []))
            raise ValueError("missing CSV columns: " + ", ".join(missing))
        return list(reader)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="CSV of manually recorded authorized lab tests")
    parser.add_argument("--output", help="Optional JSON report path")
    args = parser.parse_args()
    report = audit_rows(load_csv(args.csv_file))
    rendered = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
