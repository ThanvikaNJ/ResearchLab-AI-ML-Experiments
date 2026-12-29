# SQL Injection Defense Lab (SQLite)

A beginner-friendly, defensive VAPT exercise demonstrating how parameterized SQL queries prevent user input from changing query structure.

## Scope and authorization
Runs only against an in-memory SQLite database populated with synthetic product names. It makes no network connections and does not test any external application. Use the techniques only in software you own or are explicitly authorized to assess.

## What it demonstrates
- Unsafe pattern to recognize during code review: building SQL by concatenating user input.
- Safer pattern: placeholders with bound parameters.
- Regression tests using ordinary and injection-like strings.
- Clear limitation: parameterization prevents SQL syntax injection at this query boundary; it does not replace authorization, validation, least privilege, or secure error handling.

## Run
Requires Python 3.9+ and the standard library.

```bash
python3 secure_search.py
python3 -m unittest -v
```

## Example
Enter `Laptop` to find the synthetic Laptop record. Enter `' OR 1=1 --` and it is treated as a literal search term; it does not return every row.

## VAPT methodology
1. Obtain written scope and identify the specific application, endpoint, test account, and permitted test window.
2. Review data-access code for SQL string concatenation and dynamic query construction.
3. In an isolated local lab, use harmless test strings and observe whether input changes query structure.
4. Record sanitized request, expected behavior, observed behavior, affected code path, and business impact.
5. Remediate with parameterized queries; allowlist identifiers such as column names when they cannot be bound as values.
6. Retest with normal, empty, boundary, and injection-like values; verify data isolation and expected errors.

## Severity guidance
A confirmed injection path that permits unauthorized data access or modification can be High or Critical depending on privileges, data sensitivity, and reachability. A suspicious code pattern alone is not proof of exploitability; validate safely and document uncertainty.

## Limitations
This small SQLite example is not a scanner, does not demonstrate every database dialect, and does not test stored procedures, ORM behavior, authorization logic, or production deployment configuration.

## Ethics and safety
Do not run payloads against public or third-party systems. Use only this local fixture or an explicitly authorized isolated lab. Do not access, modify, or exfiltrate real user data.
