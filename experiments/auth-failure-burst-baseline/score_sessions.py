"""Explainable triage scoring for synthetic authentication sessions.

This is a teaching baseline, not a production detection or probability model.
"""
from __future__ import annotations

import csv
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "sample_auth_sessions.csv"


def score_session(row: dict[str, str]) -> tuple[int, list[str]]:
    """Return a bounded heuristic score (0-100) and the reasons for it."""
    score = 0
    reasons: list[str] = []

    failed = int(row["failed_attempts_10m"])
    accounts = int(row["distinct_accounts"])
    success_after_failures = row["success_after_failures"].strip().lower() == "true"
    new_country = row["new_country"].strip().lower() == "true"

    if failed >= 10:
        score += 40
        reasons.append("10 or more failed logins in 10 minutes")
    elif failed >= 5:
        score += 25
        reasons.append("5-9 failed logins in 10 minutes")
    elif failed >= 3:
        score += 10
        reasons.append("3-4 failed logins in 10 minutes")

    if accounts >= 4:
        score += 25
        reasons.append("attempts span 4 or more accounts")
    elif accounts >= 2:
        score += 10
        reasons.append("attempts span multiple accounts")

    if success_after_failures:
        score += 25
        reasons.append("successful login observed after failures")
    if new_country:
        score += 10
        reasons.append("new country signal present")

    return min(score, 100), reasons


def load_sessions(path: Path = DATA_PATH) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    for row in load_sessions():
        score, reasons = score_session(row)
        decision = "REVIEW" if score >= 40 else "LOW PRIORITY"
        print(f'{row["session_id"]}: {score:3d}/100  {decision}')
        for reason in reasons:
            print(f"  - {reason}")


if __name__ == "__main__":
    main()
