from app import app


def test_home_endpoint():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()
    assert data["application"] == "DevOps Portfolio Platform"
    assert data["status"] == "running"
    assert data["version"] == "1.0.0"


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_metrics_endpoint():
    client = app.test_client()
    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"python_info" in response.data


def test_error_endpoint():
    client = app.test_client()
    response = client.get("/test_error")

    assert response.status_code == 500
    assert response.get_json() == {
        "message": "Intentional test error",
        "status": "error"
    }
