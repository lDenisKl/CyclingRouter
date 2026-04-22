from unittest.mock import MagicMock

from app.data.repository import _route_to_dict


def _make_mock_route(**kwargs):
    route = MagicMock()
    route.title = kwargs.get("title", "Test")
    route.description = kwargs.get("description", "Desc")
    route.info_text = kwargs.get("info_text", [])
    route.img = kwargs.get("img", "test.jpg")
    route.text = kwargs.get("text", "Body")
    route.coverage = kwargs.get("coverage", "Асфальт")
    route.length = kwargs.get("length", "5 км")
    route.level = kwargs.get("level", 1)
    route.age = kwargs.get("age", "6+")
    route.map_embed = kwargs.get("map_embed", "<script>...</script>")
    route.content_steps = kwargs.get("content_steps", [])
    return route


def test_route_to_dict_uses_map_key_not_map_embed():
    """Templates expect route['map'], never route['map_embed'] — must not break."""
    route = _make_mock_route(map_embed="<script>test</script>")
    result = _route_to_dict(route)
    assert "map" in result
    assert "map_embed" not in result
    assert result["map"] == "<script>test</script>"


def test_route_to_dict_handles_none_fields():
    route = _make_mock_route(
        description=None, info_text=None, img=None,
        text=None, coverage=None, length=None, age=None, map_embed=None,
    )
    result = _route_to_dict(route)
    assert result["description"] == ""
    assert result["info_text"] == []
    assert result["map"] == ""
