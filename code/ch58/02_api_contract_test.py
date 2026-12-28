from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/v1/status")
def status():
    return jsonify({"version": "1.0", "healthy": True}), 200


if __name__ == "__main__":
    r = app.test_client().get("/v1/status")
    body = r.get_json()
    assert r.status_code == 200
    assert r.is_json
    assert {"version", "healthy"}.issubset(body.keys())
    print("Contract verified:", body)
