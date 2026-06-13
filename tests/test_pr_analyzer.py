# Copilot: Create pytest test for /analyze-pr endpoint using TestClient and a sample blueprint.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

sample_blueprint = {
    "blueprint_id": "bp-001",
    "tests": [
        {"id":"T1","title":"Valid OTP flow","type":"UT","priority":"high"},
        {"id":"T2","title":"OTP expiry","type":"IT","priority":"high"}
    ]
}

def test_analyze_pr_flags_missing_ut():
    pr_payload = {
        "pr_title": "Add OTP send logic",
        "pr_description": "Implements OTP send but not expiry handling",
        "diff": "diff --git a/auth.py b/auth.py\n+def send_otp():\n+    pass\n",
        "blueprint": sample_blueprint
    }
    resp = client.post("/api/analyze-pr", json=pr_payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "risk_score" in data
    assert isinstance(data["missing_ut_tests"], list)
    assert isinstance(data["missing_it_tests"], list)
