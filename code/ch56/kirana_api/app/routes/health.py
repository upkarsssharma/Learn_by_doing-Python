from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def ping():
    is_test = bool(current_app.config.get("TESTING"))
    return jsonify(ok=True, testing=is_test)
