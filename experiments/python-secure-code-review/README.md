# Offline Python Secure-Code Review Lab

A small static-analysis learning tool that reviews Python source files for risky coding patterns. It uses Python's built-in AST parser and never executes the target code.

## Scope and safety
Use it on source code you own or are authorised to review. This is a lightweight educational checker, not a full SAST product and not proof that a finding is exploitable.

## Checks
- Dynamic code execution with `eval` or `exec`
- Subprocess calls that set `shell=True`
- Deserialisation with `pickle.load` or `pickle.loads`
- Weak hash constructors such as MD5 and SHA-1 (context-dependent)
- Hard-coded credential-like assignments (heuristic; value is never printed)

## Run
Requires Python 3.9+; no third-party dependencies.

```bash
python review.py sample/insecure_demo.py
python review.py sample/insecure_demo.py --json
python -m unittest discover -s . -p 'test_*.py' -v
```

## Example output
The synthetic sample is expected to produce findings for dynamic execution, shell invocation, unsafe pickle deserialisation, weak hashing and a credential-like assignment. Output includes line number, rule ID, severity and remediation; it never prints suspected secret values.

## Remediation
- Replace dynamic evaluation with explicit parsing and allow-listed operations.
- Pass subprocess arguments as a list and keep `shell=False`.
- Avoid pickle for untrusted data; prefer a constrained data format such as JSON.
- Use modern password hashing for passwords and SHA-256 or stronger for integrity use cases.
- Load credentials from a secret manager or protected environment configuration.

## Limitations
AST pattern matching cannot understand all data flows, aliases, runtime values or application context. Findings require manual review; false positives and false negatives are possible.

## Ethical use
Local, read-only source inspection only. No network access, exploitation, credential extraction or automatic code modification.
