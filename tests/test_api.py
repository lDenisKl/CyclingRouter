import json


def test_list_groups_returns_200(client):
    r = client.get("/api/v1/groups/")
    assert r.status_code == 200


def test_list_groups_structure(client):
    r = client.get("/api/v1/groups/")
    data = json.loads(r.data)
    assert isinstance(data, list)
    assert data[0]["id"] == 1
    assert data[0]["title"] == "Город"


def test_list_group_routes_returns_200(client):
    r = client.get("/api/v1/groups/1/routes/")
    assert r.status_code == 200
    data = json.loads(r.data)
    assert isinstance(data, list)
    assert data[0]["id"] == 11


def test_list_group_routes_404(client):
    r = client.get("/api/v1/groups/999/routes/")
    assert r.status_code == 404


def test_get_route_returns_200(client):
    r = client.get("/api/v1/routes/11/")
    assert r.status_code == 200
    data = json.loads(r.data)
    assert data["title"] == "Тестовый маршрут"
    assert data["id"] == 11


def test_get_route_404(client):
    r = client.get("/api/v1/routes/9999/")
    assert r.status_code == 404


def test_api_content_type_is_json(client):
    r = client.get("/api/v1/groups/")
    assert "application/json" in r.content_type
