import os
from pathlib import Path
from fastapi.testclient import TestClient

# Use an isolated SQLite database for tests.
os.environ["DATABASE_URL"] = "sqlite:///./test_isp_manager.db"

from app.main import app
client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_create_and_list_subscriber():
    payload = {
        "full_name": "Cliente de prueba",
        "address": "Barrio Centro, domicilio 01",
        "plan_name": "Plan 20 Mbps",
        "monthly_price": 5900,
        "service_status": "active"
    }
    created = client.post("/api/v1/subscribers", json=payload)
    assert created.status_code == 201
    assert created.json()["full_name"] == payload["full_name"]
    listed = client.get("/api/v1/subscribers")
    assert listed.status_code == 200
    assert any(item["full_name"] == payload["full_name"] for item in listed.json())
