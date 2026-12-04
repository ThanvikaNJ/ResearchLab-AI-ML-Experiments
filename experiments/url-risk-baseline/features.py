"""Explainable lexical feature extraction for the URL risk demo.

This module performs no DNS lookups, HTTP requests, or page downloads.
"""
from __future__ import annotations

import ipaddress
import re
from urllib.parse import urlsplit

SUSPICIOUS_TERMS = (
    "login", "verify", "account", "secure", "update", "password",
    "wallet", "invoice", "confirm", "signin",
)


def extract_features(url: str) -> dict[str, float]:
    """Return numeric features for a URL string without contacting the URL."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url must be a non-empty string")

    candidate = url.strip()
    parsed = urlsplit(candidate if "://" in candidate else f"//{candidate}")
    host = (parsed.hostname or "").lower()
    if not host:
        raise ValueError("URL must contain a hostname")

    try:
        ipaddress.ip_address(host)
        host_is_ip = 1.0
    except ValueError:
        host_is_ip = 0.0

    labels = [part for part in host.split(".") if part]
    lowered = candidate.lower()
    digits = sum(char.isdigit() for char in candidate)
    query = parsed.query

    return {
        "url_length": float(len(candidate)),
        "uses_https": float(parsed.scheme.lower() == "https"),
        "host_is_ip": host_is_ip,
        "subdomain_count": float(max(0, len(labels) - 2)),
        "has_at_symbol": float("@" in candidate),
        "has_encoded_chars": float(bool(re.search(r"%[0-9a-fA-F]{2}", candidate))),
        "suspicious_term_count": float(sum(term in lowered for term in SUSPICIOUS_TERMS)),
        "digit_ratio": float(digits / max(1, len(candidate))),
        "query_length": float(len(query)),
    }
