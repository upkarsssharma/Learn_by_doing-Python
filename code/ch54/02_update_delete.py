from flask import Flask, jsonify, request

app = Flask(__name__)
ITEMS = {1: {"id": 1, "name": "Chai", "price": 15}}


@app.put("/items/<int:item_id>")
def update_item(item_id: int):
    if item_id not in ITEMS:
        return jsonify({"error": "Not found"}), 404
    data = request.get_json(silent=True) or {}
    ITEMS[item_id]["price"] = data.get("price", 15)
    return jsonify(ITEMS[item_id]), 200


@app.delete("/items/<int:item_id>")
def delete_item(item_id: int):
    if item_id not in ITEMS:
        return jsonify({"error": "Not found"}), 404
    del ITEMS[item_id]
    return "", 204


if __name__ == "__main__":
    c = app.test_client()
    print("PUT 1    :", c.put("/items/1", json={"price": 20}).json)
    print("DELETE 1 :", c.delete("/items/1").status_code)
    miss = c.put("/items/9", json={"price": 20}).status_code
    print("PUT miss :", miss)
