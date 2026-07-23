def test_watchlist_requires_auth(client):
    assert client.get("/api/watchlist").status_code == 401
    assert client.post("/api/watchlist/1").status_code == 401


def test_add_list_remove_flow(client, auth_headers):
    add = client.post("/api/watchlist/1", headers=auth_headers)
    assert add.status_code == 201
    assert add.json()["title"]["id"] == 1

    listed = client.get("/api/watchlist", headers=auth_headers)
    assert [item["title"]["id"] for item in listed.json()] == [1]

    removed = client.delete("/api/watchlist/1", headers=auth_headers)
    assert removed.status_code == 204
    assert client.get("/api/watchlist", headers=auth_headers).json() == []


def test_duplicate_add_rejected(client, auth_headers):
    assert client.post("/api/watchlist/1", headers=auth_headers).status_code == 201
    assert client.post("/api/watchlist/1", headers=auth_headers).status_code == 409


def test_add_missing_title_404(client, auth_headers):
    assert client.post("/api/watchlist/999", headers=auth_headers).status_code == 404


def test_watchlists_are_per_user(client, auth_headers):
    client.post("/api/watchlist/1", headers=auth_headers)

    other = client.post(
        "/api/auth/register",
        json={"email": "second@example.com", "password": "supersecret1"},
    ).json()["access_token"]
    other_headers = {"Authorization": f"Bearer {other}"}

    assert client.get("/api/watchlist", headers=other_headers).json() == []
    # Removing a title you never added is a 404, not someone else's delete.
    assert client.delete("/api/watchlist/1", headers=other_headers).status_code == 404
