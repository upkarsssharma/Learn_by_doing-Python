from flask import Flask, jsonify, request

app = Flask(__name__)
USERS = [{"id": 1, "name": "Asha", "email": "asha@example.in"}]


@app.get("/users")
def list_users():
    return jsonify(USERS), 200


@app.post("/users")
def create_user():
    body = request.get_json(silent=True) or {}
    if not body.get("name") or not body.get("email"):
        return jsonify({"error": "name & email required"}), 400
    user = {
        "id": len(USERS) + 1,
        "name": body["name"].strip(),
        "email": body["email"].strip(),
    }
    USERS.append(user)
    return jsonify(user), 201


if __name__ == "__main__":
    c = app.test_client()
    r_bad = c.post("/users", json={"name": "Only"})
    print("POST bad :", r_bad.status_code, r_bad.get_json())
    r_ok = c.post(
        "/users", json={"name": "Ravi", "email": "ravi@example.in"}
    )
    print("POST ok  :", r_ok.status_code, r_ok.get_json())
    print("GET all  :", len(c.get("/users").get_json()), "users")
