from flask import Flask, jsonify, request

api = Flask(__name__)
ORDERS = [{"id": 1, "city": "Gwalior"}, {"id": 2, "city": "Delhi"}]


@api.get("/orders")
def orders():
    if request.headers.get("Authorization") != "Bearer t0k":
        return jsonify(error="token missing"), 401
    city = request.args.get("city")
    return jsonify([o for o in ORDERS if not city or o["city"] == city])


@api.post("/orders")
def create():
    body = request.get_json(silent=True) or {}
    if "item" not in body:
        return jsonify(error="item required"), 422
    return jsonify(id=3, **body), 201


if __name__ == "__main__":
    c = api.test_client()
    print(c.get("/orders").status_code, c.get("/orders").get_json())
    auth = {"Authorization": "Bearer t0k"}
    print(c.get("/orders?city=Delhi", headers=auth).get_json())
    print(c.post("/orders", json={"item": "Chai", "qty": 2}).status_code)
    print(c.post("/orders", json={}).get_json())
