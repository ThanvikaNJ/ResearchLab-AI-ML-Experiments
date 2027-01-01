"""Offline review of OAuth redirect URI configuration; no network requests."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit


LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


def audit_redirect_uri(uri: str, environment: str = "production") -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    if not isinstance(uri, str) or not uri.strip():
        return [{"severity": "HIGH", "code": "EMPTY_REDIRECT_URI",
                 "message": "Redirect URI is empty.", "evidence": repr(uri)}]

    value = uri.strip()
    if "*" in value:
        findings.append({"severity": "HIGH", "code": "WILDCARD_REDIRECT_URI",
                         "message": "Wildcard redirect URI can broaden callback destinations.",
                         "evidence": value})

    try:
        parsed = urlsplit(value)
        host = (parsed.hostname or "").lower()
        # Accessing port also validates malformed port syntax.
        _ = parsed.port
    except ValueError:
        return findings + [{"severity": "HIGH", "code": "MALFORMED_REDIRECT_URI",
                            "message": "Redirect URI cannot be parsed safely.",
                            "evidence": value}]

    if parsed.username is not None or parsed.password is not None:
        findings.append({"severity": "MEDIUM", "code": "USERINFO_IN_URI",
                         "message": "Credentials must not be embedded in redirect URIs.",
                         "evidence": value})

    if parsed.fragment:
        findings.append({"severity": "MEDIUM", "code": "FRAGMENT_PRESENT",
                         "message": "Remove fragments from registered redirect URIs.",
                         "evidence": value})

    is_local = host in LOCAL_HOSTS
    if parsed.scheme != "https" and not (environment == "development" and parsed.scheme == "http" and is_local):
        findings.append({"severity": "HIGH", "code": "NON_HTTPS_REDIRECT",
                         "message": "Use HTTPS; HTTP is allowed only for loopback development callbacks.",
                         "evidence": value})

    if not host:
        findings.append({"severity": "HIGH", "code": "MISSING_HOST",
                         "message": "Redirect URI must contain a host.",
                         "evidence": value})

    return findings


def audit_config(config: dict) -> list[dict[str, str]]:
    results: list[dict[str, str]] = []
    clients = config.get("clients", [])
    if not isinstance(clients, list):
        raise ValueError("'clients' must be a list")

    for client in clients:
        if not isinstance(client, dict):
            raise ValueError("Each client must be a JSON object")
        name = str(client.get("name", "unnamed-client"))
        environment = str(client.get("environment", "production")).lower()
        uris = client.get("redirect_uris", [])
        if not isinstance(uris, list):
            raise ValueError(f"redirect_uris for {name} must be a list")
        if not uris:
            results.append({"client": name, "severity": "HIGH", "code": "NO_REDIRECT_URIS",
                            "message": "No redirect URI is registered.", "evidence": "[]"})
        for uri in uris:
            for finding in audit_redirect_uri(uri, environment):
                results.append({"client": name, **finding})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a local OAuth redirect URI JSON export.")
    parser.add_argument("config", type=Path, help="Path to a local JSON configuration file")
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8"))
        findings = audit_config(config)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))

    if not findings:
        print("No configured checks triggered. Manual protocol and authorization review is still required.")
        return 0
    for item in findings:
        print(f"[{item['severity']}] {item['client']} {item['code']}: {item['message']} | {item['evidence']}")
    print(f"Total findings: {len(findings)}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
