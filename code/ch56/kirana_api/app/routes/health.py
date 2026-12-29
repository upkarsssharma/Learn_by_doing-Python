from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def ping():
    return jsonify(ok=True, testing=bool(current_app.config.get("TESTING")))
