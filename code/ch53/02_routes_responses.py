from flask import Flask, jsonify, make_response

app = Flask(__name__)


@app.route("/items/<name>")
def item_info(name: str):
    data = {"item": name.title(), "currency": "INR"}
    resp = make_response(jsonify(data), 200)
    resp.headers["X-Course"] = "LearnByDoing"
    return resp


@app.errorhandler(404)
def not_found(_err):
    return jsonify({"error": "Route not found"}), 404


if __name__ == "__main__":
    c = app.test_client()
    r1 = c.get("/items/masala-chai")
    print("200 JSON  :", r1.status_code, r1.get_json())
    print("Header    :", r1.headers.get("X-Course"))
    r2 = c.get("/unknown")
    print("404 JSON  :", r2.status_code, r2.get_json())
