from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/mul")
def mul():
    a = int(request.args.get("a", 0))
    b = int(request.args.get("b", 0))
    return jsonify({"product": a * b})


if __name__ == "__main__":
    r = app.test_client().get("/mul?a=6&b=7")
    assert r.get_json()["product"] == 42
    print("OK:", r.get_json())
