from flask import Blueprint, Flask, jsonify

orders_bp = Blueprint("orders", __name__, url_prefix="/api/orders")
health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def ping():
    return jsonify({"ok": True})


@orders_bp.get("/")
def list_orders():
    return jsonify([{"id": 101, "total": 250}])


def create_app(cfg: dict | None = None) -> Flask:
    app = Flask(__name__)
    if cfg:
        app.config.update(cfg)
    app.register_blueprint(health_bp)
    app.register_blueprint(orders_bp)
    return app


if __name__ == "__main__":
    c = create_app({"TESTING": True}).test_client()
    print("Health:", c.get("/health").get_json())
    print("Orders:", c.get("/api/orders/").get_json())
