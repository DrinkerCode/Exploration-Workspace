from flask import Flask

from .config import Config
from .extensions import cors, db
from .routes import register_routes


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    cors.init_app(
        app,
        resources={r"/api/*": {"origins": ["http://127.0.0.1:5173", "http://localhost:5173"]}},
    )

    register_routes(app)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app

