"""Read-only educational Python source review using the standard-library AST."""
import argparse
import ast
import json
import re
from pathlib import Path

RULES = {
    "PY001": ("HIGH", "Dynamic code execution", "Avoid eval/exec; parse input with a constrained format and allow-listed operations."),
    "PY002": ("HIGH", "Subprocess shell=True", "Pass an argument list to subprocess and keep shell=False."),
    "PY003": ("HIGH", "Unsafe pickle deserialisation", "Never load pickle data from untrusted sources; use JSON or another constrained format."),
    "PY004": ("MEDIUM", "Weak hash algorithm", "Use SHA-256 or stronger for integrity; use a dedicated password-hashing algorithm for passwords."),
    "PY005": ("HIGH", "Possible hard-coded credential", "Move secrets to a secret manager or protected environment configuration."),
}
CREDENTIAL_NAME = re.compile(r"(password|passwd|secret|api[_-]?key|token)", re.I)


class Visitor(ast.NodeVisitor):
    def __init__(self):
        self.findings = []

    def add(self, rule, node):
        severity, title, fix = RULES[rule]
        self.findings.append({"rule_id": rule, "severity": severity, "title": title,
                              "line": getattr(node, "lineno", 1), "remediation": fix})

    def visit_Call(self, node):
        name = node.func.id if isinstance(node.func, ast.Name) else (
            node.func.attr if isinstance(node.func, ast.Attribute) else "")
        if name in {"eval", "exec"}:
            self.add("PY001", node)
        if name in {"load", "loads"} and isinstance(node.func, ast.Attribute) and node.func.value.id if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) else False:
            if node.func.value.id == "pickle":
                self.add("PY003", node)
        if name in {"md5", "sha1"}:
            self.add("PY004", node)
        if name in {"run", "Popen", "call"}:
            if any(k.arg == "shell" and isinstance(k.value, ast.Constant) and k.value.value is True for k in node.keywords):
                self.add("PY002", node)
        self.generic_visit(node)

    def visit_Assign(self, node):
        names = []
        for target in node.targets:
            if isinstance(target, ast.Name):
                names.append(target.id)
        if any(CREDENTIAL_NAME.search(n) for n in names) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) and node.value.value:
            self.add("PY005", node)
        self.generic_visit(node)

    def visit_AnnAssign(self, node):
        if isinstance(node.target, ast.Name) and CREDENTIAL_NAME.search(node.target.id):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str) and node.value.value:
                self.add("PY005", node)
        self.generic_visit(node)


def review(path):
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    visitor = Visitor()
    visitor.visit(tree)
    return sorted(visitor.findings, key=lambda f: (f["line"], f["rule_id"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Python source file to inspect")
    parser.add_argument("--json", action="store_true", help="Print JSON findings")
    args = parser.parse_args()
    try:
        findings = review(args.source)
    except (OSError, SyntaxError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        if not findings:
            print("No configured patterns found. This is not proof of security.")
        for f in findings:
            print(f'{f["severity"]} {f["rule_id"]} line {f["line"]}: {f["title"]}\n  Fix: {f["remediation"]}')


if __name__ == "__main__":
    main()
