from flask import Flask, jsonify, request

app = Flask(__name__)
TASKS = []


@app.post("/tasks")
def add_task():
    d = request.get_json(silent=True) or {}
    title = (d.get("title") or "").strip()
    if not title:
        return jsonify({"error": "title required"}), 400
    TASKS.append(title)
    return jsonify({"count": len(TASKS), "title": title}), 201


if __name__ == "__main__":
    r = app.test_client().post("/tasks", json={"title": "Code"})
    print(r.status_code, r.get_json())
