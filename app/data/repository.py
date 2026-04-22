from __future__ import annotations

import random

from app.extensions import get_session
from models import InfoBlock as InfoBlockModel
from models import Level, Route, RouteGroup

_cache: dict = {}


def _ensure_cache() -> None:
    if _cache:
        return
    with get_session() as s:
        _cache["groups"] = {
            g.id: {
                "title": g.title,
                "description": g.description or "",
                "info_text": g.info_text or [],
                "img": g.img or "",
                "edited": g.edited or 0,
                "routes_id": g.routes_id or [],
            }
            for g in s.query(RouteGroup).order_by(RouteGroup.id).all()
        }
        _cache["levels"] = {
            lv.id: {"name": lv.name, "description": lv.description or ""}
            for lv in s.query(Level).order_by(Level.id).all()
        }
        _cache["info_block"] = {
            ib.key: {"title": ib.title, "info_text": ib.info_text or []}
            for ib in s.query(InfoBlockModel).all()
        }


def get_groups() -> dict:
    _ensure_cache()
    return _cache["groups"]


def get_levels() -> dict:
    _ensure_cache()
    return _cache["levels"]


def get_info_block() -> dict:
    _ensure_cache()
    return _cache["info_block"]


def _route_to_dict(route: Route) -> dict:
    content = {}
    for step in route.content_steps:
        d = {"img_file_name": step.img_file_name or "", "caption": step.caption or ""}
        if step.alt:
            d["alt"] = step.alt
        content[step.step_order] = d
    return {
        "title": route.title,
        "description": route.description or "",
        "info_text": route.info_text or [],
        "img": route.img or "",
        "text": route.text or "",
        "coverage": route.coverage or "",
        "length": route.length or "",
        "level": route.level,
        "age": route.age or "",
        "map": route.map_embed or "",
        "content": content,
    }


def get_route(route_id: int) -> dict:
    with get_session() as s:
        route = s.query(Route).filter(Route.id == route_id).first()
        if route is None:
            raise KeyError(route_id)
        return _route_to_dict(route)


def get_routes(grp_id: int) -> dict:
    groups = get_groups()
    return {rid: get_route(rid) for rid in groups[grp_id]["routes_id"]}


def get_random_6_img() -> list:
    with get_session() as s:
        all_routes = s.query(Route).all()
        sampled = random.sample(all_routes, min(6, len(all_routes)))
        img_list = []
        for route in sampled:
            options = [c for c in route.content_steps if c.img_file_name]
            if not options:
                continue
            step = random.choice(options)
            img_list.append([route.id, step.img_file_name])
        return img_list
