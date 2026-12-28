from flask import Flask, jsonify
from flask_caching import Cache

app = Flask(__name__)
cache = Cache(app, config={"CACHE_TYPE": "SimpleCache"})
N = 0


@app.get("/stats")
@cache.cached(timeout=60)
def stats():
    global N
    N += 1
    return jsonify({"n": N})


if __name__ == "__main__":
    c = app.test_client()
    print("1:", c.get("/stats").get_json())
    with app.app_context():
        cache.clear()
    print("2 (after clear):", c.get("/stats").get_json())
