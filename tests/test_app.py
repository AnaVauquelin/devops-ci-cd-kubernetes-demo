from app.app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_ready():
    client = app.test_client()
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ready"}


def test_status():
    client = app.test_client()
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    data = response.get_json()
    assert data["service"] == "flask-api"
