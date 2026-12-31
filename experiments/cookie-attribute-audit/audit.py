"""Offline review of synthetic Set-Cookie headers; never sends network requests."""
import argparse
import json
from pathlib import Path

def audit_cookie(line):
    parts = [p.strip() for p in line.split(";")]
    if not parts or "=" not in parts[0]:
        raise ValueError("Cookie header must start with name=value")
    name = parts[0].split("=", 1)[0].strip()
    attrs = {}
    flags = set()
    for part in parts[1:]:
        if not part:
            continue
        if "=" in part:
            key, value = part.split("=", 1)
            attrs[key.strip().lower()] = value.strip()
        else:
            flags.add(part.lower())
    findings = []
    def add(severity, code, detail, fix):
        findings.append({"severity": severity, "code": code, "detail": detail, "remediation": fix})
    if "secure" not in flags:
        add("Medium", "COOKIE_NO_SECURE", "Cookie lacks Secure; browsers may send it over HTTP.", "Add Secure and serve the application exclusively over HTTPS.")
    if "httponly" not in flags:
        add("Medium", "COOKIE_NO_HTTPONLY", "Cookie is accessible to client-side scripts.", "Add HttpOnly unless script access is an intentional, documented requirement.")
    same_site = attrs.get("samesite", "").lower()
    if not same_site:
        add("Low", "COOKIE_NO_SAMESITE", "SameSite is not explicitly set.", "Set SameSite=Lax or Strict where application flows permit.")
    elif same_site == "none" and "secure" not in flags:
        add("High", "COOKIE_SAMESITE_NONE_WITHOUT_SECURE", "SameSite=None requires Secure in modern browsers.", "Use Secure with SameSite=None, or choose Lax/Strict.")
    elif same_site not in {"lax", "strict", "none"}:
        add("Low", "COOKIE_INVALID_SAMESITE", f"Unrecognized SameSite value: {attrs['samesite']}.", "Use Lax, Strict, or None.")
    if name.startswith("__Secure-") and "secure" not in flags:
        add("High", "SECURE_PREFIX_REQUIREMENT", "__Secure- cookie name requires Secure.", "Add Secure or rename the cookie after reviewing its purpose.")
    if name.startswith("__Host-"):
        if "secure" not in flags:
            add("High", "HOST_PREFIX_SECURE", "__Host- cookie requires Secure.", "Add Secure.")
        if attrs.get("path") != "/":
            add("High", "HOST_PREFIX_PATH", "__Host- cookie requires Path=/.", "Set Path=/.")
        if "domain" in attrs:
            add("High", "HOST_PREFIX_DOMAIN", "__Host- cookie must not include Domain.", "Remove the Domain attribute.")
    return {"cookie_name": name, "findings": findings, "status": "Review required" if findings else "No configured checks failed"}

def main():
    parser = argparse.ArgumentParser(description="Audit Set-Cookie lines from an offline JSON fixture.")
    parser.add_argument("input", nargs="?", default="sample_cookies.json")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    results = [audit_cookie(item) for item in data["set_cookie_headers"]]
    print(json.dumps(results, indent=2))
if __name__ == "__main__":
    main()
