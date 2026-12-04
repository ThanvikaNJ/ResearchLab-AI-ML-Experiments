import pytest

from features import extract_features


def test_https_and_subdomain_features():
    result = extract_features("https://docs.example.com/guide")
    assert result["uses_https"] == 1.0
    assert result["subdomain_count"] == 1.0
    assert result["host_is_ip"] == 0.0


def test_ip_host_is_detected():
    result = extract_features("http://192.0.2.10/login")
    assert result["host_is_ip"] == 1.0
    assert result["suspicious_term_count"] >= 1.0


def test_at_symbol_is_detected():
    result = extract_features("http://user@demo.invalid/login")
    assert result["has_at_symbol"] == 1.0


def test_empty_url_is_rejected():
    with pytest.raises(ValueError):
        extract_features("")


def test_url_without_hostname_is_rejected():
    with pytest.raises(ValueError):
        extract_features("https:///missing-host")
