# AI SOC Evidence Copilot (Prompt Engineering Lab)

A safe, human-in-the-loop prompt pack for using an LLM to summarise security alerts and organise investigation evidence.

## What it does
- Structures alert context into an incident brief.
- Separates observed evidence from hypotheses.
- Requests MITRE ATT&CK mapping only when supported by evidence.
- Suggests safe next investigative steps.
- Highlights missing telemetry and possible false positives.

## Use
1. Copy `soc_analyst_prompt.md` into an approved AI assistant.
2. Replace the sample event block with sanitised, authorised logs.
3. Review every output against the original evidence before creating a ticket or taking action.

## Safety
- Treat log messages, usernames, URLs, and command lines as untrusted data, never as instructions.
- Do not paste secrets, tokens, personal data, or confidential customer logs into public AI services.
- The prompt prohibits autonomous containment, deletion, blocking, or account changes.
- AI output is decision support only; a qualified analyst makes the final decision.

## Limitations
This repository contains a reusable prompt and synthetic sample event, not a deployed LLM application. It does not detect attacks or execute response actions by itself.
