import pytest

from app import create_app

MOCK_GROUPS = {
    1: {
        "title": "Город",
        "description": "Городские маршруты",
        "info_text": [],
        "img": "dir_1.jpg",
        "edited": 0,
        "routes_id": [11],
    }
}

MOCK_LEVELS = {
    1: {"name": "1", "description": "Лёгкий"},
    2: {"name": "2", "description": "Средний"},
}

MOCK_INFO_BLOCK = {
    "index": {"title": "Веломаршруты", "info_text": ["Добро пожаловать!"]},
    "about": {"title": "О сайте", "info_text": ["Сайт о маршрутах"]},
}

MOCK_ROUTE = {
    "title": "Тестовый маршрут",
    "description": "Описание",
    "info_text": [],
    "img": "route_11_1.jpg",
    "text": "Текст маршрута",
    "coverage": "Асфальт",
    "length": "10 км",
    "level": 1,
    "age": "12+",
    "map": "",
    "content": {},
}


def _raise_key_error(route_id):
    raise KeyError(route_id)


@pytest.fixture()
def app():
    return create_app("testing")


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture(autouse=True)
def mock_repository(monkeypatch):
    monkeypatch.setattr("app.web.views.get_groups", lambda: MOCK_GROUPS)
    monkeypatch.setattr("app.web.views.get_levels", lambda: MOCK_LEVELS)
    monkeypatch.setattr("app.web.views.get_info_block", lambda: MOCK_INFO_BLOCK)
    monkeypatch.setattr(
        "app.web.views.get_route",
        lambda rid: MOCK_ROUTE if rid == 11 else _raise_key_error(rid),
    )
    monkeypatch.setattr("app.web.views.get_routes", lambda grp_id: {11: MOCK_ROUTE})
    _rnd = [[11, "route_11_1.jpg"], [11, "route_11_2.jpg"], [11, "route_11_3.jpg"],
            [11, "route_11_4.jpg"], [11, "route_11_5.jpg"], [11, "route_11_6.jpg"]]
    monkeypatch.setattr("app.web.views.get_random_6_img", lambda: _rnd)
    monkeypatch.setattr("app.api.routes.get_groups", lambda: MOCK_GROUPS)
    monkeypatch.setattr(
        "app.api.routes.get_route",
        lambda rid: MOCK_ROUTE if rid == 11 else _raise_key_error(rid),
    )
    monkeypatch.setattr("app.api.routes.get_routes", lambda grp_id: {11: MOCK_ROUTE})
