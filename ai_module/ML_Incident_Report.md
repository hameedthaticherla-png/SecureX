# SecureX ML Incident Analysis

Generated: 2026-11-28 17:33:20.842878

Alerts processed: 2

## Alert 1
- timestamp: 2026-11-26T23:03:02.656
- agent.name: amith-ubuntu
- rule.id: 100002
- rule.level: 10
- rule.description: Possible SSH brute-force attack: 5 failed login attempts from the same source IP within 60 seconds.
- ml_prediction: suspicious
- confidence: 71.73%

## Alert 2
- timestamp: 2026-11-26T23:02:38.691
- agent.name: amith-ubuntu
- rule.id: 100002
- rule.level: 10
- rule.description: Possible SSH brute-force attack: 5 failed login attempts from the same source IP within 60 seconds.
- ml_prediction: suspicious
- confidence: 71.73%

## Limitations
- Batch processing of exported Wazuh alerts; not live streaming.
- Proof-of-concept classifier trained on a small synthetic dataset.
- Model confidence is not a verified probability of compromise.
- Failed SSH attempts do not establish a successful breach.
