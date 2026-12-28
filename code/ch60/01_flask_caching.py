from flask import Flask, jsonify
from flask_caching import Cache

app = Flask(__name__)
cache = Cache(app, config={"CACHE_TYPE": "SimpleCache"})
CALLS = 0


@app.get("/report")
@cache.cached(timeout=60)
def heavy_report():
    global CALLS
    CALLS += 1
    return jsonify({"computed": True, "calls": CALLS})


if __name__ == "__main__":
    c = app.test_client()
    print("Hit 1:", c.get("/report").get_json())
    h2 = c.get("/report").get_json()
    print("Hit 2:", h2, "(from cache!)")
    print("Total compute calls:", CALLS)
