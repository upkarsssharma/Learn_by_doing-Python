from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/add")
    def add():
        try:
            a = float(request.args["a"])
            b = float(request.args["b"])
        except (KeyError, ValueError):
            return jsonify({"error": "valid a & b needed"}), 400
        return jsonify({"sum": a + b}), 200

    return app


def test_add_ok():
    c = create_app().test_client()
    r = c.get("/add?a=12&b=8")
    assert r.status_code == 200 and r.get_json() == {"sum": 20.0}


def test_add_bad():
    c = create_app().test_client()
    assert c.get("/add?a=hi&b=8").status_code == 400


if __name__ == "__main__":
    test_add_ok(); test_add_bad()
    print("All Flask pytest checks passed!")
