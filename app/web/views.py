from flask import abort, render_template

from . import web_bp
from app.data.repository import (
    get_groups,
    get_info_block,
    get_levels,
    get_random_6_img,
    get_route,
    get_routes,
)


@web_bp.route("/", endpoint="index_view")
@web_bp.route("/index", endpoint="index_view_alt")
def index_view():
    return render_template(
        "index.html",
        items=get_groups(),
        info_block=get_info_block()["index"],
        levels=get_levels(),
        rnd_img=get_random_6_img(),
    )


@web_bp.route("/<int:group_id>", endpoint="group_view")
def group_view(group_id):
    groups = get_groups()
    if group_id not in groups:
        abort(404)
    info_block = {
        "title": groups[group_id]["title"],
        "info_text": groups[group_id].get("info_text", []),
    }
    return render_template(
        "index.html",
        items=get_routes(group_id),
        info_block=info_block,
        route="route/",
        rnd_img=get_random_6_img(),
    )


@web_bp.route("/route/<int:id>", endpoint="velo_route")
def velo_route(id):
    try:
        item = get_route(id)
    except KeyError:
        abort(404)
    info_block = {
        "title": item["title"],
        "info_text": item.get("info_text", []),
    }
    return render_template(
        "route.html",
        items=item,
        info_block=info_block,
        rnd_img=get_random_6_img(),
    )


@web_bp.route("/about", endpoint="about_view")
def about_view():
    return render_template(
        "about.html",
        info_block=get_info_block()["about"],
        title="О сайте",
        rnd_img=get_random_6_img(),
    )


@web_bp.route("/robots.txt", endpoint="robots_view")
def robots_view():
    text = "# cyclingukhta.hopto.org\n\nUser-agent: *\nAllow: *"
    return text, 200, {"Content-Type": "text/plain; charset=utf-8"}


@web_bp.app_errorhandler(404)
def page_not_found(error):
    return render_template("page404.html", title="Страница не найдена"), 404
