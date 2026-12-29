from flask import Flask

from .config import CONFIGS
from .errors import register_errors
from .routes.health import health_bp
from .routes.orders import orders_bp


def create_app(env: str = "dev") -> Flask:
    app = Flask(__name__)
    app.config.from_object(CONFIGS[env])
    app.register_blueprint(health_bp)
    app.register_blueprint(orders_bp)
    register_errors(app)
    return app
