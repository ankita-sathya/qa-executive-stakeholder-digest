import pytest
from src.main import calculate_risk, summarize_risk, format_summary, demo

def test_calculate_risk():
    metrics = {"failures": 2, "total": 100}
    assert calculate_risk(metrics) == pytest.approx(0.02)

def test_summarize_risk():
    risk = 0.02
    assert summarize_risk(risk) == "Low"

def test_format_summary():
    summary = "Low"
    risk = 0.02
    assert format_summary(summary, risk) == {"summary": "Low", "risk_level": 0.02}

def test_demo():
    result = demo()
    assert result == {"summary": "Low", "risk_level": 0.02}
