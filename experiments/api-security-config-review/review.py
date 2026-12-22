"""Review a saved API configuration snapshot; never sends network requests."""
import argparse, json
from pathlib import Path

def review(data):
    findings = []
    def add(check, severity, detail, remediation):
        findings.append({"check":check,"severity":severity,"detail":detail,"remediation":remediation})
    if data.get("authentication_required") is False:
        add("AUTH-01","High","Authentication is not required for the described API.","Require authentication for protected routes and test authorization per role.")
    cors = data.get("cors", {})
    if cors.get("allow_origin") == "*" and cors.get("allow_credentials") is True:
        add("CORS-01","High","Wildcard origin is combined with credential support in the snapshot.","Use an explicit origin allowlist and validate it server-side.")
    if data.get("debug_mode") is True:
        add("DEBUG-01","Medium","Debug mode is enabled.","Disable debug mode in deployed environments and avoid exposing stack traces.")
    cookies = data.get("session_cookie", {})
    if cookies and cookies.get("secure") is False:
        add("COOKIE-01","High","Session cookie lacks the Secure attribute.","Set Secure and serve the application only over HTTPS.")
    if cookies and cookies.get("httponly") is False:
        add("COOKIE-02","Medium","Session cookie lacks HttpOnly.","Set HttpOnly unless client-side access is explicitly required.")
    if cookies and str(cookies.get("samesite","")).lower() in ("","none"):
        add("COOKIE-03","Medium","SameSite is absent or set to None.","Prefer SameSite=Lax or Strict where application flows permit.")
    if data.get("rate_limit_configured") is False:
        add("RATE-01","Medium","No rate limit is declared in the supplied snapshot.","Define per-user and per-route limits; monitor and test expected responses.")
    if not findings:
        add("BASELINE-01","Info","No configured checks were flagged; this is not proof of security.","Validate runtime behavior, access controls, logging and business logic in an authorized test.")
    order = {"High":0,"Medium":1,"Low":2,"Info":3}
    return sorted(findings,key=lambda f:order[f["severity"]])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    data=json.loads(args.snapshot.read_text(encoding="utf-8"))
    report={"scope":"offline configuration snapshot only","findings":review(data)}
    rendered=json.dumps(report,indent=2)
    if args.output: args.output.write_text(rendered+"\n",encoding="utf-8")
    else: print(rendered)

if __name__=="__main__": main()
