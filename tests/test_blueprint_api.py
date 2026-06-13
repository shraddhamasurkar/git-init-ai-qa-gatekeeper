# Copilot: Create pytest test for /generate-blueprint endpoint using TestClient.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_blueprint_returns_ut_and_it():
    payload = {
        "title": "Password reset via email OTP",
        "description": "User requests password reset and receives OTP via email",
        "acceptance_criteria": "OTP expires in 10 minutes; invalid OTP rejected"
    }
    resp = client.post("/api/generate-blueprint", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "tests" in data
    types = {t["type"] for t in data["tests"]}
    assert "UT" in types
    assert "IT" in types
