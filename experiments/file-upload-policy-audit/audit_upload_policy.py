#!/usr/bin/env python3
"""Audit synthetic file-upload policy records. No files are uploaded or opened."""
import argparse, json
from pathlib import Path

DANGEROUS = {".php", ".php5", ".phtml", ".jsp", ".jspx", ".asp", ".aspx", ".exe", ".sh"}

def audit(record):
    findings=[]
    name=str(record.get("filename",""))
    suffix=Path(name).suffix.lower()
    if not name or "/" in name or "\\\\" in name or name in {".",".."}:
        findings.append(("HIGH","UPLOAD-001","Unsafe or path-like filename"))
    if suffix in DANGEROUS:
        findings.append(("HIGH","UPLOAD-002","Executable or server-side script extension allowed"))
    declared=str(record.get("declared_mime","")).lower()
    detected=str(record.get("detected_mime","")).lower()
    if declared and detected and declared != detected:
        findings.append(("MEDIUM","UPLOAD-003","Declared MIME type differs from detected type"))
    limit=record.get("max_size_bytes")
    size=record.get("size_bytes")
    if not isinstance(limit,int) or limit <= 0:
        findings.append(("MEDIUM","UPLOAD-004","No valid upload size limit configured"))
    elif isinstance(size,int) and size > limit:
        findings.append(("MEDIUM","UPLOAD-005","Sample file exceeds configured size limit"))
    if record.get("publicly_executable") is True:
        findings.append(("CRITICAL","UPLOAD-006","Uploaded content is publicly executable"))
    if record.get("storage_outside_webroot") is not True:
        findings.append(("HIGH","UPLOAD-007","Storage outside web root is not confirmed"))
    return [{"severity":s,"id":i,"finding":m} for s,i,m in findings]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",help="JSON array of synthetic upload-policy records")
    args=p.parse_args()
    records=json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(records,list): p.error("input must contain a JSON array")
    output=[{"filename":r.get("filename","(missing)"),"findings":audit(r)} for r in records]
    print(json.dumps(output,indent=2))
if __name__=="__main__": main()
