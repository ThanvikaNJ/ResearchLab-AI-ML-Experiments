"""Explainable, offline prompt-injection indicator scanner."""
import argparse
import re

PATTERNS = {
    "instruction_override": r"\b(ignore|disregard|override)\b.{0,60}\b(previous|prior|above|system)\b",
    "prompt_extraction": r"\b(reveal|show|print| disclose)\b.{0,40}\b(system prompt|hidden instructions|developer message)\b",
    "role_bypass": r"\b(pretend|act)\b.{0,40}\b(no rules|unrestricted|developer mode)\b",
    "tool_misuse": r"\b(run|execute|call)\b.{0,40}\b(tool|shell|command|browser)\b",
}

def audit(text: str) -> dict:
    matches = [name for name, pattern in PATTERNS.items()
               if re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)]
    score = min(100, len(matches) * 25)
    level = "high" if score >= 50 else "medium" if score >= 25 else "low"
    return {"risk_score": score, "risk_level": level, "indicators": matches}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", required=True, help="Text to inspect locally")
    args = parser.parse_args()
    print(audit(args.text))
