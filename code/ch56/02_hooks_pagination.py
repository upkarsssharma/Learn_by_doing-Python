from flask import Flask, g, jsonify, request
import time

app = Flask(__name__)
DATA = [f"item-{i}" for i in range(1, 11)]


@app.before_request
def start_timer():
    g.t0 = time.perf_counter()


@app.after_request
def add_timing(resp):
    ms = (time.perf_counter() - g.t0) * 1000
    resp.headers["X-Elapsed-Ms"] = f"{ms:.2f}"
    return resp


@app.get("/items")
def paged_items():
    page = max(int(request.args.get("page", 1)), 1)
    size = min(max(int(request.args.get("size", 3)), 1), 20)
    start = (page - 1) * size
    chunk = DATA[start:start + size]
    return jsonify({"page": page, "items": chunk})


if __name__ == "__main__":
    r = app.test_client().get("/items?page=2&size=3")
    print("Page 2 :", r.get_json())
    print("Header :", r.headers.get("X-Elapsed-Ms"), "ms")
