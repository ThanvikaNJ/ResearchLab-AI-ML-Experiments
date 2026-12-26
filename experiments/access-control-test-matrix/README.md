# Offline Access Control Test Matrix Auditor

A beginner-friendly VAPT helper that reviews **manually recorded** authorization test cases from a CSV and highlights cases where access was expected to be denied but was granted.

## Scope and authorization
This tool is offline. It does not send HTTP requests, enumerate accounts, guess identifiers, or interact with any application. Populate the CSV only from a local intentionally vulnerable lab or an assessment for which you have explicit written authorization. Use synthetic identifiers in published examples.

## Features
- Validates a simple CSV schema.
- Flags unexpected access grants as **High** priority for human review.
- Separately flags expected allows that were denied as a policy-review item.
- Prints a JSON report and can save it to a file.
- Includes synthetic horizontal/vertical access-control cases and unit tests.

## Requirements and run
Python 3.9+; no third-party dependencies.

```bash
python3 audit_matrix.py sample_cases.csv
python3 audit_matrix.py sample_cases.csv --output report.json
python3 -m unittest -v
```

## Input format
Required columns: `principal,resource,action,expected,actual`. Decisions must be `allow` or `deny`. The expected decision must come from the approved test plan, not from the tool.

## Example interpretation
The sample includes Alice reading Bob's synthetic record: expected `deny`, actual `allow`. The tool reports `unexpected_access_granted` with High review priority. This is a test observation, not proof of exploitability or a CVSS score. Confirm reproducibility, impact, and scope before assigning final severity.

## VAPT workflow
1. Record written authorization, scope, test accounts, roles, and permitted actions.
2. Define expected decisions from the application's access-control policy.
3. Perform tests manually in the approved lab; do not alter or access real user data.
4. Sanitize identifiers and record expected/actual outcomes.
5. Run this auditor, validate each flagged case, and capture minimal evidence.
6. Recommend server-side object- and function-level authorization checks.
7. Add a regression test for the denied action and retest after remediation.

## Limitations
The program trusts the manually entered outcomes and expected policy. It does not assess application behavior, authenticate, detect every IDOR/BOLA issue, calculate CVSS, or replace expert review. A mismatch can also be caused by an incorrect test expectation.

## Ethics and safety
Never use this tool to test public or third-party systems without explicit written permission. Use local labs, synthetic fixtures, least-privilege test accounts, and sanitized evidence. Stop if testing exposes data outside the approved scope.
