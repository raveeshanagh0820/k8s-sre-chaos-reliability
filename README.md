# Kubernetes SRE, Reliability & Chaos Engineering

[![SRE](https://img.shields.io/badge/SRE-SLI%20%2F%20SLO%20%2F%20Error%20Budget-FF6B6B?style=for-the-badge&logo=prometheus&logoColor=white)](https://github.com/raveeshanagh0820/k8s-sre-chaos-reliability)
[![Chaos Engineering](https://img.shields.io/badge/Chaos-LitmusChaos-5C4EE5?style=for-the-badge&logo=kubernetes&logoColor=white)](https://github.com/raveeshanagh0820/k8s-sre-chaos-reliability)
[![Observability](https://img.shields.io/badge/Observability-Prometheus%20%26%20Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://github.com/raveeshanagh0820/k8s-sre-chaos-reliability)

> Enterprise SLI/SLO/SLA framework, error-budget tracking, Kubernetes failure simulation using LitmusChaos, Prometheus/Grafana alerting rules, automated self-healing, and RCA correlation.

---

## Architecture Overview

```mermaid
flowchart TD
    APP["AKS Microservices"] --> PROM["Prometheus Metrics & Recording Rules"]
    PROM --> SLO["SLO & Error Budget Engine (99.95%)"]
    SLO --> GRAF["Grafana Reliability Dashboards"]
    SLO --> ALERT["Alertmanager / Incident Webhook"]
    CHAOS["LitmusChaos Experiments"] --> APP
    ALERT --> RCA["Automated RCA Correlator"]
    RCA --> HEAL["Self-Healing & MTTR Reporting"]
```

---

## Repository Structure

```text
k8s-sre-chaos-reliability/
├── .gitignore
├── README.md
├── chaos/
│   └── litmus-pod-delete.yaml
├── monitoring/
│   └── prometheus-slo-rules.yaml
├── scripts/
│   └── rca_correlator.py
└── slo/
    └── service-slo-config.yaml
```

---

## Quick Start

```bash
# 1. Apply Prometheus SLO recording & burn-rate alert rules
kubectl apply -f monitoring/prometheus-slo-rules.yaml

# 2. Run controlled LitmusChaos pod-delete experiment
kubectl apply -f chaos/litmus-pod-delete.yaml

# 3. Run automated RCA correlation on incident events
python scripts/rca_correlator.py
```
