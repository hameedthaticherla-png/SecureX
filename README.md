# SecureX – AI-Powered Cybersecurity Monitoring System

## Overview
SecureX is a cybersecurity monitoring proof of concept using Wazuh SIEM and a Python machine-learning alert classifier.

## Implemented Features
- Wazuh SIEM monitoring and Ubuntu agent integration.
- Real-time File Integrity Monitoring (FIM).
- SSH failed-login detection and custom brute-force rule 100002.
- Network traffic analysis using Wireshark.
- Network service discovery using Nmap.
- EICAR test-file hash and IOC investigation.
- MITRE ATT&CK mapping: T1110.001 and T1046.
- Python TF-IDF and Logistic Regression alert classifier.
- CSV-based Wazuh alert processing and ML analysis report.

## AI Integration
The classifier processes exported Wazuh alerts in batch mode. It is a proof of concept trained on a small synthetic dataset, not a production-validated model or live streaming integration.

## Project Outputs
See `ai_module/` for the classifier, integration script, Wazuh CSV, analysis results and ML incident report.

## Limitations
- Alert ingestion currently uses CSV exports.
- Model predictions require further validation with a larger labelled dataset.
- EICAR detection demonstrates FIM, not antivirus quarantine.
- SCA policy compatibility was limited by the available Ubuntu policy.

