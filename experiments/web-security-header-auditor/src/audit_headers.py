"""Single-request passive security-header review for authorised targets."""
import argparse
import json
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen

EXPECTED = {
    "content-security-policy": "Review whether CSP restricts script and object sources.",
    "strict-transport-security": "For HTTPS sites, review HSTS max-age and includeSubDomains policy.",
    "x-content-type-options": "Consider nosniff to reduce MIME-sniffing risk.",
    "referrer-policy": "Set a policy appropriate to the application's privacy needs.",
    "permissions-policy": "Restrict browser features the application does not need.",
    "x-frame-options": "Review framing protection; CSP frame-ancestors is the modern control."
}

def audit(url, timeout=8):
    request = Request(url, headers={"User-Agent": "Authorised-Security-Header-Audit/1.0"})
    try:
        with urlopen(request, timeout=timeout) as response:
            headers = {k.lower(): v for k, v in response.headers.items()}
            results = []
            for name, advice in EXPECTED.items():
                results.append({"header": name, "present": name in headers,
                                "value": headers.get(name, ""),
                                "recommendation": "" if name in headers else advice})
            return {"url": url, "status": response.status, "checks": results}
    except (HTTPError, URLError, TimeoutError, ValueError) as exc:
        raise RuntimeError(f"Request failed: {exc}") from exc

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="URL of an authorised application")
    parser.add_argument("--timeout", type=int, default=8)
    args = parser.parse_args()
    if not args.url.startswith("https://"):
        parser.error("Use an HTTPS URL for this assessment")
    try:
        print(json.dumps(audit(args.url, args.timeout), indent=2))
    except RuntimeError as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()