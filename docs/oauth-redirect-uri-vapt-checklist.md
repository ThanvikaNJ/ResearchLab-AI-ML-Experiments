# OAuth Redirect URI VAPT Review Checklist

## 1. Scope and permission
- Record the application, client ID alias, environment and owner.
- Obtain written approval for the identity-provider tenant and test accounts.
- Define permitted flows, callback hosts, test window and prohibited actions.
- Prefer a non-production tenant and synthetic users.

## 2. Configuration review
- Export registered redirect URIs without exposing client secrets or tokens.
- Check that production callbacks use HTTPS.
- Check for wildcard hosts, wildcard paths and overly broad callback patterns.
- Confirm callback URIs are exact and environment-specific.
- Check for embedded credentials, fragments and unexpected query parameters.
- Confirm development-only loopback callbacks are not enabled for production clients.
- Review whether callback registrations are still required and owned.

## 3. Safe validation
- Review configuration offline first; do not send crafted requests to a provider.
- In an approved test tenant, verify exact-match behavior using owner-provided test cases.
- Review OAuth state validation and PKCE configuration separately.
- Do not attempt to capture, replay or exchange real user authorization codes.
- Record sanitised evidence: client alias, environment, URI pattern, timestamp and configuration source. Redact tokens, secrets and personal data.

## 4. Severity rationale
- **High:** wildcard or non-HTTPS production callback that could materially broaden code/token delivery destinations.
- **Medium:** unnecessary URI components or development callback exposure with limited demonstrated impact.
- **Informational:** stale or undocumented callback registration without evidence of exploitability.
- Adjust severity based on reachable flows, provider matching behavior, user impact and compensating controls. Do not assign a CVSS score without supporting evidence.

## 5. Remediation
- Replace wildcards with exact callback URI registrations.
- Enforce HTTPS for production and isolate loopback callbacks to development clients.
- Remove URI user information and fragments.
- Remove stale callback entries and document ownership.
- Enforce state validation and PKCE as appropriate to the OAuth flow.

## 6. Retesting and reporting
- Re-export the configuration after changes.
- Rerun the offline review and compare before/after findings.
- In the authorised test tenant, verify exact matching and approved OAuth flow behavior.
- Attach sanitised before/after evidence, finding rationale, remediation owner and retest date.
- Report unresolved limitations; a clean static configuration check is not proof of protocol security.

**Safety:** No public-target testing, account takeover attempts, token interception, or production changes without explicit written authorisation.
