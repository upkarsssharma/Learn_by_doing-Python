from flask import Blueprint, abort, jsonify

orders_bp = Blueprint("orders", __name__, url_prefix="/api/orders")
ORDERS = {
    101: {"id": 101, "total": 250},
    102: {"id": 102, "total": 560},
}


@orders_bp.get("/")
def list_orders():
    return jsonify(list(ORDERS.values()))


@orders_bp.get("/<int:oid>")
def get_order(oid: int):
    if oid not in ORDERS:
        abort(404)
    return jsonify(ORDERS[oid])
