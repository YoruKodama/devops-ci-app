from app.app import app


def test_version():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.json["version"] == "1.1.0-eliseev"


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_missing_route():
    assert app.test_client().get("/missing").status_code == 404
