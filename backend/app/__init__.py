"""Flask application factory for the AI proctoring backend."""
from __future__ import annotations

from flask import Flask
from flask_cors import CORS

from .api.routes import api_bp
from .db import init_db, remove_session
from .services.seed import ensure_seed_data


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_prefixed_env()
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    init_db(app)
    ensure_seed_data()
    app.teardown_appcontext(remove_session)

    app.register_blueprint(api_bp, url_prefix="/api")

    @app.get("/healthz")
    def healthcheck():
        return {"status": "ok"}

    return app
