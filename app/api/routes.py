from flask import jsonify

from . import api_bp
from app.data.repository import get_groups, get_route, get_routes


@api_bp.route("/groups/")
def list_groups():
    """
    Список всех групп маршрутов.
    ---
    tags:
      - Groups
    responses:
      200:
        description: Массив групп маршрутов
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              title:
                type: string
                example: "Ухта — Шудаяг"
              description:
                type: string
                example: "Маршруты в сторону Шудаяга"
              img:
                type: string
                example: "dir_1.jpg"
    """
    groups = get_groups()
    result = [
        {
            "id": gid,
            "title": g["title"],
            "description": g["description"],
            "img": g["img"],
        }
        for gid, g in groups.items()
    ]
    return jsonify(result)


@api_bp.route("/groups/<int:group_id>/routes/")
def list_group_routes(group_id):
    """
    Маршруты внутри группы.
    ---
    tags:
      - Groups
    parameters:
      - name: group_id
        in: path
        type: integer
        required: true
        description: ID группы
        example: 1
    responses:
      200:
        description: Список маршрутов в группе
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 11
              title:
                type: string
                example: "Маршрут 1"
              description:
                type: string
              length:
                type: string
                example: "12 км"
              level:
                type: integer
                example: 2
              img:
                type: string
                example: "route_11_1.jpg"
      404:
        description: Группа не найдена
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Group not found"
    """
    groups = get_groups()
    if group_id not in groups:
        return jsonify({"error": "Group not found"}), 404
    routes = get_routes(group_id)
    result = [
        {
            "id": rid,
            "title": r["title"],
            "description": r["description"],
            "length": r["length"],
            "level": r["level"],
            "img": r["img"],
        }
        for rid, r in routes.items()
    ]
    return jsonify(result)


@api_bp.route("/routes/<int:route_id>/")
def get_single_route(route_id):
    """
    Детали маршрута.
    ---
    tags:
      - Routes
    parameters:
      - name: route_id
        in: path
        type: integer
        required: true
        description: ID маршрута
        example: 11
    responses:
      200:
        description: Полные данные маршрута
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 11
            title:
              type: string
              example: "Ухта — Шудаяг (короткий)"
            description:
              type: string
            length:
              type: string
              example: "12 км"
            level:
              type: integer
              example: 2
            coverage:
              type: string
              example: "Асфальт / грунт"
            age:
              type: string
              example: "0+"
            img:
              type: string
            map:
              type: string
              description: "HTML-код карты Яндекс"
            content:
              type: object
              description: "Шаги маршрута: { step_order: { img_file_name, caption } }"
      404:
        description: Маршрут не найден
        schema:
          type: object
          properties:
            error:
              type: string
              example: "Route not found"
    """
    try:
        route = get_route(route_id)
    except KeyError:
        return jsonify({"error": "Route not found"}), 404
    return jsonify({"id": route_id, **route})
