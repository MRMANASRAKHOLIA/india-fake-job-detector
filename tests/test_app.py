"""API tests for the fake job scam detector."""

from fastapi.testclient import TestClient

from app import app, clean, risk_label

client = TestClient(app)


def test_clean_lowercases_and_strips_urls():
    assert clean("  Apply at HTTPS://EXAMPLE.COM/JOB Now ") == "apply at  now"


def test_risk_label_bands():
    assert risk_label(0.9) == "High"
    assert risk_label(0.5) == "Medium"
    assert risk_label(0.1) == "Low"


def test_home_serves_ui():
    response = client.get("/")
    assert response.status_code == 200
    assert "Scam Detector" in response.text


def test_predict_returns_scoring_shape():
    response = client.post("/predict", json={"message": "Pay registration fee via UPI today"})
    assert response.status_code == 200
    body = response.json()
    assert body["risk_level"] in {"High", "Medium", "Low"}
    assert 0.0 <= body["scam_probability"] <= 1.0
    assert isinstance(body["reasons"], list)


def test_predict_rejects_empty_message():
    response = client.post("/predict", json={"message": "   "})
    assert response.status_code == 400
