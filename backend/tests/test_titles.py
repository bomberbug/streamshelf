def test_list_all_titles(client):
    resp = client.get("/api/titles")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 4
    assert len(body["items"]) == 4


def test_search_matches_name_and_description(client):
    resp = client.get("/api/titles", params={"search": "space"})
    body = resp.json()
    names = {item["name"] for item in body["items"]}
    # "Alpha Station" matches via description, "Delta Space Docs" via name.
    assert names == {"Alpha Station", "Delta Space Docs"}


def test_filter_by_genre_and_type(client):
    resp = client.get("/api/titles", params={"genre": "Sci-Fi", "type": "movie"})
    body = resp.json()
    assert body["total"] == 1
    assert body["items"][0]["name"] == "Alpha Station"


def test_filter_by_year_range(client):
    resp = client.get("/api/titles", params={"year_from": 2020})
    assert {i["name"] for i in resp.json()["items"]} == {
        "Beta Comedy Hour",
        "Delta Space Docs",
    }


def test_sorting_by_rating_desc_default(client):
    resp = client.get("/api/titles")
    ratings = [i["rating"] for i in resp.json()["items"]]
    assert ratings == sorted(ratings, reverse=True)


def test_pagination(client):
    resp = client.get("/api/titles", params={"page": 2, "page_size": 3})
    body = resp.json()
    assert body["total"] == 4
    assert len(body["items"]) == 1
    assert body["page"] == 2


def test_invalid_sort_rejected(client):
    resp = client.get("/api/titles", params={"sort": "bogus"})
    assert resp.status_code == 422


def test_title_detail_and_404(client):
    ok = client.get("/api/titles/1")
    assert ok.status_code == 200
    missing = client.get("/api/titles/999")
    assert missing.status_code == 404


def test_genres_endpoint(client):
    resp = client.get("/api/titles/genres")
    assert resp.status_code == 200
    assert set(resp.json()) == {"Sci-Fi", "Comedy", "Thriller"}
