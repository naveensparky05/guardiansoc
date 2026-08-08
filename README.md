# AegisOps AI — Autonomous Multi-Agent SOC Intelligence Platform

**AegisOps AI** is a production-grade, collaborative multi-agent cybersecurity platform engineered for modern enterprise Security Operations Centers (SOCs), Managed Security Service Providers (MSSPs), Cloud Platforms, Government Cyber Defence Centers, and Critical Infrastructure Operators.

Powered by a swarm of **9 specialized intelligent agents**, AegisOps AI autonomously ingests millions of security telemetry events, performs deep cross-correlation, extracts indicators of compromise (IOCs), disassembles malicious payloads, audits cloud IAM blast radiuses, executes risk-tiered SOAR playbooks, and continuously improves future investigations through persistent vector memory.

---

## 🏛️ System Architecture

```
                    ┌─────────────────────────────────────────────────────┐
                    │       ⚡ Autonomous Security Swarm Orchestrator     │
                    └──────────────────────────┬──────────────────────────┘
                                               │
         ┌─────────────────────────────────────┼─────────────────────────────────────┐
         │                                     │                                     │
┌────────▼────────┐                   ┌────────▼────────┐                   ┌────────▼────────┐
│ SOC Coordinator │                   │ Threat Intel    │                   │ Log Analysis    │
│ Agent           │                   │ Agent (CTI)     │                   │ Agent (SIEM)    │
└────────┬────────┘                   └────────┬────────┘                   └────────┬────────┘
         │                                     │                                     │
         ├─────────────────────────────────────┼─────────────────────────────────────┤
         │                                     │                                     │
┌────────▼────────┐                   ┌────────▼────────┐                   ┌────────▼────────┐
│ Malware Analysis│                   │ Cloud Security  │                   │ Incident Response│
│ Agent (Sandbox) │                   │ Agent (IAM/K8s) │                   │ Agent (SOAR)    │
└────────┬────────┘                   └────────┬────────┘                   └────────┬────────┘
         │                                     │                                     │
         ├─────────────────────────────────────┼─────────────────────────────────────┤
         │                                     │                                     │
┌────────▼────────┐                   ┌────────▼────────┐                   ┌────────▼────────┐
│ Compliance &    │                   │ Human Approval  │                   │ Continuous      │
│ Audit Agent     │                   │ Agent (HITL)    │                   │ Memory Agent    │
└─────────────────┘                   └─────────────────┘                   └─────────────────┘
```

---

## 🤖 Specialized Agent Swarm

1. **SOC Coordinator Agent (Triage & Orchestration / Commander)**
   - Formulates dynamic investigative plans and prioritizes alerts based on a multi-factor risk engine (0-100).
   - Manages state machine lifecycle: `NEW` ➔ `TRIAGING` ➔ `INVESTIGATING` ➔ `CONTAINING` ➔ `REMEDIATED` ➔ `CLOSED`.
2. **Threat Intelligence Agent (CTI & Adversary Specialist)**
   - Correlates IOCs with VirusTotal, AbuseIPDB, CISA Known Exploited Vulnerabilities (KEV), and AlienVault OTX.
   - Maps tactics, techniques, and sub-techniques to the **MITRE ATT&CK Matrix**; attributes threat actors (APT29, LockBit 3.0, Lazarus, Volt Typhoon).
3. **Log Analysis Agent (Telemetry & SIEM Deep-Diver)**
   - Reconstructs chronological timelines across EDR (CrowdStrike/Defender), AWS CloudTrail, Sysmon, and Zeek flows.
   - Auto-generates production **Splunk SPL**, **Elastic KQL**, and **Sigma detection rules**.
4. **Malware Analysis Agent (Static Forensics & Sandbox Detonator)**
   - Inspects PE headers, calculates Shannon section entropy, extracts suspicious API imports (`VirtualAllocEx`, `WriteProcessMemory`).
   - Simulates sandbox detonation and automatically compiles production **YARA detection rules**.
5. **Cloud Security Agent (AWS / Azure / Kubernetes Specialist)**
   - Audits CloudTrail API calls, discovers IAM privilege escalation paths (`AssumeRole`, `PassRole`), and checks public bucket misconfigurations.
   - Generates interactive cloud blast-radius dependency graphs.
6. **Incident Response Agent (SOAR & Containment Specialist)**
   - Executes automated playbooks (Host isolation, process tree termination, session token revocation, S3 ACL lockdown).
7. **Compliance & Audit Agent (Regulatory Governance Specialist)**
   - Evaluates incident telemetry against **NIST CSF 2.0**, **ISO/IEC 27001:2022**, **SOC 2 Type II**, and **EU NIS2 Directive (Article 23: 24h Early Warning)**.
   - Generates cryptographically verified Executive Reports sealed with a SHA256 checksum.
8. **Human Approval Agent (Safety Boundary & HITL Gatekeeper)**
   - Enforces risk tiers (Tier 1: Automated; Tier 2: Notify; Tier 3: Mandatory Human Authorization).
9. **Continuous Memory Agent (Vector Memory & Reinforcement Learning)**
   - Indexes completed investigations into vector memory for few-shot semantic retrieval.
   - Ingests analyst feedback (1-5 stars, false-positive labeling) to continuously reinforce future reasoning.

---

## 🚀 Quickstart & Running Locally

### 1. Requirements
- Python 3.10+
- `fastapi`, `uvicorn`, `pydantic`, `python-multipart`

### 2. Launch the Platform
```powershell
python run.py
```
Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser to access the full Cyber Operations Center.
Interactive OpenAPI documentation is available at **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**.

---

## 🎯 Pre-Configured Attack Scenarios

- **Scenario 1:** *APT29 Golden SAML & Cloud S3 Exfiltration* (Cloud & Identity)
- **Scenario 2:** *LockBit 3.0 Ransomware & Shadow Copy Sabotage* (Malware & Endpoint)
- **Scenario 3:** *Kubernetes Ingress RCE & Monero Miner Spawning* (Container & Cloud)
- **Scenario 4:** *Executive Spearphishing & BEC OAuth Token Hijack* (Email & Identity)
- **Scenario 5:** *Volt Typhoon Living-off-the-Land Edge Gateway Intrusion* (Critical Infrastructure)
- **Custom Alert Injector:** Inject custom IP addresses, file hashes, and telemetry payloads directly into the swarm!
