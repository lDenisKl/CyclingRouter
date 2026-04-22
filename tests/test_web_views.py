def test_index_returns_200(client):
    r = client.get("/")
    assert r.status_code == 200


def test_index_contains_group_title(client):
    r = client.get("/")
    assert "Город".encode() in r.data


def test_group_view_returns_200(client):
    r = client.get("/1")
    assert r.status_code == 200


def test_group_view_404_on_missing(client):
    r = client.get("/999")
    assert r.status_code == 404


def test_route_view_returns_200(client):
    r = client.get("/route/11")
    assert r.status_code == 200


def test_route_view_404_on_missing(client):
    r = client.get("/route/9999")
    assert r.status_code == 404


def test_about_returns_200(client):
    r = client.get("/about")
    assert r.status_code == 200


def test_robots_txt(client):
    r = client.get("/robots.txt")
    assert r.status_code == 200
    assert b"User-agent" in r.data


def test_404_page(client):
    r = client.get("/nonexistent-path")
    assert r.status_code == 404
