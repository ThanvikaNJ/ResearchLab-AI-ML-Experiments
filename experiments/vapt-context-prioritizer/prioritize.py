"""Offline, explainable prioritisation of authorised VAPT findings."""
import argparse
import csv
from pathlib import Path

SEVERITY_POINTS = {
    "informational": 10, "low": 25, "medium": 45,
    "high": 60, "critical": 70,
}
CRITICALITY_POINTS = {"low": 0, "medium": 2, "high": 3, "critical": 5}


def as_bool(value):
    normalized = str(value).strip().lower()
    if normalized not in {"true", "false"}:
        raise ValueError(f"Expected true/false, got {value!r}")
    return normalized == "true"


def prioritize(row):
    severity = row["severity"].strip().lower()
    criticality = row["asset_criticality"].strip().lower()
    if severity not in SEVERITY_POINTS:
        raise ValueError(f"Unknown severity: {severity}")
    if criticality not in CRITICALITY_POINTS:
        raise ValueError(f"Unknown asset criticality: {criticality}")

    exposed = as_bool(row["internet_exposed"])
    exploited = as_bool(row["known_exploited"])
    score = min(100, SEVERITY_POINTS[severity]
                + (10 if exposed else 0)
                + (15 if exploited else 0)
                + CRITICALITY_POINTS[criticality])
    reasons = [f"severity={severity}", f"asset={criticality}"]
    if exposed:
        reasons.append("internet-exposed")
    if exploited:
        reasons.append("known-exploited")
    band = "Critical" if score >= 80 else "High" if score >= 60 else (
        "Medium" if score >= 40 else "Low")
    return {**row, "priority_score": score, "priority_band": band,
            "rationale": "; ".join(reasons)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("prioritized_findings.csv"))
    args = parser.parse_args()
    with args.input_csv.open(newline="", encoding="utf-8") as handle:
        results = [prioritize(row) for row in csv.DictReader(handle)]
    if not results:
        raise SystemExit("No findings found in input CSV")
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(sorted(results, key=lambda item: item["priority_score"], reverse=True))
    print(f"Wrote {len(results)} prioritised findings to {args.output}")


if __name__ == "__main__":
    main()
