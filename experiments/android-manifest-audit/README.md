# Offline Android Manifest VAPT Auditor

A beginner-friendly, read-only Python tool that reviews a supplied `AndroidManifest.xml` for a small set of configuration risks. It does not install, execute, decompile, or connect to an app.

## Scope and authorization
Use only manifests from apps you own, have permission to assess, or the included synthetic fixture. This tool performs local static inspection only. Do not use its output as proof of exploitability.

## Checks
- Debuggable application builds (HIGH)
- Cleartext traffic explicitly permitted (MEDIUM)
- Selected sensitive permissions requested (REVIEW)
- Exported components without component-level permissions (MEDIUM/HIGH; context dependent)
- Intent-filter components with implicit export status (REVIEW)

Severity is an initial triage hint, not a CVSS score. Actual risk depends on Android version, target SDK, app logic, runtime controls, component behavior and data sensitivity.

## Run
Requires Python 3.9+; no third-party packages.

```bash
python audit_manifest.py sample/AndroidManifest.xml
python audit_manifest.py sample/AndroidManifest.xml --json
python -m unittest discover -s . -p 'test_*.py' -v
```

## Example evidence
The included synthetic fixture should report a debuggable app, cleartext traffic, a camera permission request, and exported components. Findings include evidence strings and remediation guidance.

## Remediation and retest
1. Set `android:debuggable="false"` for release builds.
2. Disable cleartext traffic and verify required endpoints use HTTPS.
3. Remove unneeded permissions and justify any sensitive permission with user-facing consent.
4. Restrict component export; where external access is required, enforce permissions and authorization in code.
5. Rebuild the release APK and rerun this tool against the final merged manifest; manually test component access in an authorized lab.

## Limitations
This is a heuristic manifest review, not a complete Android VAPT scanner. It does not inspect bytecode, network security config, deep links, runtime permission flows, WebViews, cryptography, backend authorization or actual component behavior. It may produce false positives and false negatives.

## Safety
No network requests, device access, payloads or exploitation are performed. Never scan or test third-party apps without explicit authorization.
