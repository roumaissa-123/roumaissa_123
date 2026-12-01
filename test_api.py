from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_normal_request():
    payload = {
        "response_time_ms": 145.0,
        "payload_size_bytes": 1900,
        "status_code": 200,
        "requests_per_minute": 18
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    assert response.json()["is_anomaly"] is False

def test_anomalous_request():
    # محاكاة طلب مشبوه: زمن استجابة طويل جداً ومعدل طلبات مرتفع
    payload = {
        "response_time_ms": 4500.0,
        "payload_size_bytes": 500000,
        "status_code": 500,
        "requests_per_minute": 600
    }
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    assert response.json()["is_anomaly"] is True
