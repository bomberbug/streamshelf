def test_register_returns_token(client):
    resp = client.post(
        "/api/auth/register",
        json={"email": "new@example.com", "password": "supersecret1"},
    )
    assert resp.status_code == 201
    assert "access_token" in resp.json()


def test_duplicate_registration_rejected(client):
    payload = {"email": "dupe@example.com", "password": "supersecret1"}
    assert client.post("/api/auth/register", json=payload).status_code == 201
    assert client.post("/api/auth/register", json=payload).status_code == 409


def test_short_password_rejected(client):
    resp = client.post(
        "/api/auth/register", json={"email": "a@example.com", "password": "short"}
    )
    assert resp.status_code == 422


def test_login_success_and_failure(client):
    client.post(
        "/api/auth/register",
        json={"email": "login@example.com", "password": "supersecret1"},
    )
    good = client.post(
        "/api/auth/login",
        json={"email": "login@example.com", "password": "supersecret1"},
    )
    assert good.status_code == 200
    bad = client.post(
        "/api/auth/login",
        json={"email": "login@example.com", "password": "wrongpassword"},
    )
    assert bad.status_code == 401
