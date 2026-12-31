"""Explainable offline SOC event triage baseline."""
import json
import sys
from pathlib import Path

def triage(event: dict) -> dict:
    score = 0
    reasons = []
    steps = []
    failed = int(event.get("failed_logins", 0) or 0)
    if failed >= 3:
        score += 25
        reasons.append(f"Repeated authentication failures ({failed})")
        steps.append("Review sign-in timeline, source IP, and MFA outcomes.")
    if event.get("privileged_account") is True:
        score += 20
        reasons.append("Privileged account involved")
        steps.append("Verify the account owner and whether the action was approved.")
    if event.get("endpoint_protection") in {"disabled", "tampered"}:
        score += 35
        reasons.append("Endpoint protection disabled or tampered with")
        steps.append("Check EDR telemetry and escalate if the change is unauthorised.")
    if event.get("unusual_outbound") is True:
        score += 20
        reasons.append("Unusual outbound connection indicator")
        steps.append("Correlate destination, DNS, proxy, and firewall records.")
    score = min(score, 100)
    severity = "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"
    return {
        "event_id": str(event.get("event_id", "unknown")),
        "severity": severity,
        "score": score,
        "reasons": reasons or ["No configured risk indicators matched"],
        "next_steps": steps or ["Review event context and close or enrich according to policy."]
    }

def read_jsonl(path: Path):
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python src/triage.py <events.jsonl>")
    for event in read_jsonl(Path(sys.argv[1])):
        print(json.dumps(triage(event), ensure_ascii=False))

if __name__ == "__main__":
    main()
