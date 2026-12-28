# File Upload Policy Audit Lab

An offline, beginner-friendly VAPT helper that reviews **synthetic upload-policy records** for common insecure file-upload controls. It does not upload, execute, open, or transmit files and makes no network connections.

## Scope and authorization
Use only the included synthetic JSON fixtures or policy records from an application you are explicitly authorized to assess. This is a configuration-review aid, not a penetration test and not proof that an application is exploitable.

## Checks
- Path-like filenames and missing filenames (UPLOAD-001)
- Executable/server-side script extensions allowed (UPLOAD-002)
- Declared vs detected MIME mismatch (UPLOAD-003)
- Missing/invalid size limit and oversized sample (UPLOAD-004/005)
- Public execution of uploaded content (UPLOAD-006)
- Storage outside web root not confirmed (UPLOAD-007)

## Run
Requires Python 3.9+; standard library only.

```bash
python3 audit_upload_policy.py sample_upload_policies.json
python3 -m unittest -v
```

The tool prints JSON findings. Severity is a triage hint: Critical means public execution is explicitly represented in the supplied record; High and Medium require validation against the actual architecture and business impact.

## Example output (illustrative)
A record for `shell.php` with public execution enabled is expected to produce UPLOAD-002 and UPLOAD-006. The path-like sample should produce UPLOAD-001. Exact output is generated from the fixture when you run the command.

## VAPT workflow
1. Define application, endpoint, environment, permitted test accounts, and written authorization.
2. Review server-side extension allowlists, MIME/content signature validation, size limits, generated storage names, storage location, malware scanning, and retrieval headers.
3. Capture sanitized configuration evidence; do not upload active payloads to production.
4. Rate likelihood and impact in context; confirm whether uploaded content can be executed or accessed by unauthorized users before assigning a final severity.
5. Remediate with allowlisted types, content inspection, generated names, strict size limits, storage outside web root, non-executable storage, and authorization checks.
6. Retest with harmless synthetic files and verify rejected cases remain rejected.

## Limitations
MIME metadata can be spoofed; this tool does not inspect file bytes, test server behavior, validate malware scanning, or establish exploitability. A clean result is not a security guarantee.

## Ethics and safety
Never test systems without explicit authorization. Use harmless fixtures and isolated labs. Do not deploy web shells, malware, or active exploit files. Sanitize evidence and remove test artifacts after authorized testing.
