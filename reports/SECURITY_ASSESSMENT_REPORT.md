# SecureX – Security Assessment Report

## 1. Project Overview
SecureX is an AI-assisted cybersecurity monitoring proof of concept built using Wazuh SIEM, an Ubuntu endpoint, network analysis tools, and a Python machine-learning classifier.

## 2. Objectives
- Centralize endpoint security monitoring using Wazuh.
- Detect suspicious authentication activity.
- Monitor file integrity changes.
- Analyze network traffic and exposed services.
- Investigate file indicators of compromise.
- Map observed activities to MITRE ATT&CK.
- Demonstrate machine-learning-assisted alert classification.

## 3. Environment
- SIEM: Wazuh
- Monitored endpoint: Ubuntu Server 26.04.1 LTS
- Security testing system: Kali Linux
- Network analysis: Wireshark
- Network scanning: Nmap
- Classifier: Python, scikit-learn, TF-IDF and Logistic Regression

## 4. Implemented Security Tests

### 4.1 Endpoint Monitoring
An Ubuntu endpoint was enrolled with the Wazuh manager. The agent appeared as active, and API access was verified.

### 4.2 File Integrity Monitoring
Wazuh FIM was configured to monitor the user's home directory in real time. File creation, modification and deletion activity was tested.

### 4.3 SSH Brute-Force Detection
Repeated failed SSH login attempts were generated from Kali Linux against the Ubuntu endpoint.

A custom Wazuh rule (100002) was configured to identify five failed attempts from the same source IP within 60 seconds. The rule generated level 10 alerts.

MITRE ATT&CK: T1110.001 – Password Guessing.

This test demonstrated detection of repeated failed authentication attempts. It did not demonstrate a successful compromise.

### 4.4 Network Service Discovery
Nmap was used to scan the Ubuntu endpoint.

Observed results:
- Host was up.
- TCP port 22 was open.
- SSH service was identified as OpenSSH 10.2p1.
- 999 other scanned TCP ports were closed.

MITRE ATT&CK: T1046 – Network Service Discovery.

### 4.5 Network Traffic Analysis
Wireshark was used on Kali Linux to inspect generated ICMP and TCP traffic, including SSH traffic.

A packet capture was saved as `SecureX_Network_Traffic.pcapng`.

### 4.6 EICAR Test-File Investigation
A harmless EICAR antivirus test file was created to validate file monitoring.

Wazuh FIM detected the file addition. Its SHA-256 hash was checked using VirusTotal, which reported 65 of 67 security vendors detecting it as an EICAR test file.

This was a controlled antivirus test-file exercise, not a real malware infection. Wazuh FIM detection does not imply antivirus blocking or quarantine.

### 4.7 Phishing-Content Simulation
A local text file containing mock phishing indicators and reserved `.invalid` domains was created. Wazuh FIM detected the file addition.

This validated file monitoring only; it did not test email gateway or live phishing detection.

## 5. Machine-Learning Component
A Python classifier was implemented using TF-IDF text features and Logistic Regression.

The model was trained on a small synthetic labelled dataset and manually tested with suspicious and benign alert descriptions.

A CSV-based integration script processes exported Wazuh alerts and records classifier predictions in `analysis_results.csv`.

The implementation is a proof of concept. It is not a production-validated model and does not provide live streaming integration with Wazuh.

## 6. Vulnerability and Configuration Assessment
Wazuh vulnerability inventory reported 383 inventory records associated with the Ubuntu agent.

One observed package was `linux-image-7.0.0-44-generic`, version `7.0.0-44.44`. Reported examples included:
- CVE-2026-99679 – High
- CVE-2026-99559 – Medium
- CVE-2026-99555 – Medium

These are examples from the reported inventory and should be validated against the relevant package advisories before remediation decisions.

Security Configuration Assessment was attempted using the available Ubuntu 22.04 CIS policy. The policy was not compatible with the Ubuntu 26.04.1 endpoint, and the scan produced no usable results. Therefore, no SCA compliance conclusion is claimed.

## 7. Key Findings
1. Wazuh successfully monitored the enrolled Ubuntu endpoint.
2. Real-time FIM detected tested file changes.
3. The custom SSH rule detected repeated failed login attempts.
4. Nmap identified the SSH service on the endpoint.
5. Wireshark captured generated network traffic.
6. FIM detected the harmless EICAR test-file creation.
7. The Python classifier demonstrated batch classification of exported alert descriptions.
8. Vulnerability inventory identified package-related findings requiring review.

## 8. Limitations
- The machine-learning dataset is small and synthetic.
- Alert ingestion uses CSV exports rather than live Wazuh streaming.
- Classifier predictions require validation using a larger, representative dataset.
- EICAR testing demonstrated FIM detection, not malware prevention or quarantine.
- The available SCA policy was not compatible with the endpoint OS version.
- The phishing simulation did not inspect real email traffic.
- Vulnerability inventory findings require independent validation before remediation.

## 9. Recommendations
- Expand the labelled alert dataset and evaluate precision, recall and F1-score.
- Implement secure automated alert ingestion from Wazuh.
- Deploy an OS-compatible SCA policy.
- Validate vulnerability findings against vendor advisories.
- Integrate endpoint protection and response controls where appropriate.
- Extend testing with additional controlled attack simulations.
- Preserve logs, packet captures and screenshots as assessment evidence.

## 10. Conclusion
SecureX demonstrates a working cybersecurity monitoring proof of concept combining Wazuh endpoint monitoring, file integrity detection, custom SSH brute-force alerting, network analysis, IOC investigation and machine-learning-assisted batch alert classification.

The tests demonstrate practical security monitoring and investigation workflows while identifying areas requiring further development before production deployment.
