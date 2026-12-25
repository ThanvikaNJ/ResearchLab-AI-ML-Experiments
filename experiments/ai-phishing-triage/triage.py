"""Explainable phishing triage using simple indicators; no network access."""
import re
import sys

URL = re.compile(r"https?://[^\s)\]}>]+", re.I)
RULES = [
    ("url_present", 1, lambda t: bool(URL.search(t))),
    ("credential_language", 2, lambda t: any(x in t for x in ("password", "login", "sign in", "verify your account"))),
    ("urgency_language", 1, lambda t: any(x in t for x in ("urgent", "immediately", "within 24 hours", "suspended"))),
    ("payment_or_prize", 2, lambda t: any(x in t for x in ("wire transfer", "gift card", "you won", "payment required"))),
    ("attachment_language", 1, lambda t: any(x in t for x in ("attached invoice", "enable macros", ".zip", ".html attachment"))),
    ("sender_mismatch_hint", 1, lambda t: "from:" in t and ("reply-to:" in t or "return-path:" in t)),
]

def triage(text: str) -> dict:
    normalized = text.lower()
    evidence = [name for name, _, check in RULES if check(normalized)]
    score = sum(weight for name, weight, _ in RULES if name in evidence)
    level = "high" if score >= 5 else "medium" if score >= 3 else "low"
    return {"score": score, "level": level, "evidence": evidence,
            "disclaimer": "Heuristic only; analyst verification required."}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python triage.py "email text"')
    print(triage(" ".join(sys.argv[1:])))
