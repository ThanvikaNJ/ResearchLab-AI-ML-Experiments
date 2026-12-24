"""Offline, explainable prioritisation of sanitised dependency findings."""
from __future__ import annotations
import json
import sys
from pathlib import Path

BASE_POINTS = {"critical": 40, "high": 30, "medium": 20, "low": 10}


def score_finding(finding: dict) -> dict:
    severity = str(finding.get("severity", "")).lower()
    if severity not in BASE_POINTS:
        raise ValueError(f"Unsupported severity: {severity!r}")
    score = BASE_POINTS[severity]
    reasons = [f"severity={severity} (+{BASE_POINTS[severity]})"]
    if not isinstance(finding.get("kev"), bool):
        raise ValueError("kev must be a boolean")
    if not isinstance(finding.get("internet_exposed"), bool):
        raise ValueError("internet_exposed must be a boolean")
    if not isinstance(finding.get("fix_available"), bool):
        raise ValueError("fix_available must be a boolean")
    if finding["kev"]:
        score += 30
        reasons.append("known_exploited_vulnerability (+30)")
    if finding["internet_exposed"]:
        score += 15
        reasons.append("internet_exposed_asset (+15)")
    if finding["fix_available"]:
        score += 5
        reasons.append("fix_available (+5)")
    result = dict(finding)
    result["priority_score"] = min(score, 100)
    result["priority_reasons"] = reasons
    return result


def rank_findings(findings: list[dict]) -> list[dict]:
    ranked = [score_finding(item) for item in findings]
    return sorted(ranked, key=lambda item: item["priority_score"], reverse=True)


def main() -> int:
    base = Path(__file__).resolve().parent
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "sample_findings.json"
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    findings = json.loads(input_path.read_text(encoding="utf-8"))
    ranked = rank_findings(findings)
    rendered = json.dumps(ranked, indent=2) + "\n"
    if output_path:
        output_path.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
