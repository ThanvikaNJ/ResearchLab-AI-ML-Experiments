#!/usr/bin/env python3
"""Offline triage of exported TLS certificate metadata (no network connections)."""
import argparse
import json
from datetime import date
from pathlib import Path

WEAK_SIGNATURES = {"md5", "sha1"}

def assess(record, today=None):
    today = today or date.today()
    findings = []
    expiry = date.fromisoformat(record["not_after"])
    days_left = (expiry - today).days

    if not record.get("chain_valid", False):
        findings.append({"id": "TLS-001", "severity": "High",
                         "title": "Certificate chain is not trusted",
                         "remediation": "Install a certificate issued by a trusted CA and serve the complete intermediate chain."})
    if not record.get("hostname_match", False):
        findings.append({"id": "TLS-002", "severity": "High",
                         "title": "Certificate hostname mismatch",
                         "remediation": "Issue a certificate whose Subject Alternative Name covers the intended hostname."})
    if days_left < 0:
        findings.append({"id": "TLS-003", "severity": "High",
                         "title": "Certificate has expired",
                         "remediation": "Renew and deploy the certificate, then verify the served chain."})
    elif days_left <= 30:
        findings.append({"id": "TLS-004", "severity": "Medium",
                         "title": f"Certificate expires in {days_left} days",
                         "remediation": "Renew before expiry and verify automated renewal monitoring."})
    signature = record.get("signature_algorithm", "").lower()
    if signature in WEAK_SIGNATURES:
        findings.append({"id": "TLS-005", "severity": "High",
                         "title": f"Weak signature algorithm: {signature}",
                         "remediation": "Replace with a certificate using a modern signature algorithm such as SHA-256 or stronger."})
    return {"subject": record.get("subject", "unknown"), "days_until_expiry": days_left,
            "findings": findings, "status": "review" if findings else "no_metadata_flags"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file containing exported certificate metadata")
    parser.add_argument("--today", help="Override date for reproducible tests (YYYY-MM-DD)")
    args = parser.parse_args()
    records = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        parser.error("input must be a JSON array of certificate metadata objects")
    today = date.fromisoformat(args.today) if args.today else date.today()
    print(json.dumps([assess(item, today) for item in records], indent=2))

if __name__ == "__main__":
    main()
