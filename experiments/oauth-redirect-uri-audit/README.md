# OAuth Redirect URI Audit (Offline VAPT Lab)

A beginner-friendly Python tool that reviews a **local JSON export** of OAuth client redirect URI registrations. It flags broad wildcard callbacks, non-HTTPS production callbacks, embedded user information, fragments and clients with no registered callback.

## Scope and authorization

- Scope is only the JSON file supplied by the user.
- The tool makes no HTTP requests, performs no login, and does not contact identity providers.
- Use synthetic fixtures or configuration exports you own and are authorised to review.
- Never test third-party OAuth clients or change production identity-provider settings without written approval.

## Requirements and run

Python 3.10+; no third-party packages are required.

```bash
python audit.py samples/clients.json
python -m unittest -v
```

The sample intentionally contains review findings, so the CLI exits with status 1 when findings are present. A clean configuration returns status 0.

## Example output (illustrative)

```text
[HIGH] demo-production NON_HTTPS_REDIRECT: Use HTTPS; HTTP is allowed only for loopback development callbacks.
[HIGH] demo-production WILDCARD_REDIRECT_URI: Wildcard redirect URI can broaden callback destinations.
[MEDIUM] demo-production USERINFO_IN_URI: Credentials must not be embedded in redirect URIs.
[MEDIUM] demo-production FRAGMENT_PRESENT: Remove fragments from registered redirect URIs.
Total findings: 4
```

Exact ordering depends on the input records. The sample output describes the included synthetic cases, not a live assessment.

## Severity rationale and remediation

| Finding | Suggested priority | Remediation |
|---|---|---|
| Wildcard redirect URI | High | Register exact callback URIs; avoid wildcard subdomains and paths. |
| HTTP callback outside loopback development | High | Require HTTPS and verify certificate/host configuration. |
| Embedded user information | Medium | Remove username/password components from the URI. |
| URI fragment | Medium | Register a fragment-free callback and handle tokens through the approved flow. |
| No callback registered | High | Confirm intended client type and configure exact approved callback(s). |

Severity is a learning-oriented default, not a CVSS score. Context, exploitability and impact must be assessed by an authorised reviewer.

## Retest steps

1. Capture the original client configuration and record the approved scope.
2. Apply changes in a test identity-provider tenant first.
3. Export the updated configuration and rerun this tool.
4. Confirm flagged conditions are resolved.
5. Separately verify OAuth protocol behavior, exact redirect matching, state validation and PKCE in an authorised test environment.

## Limitations

This static checker cannot prove that an identity provider enforces exact matching, that an application validates state, or that PKCE is correctly implemented. It does not follow redirects or test endpoints. URL parsing and a clean report do not establish that an OAuth implementation is secure.

## Ethical use

Use only local synthetic data or configuration exports you are explicitly authorised to assess. Do not attempt account takeover, token interception, open-redirect exploitation or testing against public services.
