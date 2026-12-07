"""Automated Incident Correlation & RCA Summary Generator."""
from datetime import datetime, timezone


def correlate_incidents(events: list[dict]) -> dict:
    """Group related Kubernetes/SLO events into an actionable RCA summary."""
    critical = [e for e in events if e.get("severity") == "critical"]
    affected_services = sorted({e.get("service", "unknown") for e in events})
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_events": len(events),
        "critical_count": len(critical),
        "affected_services": affected_services,
        "recommended_action": "Trigger automated pod restart & verify HPA scaling" if critical else "Monitor error budget",
    }


if __name__ == "__main__":
    sample_events = [
        {"service": "payments-api", "severity": "critical", "signal": "HighErrorBudgetBurnRate"},
        {"service": "payments-api", "severity": "warning", "signal": "PodRestarted"},
    ]
    print(correlate_incidents(sample_events))
