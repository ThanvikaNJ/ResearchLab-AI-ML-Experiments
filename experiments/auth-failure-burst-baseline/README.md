# Authentication Failure Burst Baseline

A small, explainable defensive baseline that ranks synthetic authentication sessions for analyst review. It uses simple weighted signals rather than a trained model so beginners can inspect every decision.

## Signals
- Failed logins in a ten-minute window
- Number of distinct accounts targeted
- Whether a successful login followed failures
- Whether the source country is new for the account

The score is a triage heuristic, not a probability or proof of compromise.

## Run

From the repository root:

```bash
python experiments/auth-failure-burst-baseline/score_sessions.py
python -m unittest discover -s experiments/auth-failure-burst-baseline -p 'test_*.py' -v
```

The script reads the included synthetic CSV and prints each session's score and review recommendation. It uses only the Python standard library (Python 3.10+).

## Example

A session with 12 failed attempts, 4 distinct accounts, a later success, and a new country receives a higher review score than a session with one failed attempt and no other signals.

## Data and limitations
- `data/sample_auth_sessions.csv` contains invented records and documentation-only TEST-NET IP addresses.
- The scoring weights are illustrative and are not calibrated on real incident data.
- NAT, VPNs, shared devices, travel, clock skew, and identity-provider retries can cause false positives.
- Do not use the score for automatic account lockouts, employee monitoring decisions, or attribution.

## Ethical use
Use only logs you are authorised to analyse. Minimise and redact personal data, preserve event context, and require a human analyst to validate evidence before escalation or response.
