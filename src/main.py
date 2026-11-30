import json

def calculate_risk(metrics: dict) -> float:
    """Calculate risk based on test execution metrics."""
    return metrics['failures'] / metrics['total']

def summarize_risk(risk: float) -> str:
    """Summarize risk level."""
    if risk < 0.05:
        return "Low"
    elif risk < 0.2:
        return "Medium"
    else:
        return "High"

def format_summary(summary: str, risk: float) -> dict:
    """Format summary for stakeholders."""
    return {
        "summary": summary,
        "risk_level": risk
    }

def demo() -> dict:
    """Run demo with sample data."""
    metrics = {
        "failures": 2,
        "total": 100
    }
    risk = calculate_risk(metrics)
    summary = summarize_risk(risk)
    return format_summary(summary, risk)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
