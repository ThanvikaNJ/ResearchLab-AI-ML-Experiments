# Agentic AI Security Posture Assessor

A small, offline, defensive assessment tool for documenting security controls around an AI agent before deployment. It checks a JSON checklist and produces a transparent score plus remediation priorities.

## What it checks
- Least-privilege tool permissions
- Human approval for consequential actions
- Prompt-injection and untrusted-input handling
- Secret management
- Audit logging
- Network egress restrictions
- Dependency and model provenance review

## Run
```bash
python3 assessor.py sample_assessment.json
```

No external services or packages are required (Python 3.9+). The score is a learning aid, not a certification or proof that an agent is secure.

## Input
Use the keys shown in `sample_assessment.json`. Each control is a boolean. Missing or non-boolean values are treated as not implemented.

## Safe-use notes
Run only against assessment data you own. This tool does not probe systems, execute agent tools, or test live targets. Review findings with a qualified security practitioner.
