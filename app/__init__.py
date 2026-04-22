import os

from flasgger import Swagger
from flask import Flask

from .config import config_by_name
from .extensions import init_db

_SWAGGER_TEMPLATE = {
    "info": {
        "title": "velRoute API",
        "description": (
            "REST API для приложения с велосипедными маршрутами Ухты. "
            "Возвращает группы маршрутов и детали отдельных маршрутов."
        ),
        "version": "1.0.0",
        "contact": {"email": "denicko05@gmail.com"},
    },
    "basePath": "/api/v1",
    "schemes": ["http", "https"],
    "tags": [
        {"name": "Groups", "description": "Группы маршрутов"},
        {"name": "Routes", "description": "Отдельные маршруты"},
    ],
}

_SWAGGER_CONFIG = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/api/v1/apispec.json",
            "rule_filter": lambda rule: rule.startswith("/api/v1"),
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/api/v1/docs/",
}


def create_app(config_name: str | None = None) -> Flask:
    if config_name is None:
        config_name = os.getenv("APP_CONFIG", "default")

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(config_by_name[config_name])

    init_db(app)

    from .web import web_bp
    from .api import api_bp

    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix="/api/v1")

    # Templates call url_for("index_view") etc. with bare names (no blueprint prefix).
    # Add URL rules under bare endpoint names so url_for() can build the URLs.
    _bare = {
        "index_view": "/",
        "group_view": "/<int:group_id>",
        "velo_route": "/route/<int:id>",
        "about_view": "/about",
        "robots_view": "/robots.txt",
    }
    for name, rule in _bare.items():
        fn = app.view_functions[f"web.{name}"]
        app.add_url_rule(rule, endpoint=name, view_func=fn)

    Swagger(app, template=_SWAGGER_TEMPLATE, config=_SWAGGER_CONFIG)

    @app.context_processor
    def inject_os():
        return dict(os=os)

    return app
