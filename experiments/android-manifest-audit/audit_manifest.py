#!/usr/bin/env python3
"""Offline, read-only AndroidManifest.xml review helper."""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path

A = "{http://schemas.android.com/apk/res/android}"
DANGEROUS = {
    "android.permission.READ_CONTACTS", "android.permission.WRITE_CONTACTS",
    "android.permission.READ_SMS", "android.permission.SEND_SMS",
    "android.permission.RECORD_AUDIO", "android.permission.CAMERA",
    "android.permission.ACCESS_FINE_LOCATION", "android.permission.READ_CALL_LOG",
    "android.permission.WRITE_EXTERNAL_STORAGE",
}

def audit(path):
    root = ET.parse(path).getroot()
    findings = []
    app = root.find("application")
    if app is None:
        return [{"id":"MANIFEST-001","severity":"INFO","title":"Application element missing",
                 "evidence":"No application element found.","remediation":"Confirm this is a complete Android manifest."}]
    if app.get(A + "debuggable", "false").lower() == "true":
        findings.append({"id":"MANIFEST-002","severity":"HIGH","title":"Debuggable application",
                         "evidence":'android:debuggable="true"',"remediation":"Disable debuggable in release builds and verify the release artifact."})
    if app.get(A + "usesCleartextTraffic", "false").lower() == "true":
        findings.append({"id":"MANIFEST-003","severity":"MEDIUM","title":"Cleartext traffic permitted",
                         "evidence":'android:usesCleartextTraffic="true"',"remediation":"Disable cleartext traffic; use narrowly scoped network security configuration only when justified."})
    for p in root.findall("uses-permission"):
        name = p.get(A + "name", "")
        if name in DANGEROUS:
            findings.append({"id":"MANIFEST-004","severity":"REVIEW","title":"Sensitive permission requested",
                             "evidence":name,"remediation":"Confirm business need, runtime consent, data minimization and secure handling."})
    for tag in ("activity","activity-alias","service","receiver","provider"):
        for component in app.findall(tag):
            name = component.get(A + "name", "(unnamed)")
            exported = component.get(A + "exported")
            filters = component.findall("intent-filter")
            if exported == "true" and not component.get(A + "permission"):
                findings.append({"id":"MANIFEST-005","severity":"HIGH" if tag in ("provider","receiver","service") else "MEDIUM",
                                 "title":"Exported component has no component-level permission",
                                 "evidence":f"{tag} {name} is exported without android:permission.",
                                 "remediation":"Restrict export where possible; otherwise enforce authorization and validate all inputs."})
            if filters and exported is None:
                findings.append({"id":"MANIFEST-006","severity":"REVIEW","title":"Component export status needs platform/context review",
                                 "evidence":f"{tag} {name} has an intent-filter but no explicit android:exported value.",
                                 "remediation":"Set android:exported explicitly and confirm behavior for the target SDK."})
    return findings

def main():
    parser=argparse.ArgumentParser(description="Read-only static Android manifest checks; no device or network access.")
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--json",action="store_true",help="Print machine-readable JSON")
    args=parser.parse_args()
    findings=audit(args.manifest)
    if args.json:
        print(json.dumps(findings,indent=2))
    else:
        for f in findings:
            print(f"[{f['severity']}] {f['id']} - {f['title']}\n  Evidence: {f['evidence']}\n  Fix: {f['remediation']}")
        print(f"\n{len(findings)} finding(s). Review manually before assigning final severity.")

if __name__ == "__main__":
    main()
