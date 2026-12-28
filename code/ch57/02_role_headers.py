from flask import Flask, jsonify, request

app = Flask(__name__)
ROLES = {"tok-admin": "admin", "tok-read": "viewer"}


@app.after_request
def sec_headers(resp):
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["X-Frame-Options"] = "DENY"
    return resp


@app.delete("/admin/reset")
def admin_reset():
    auth = request.headers.get("Authorization", "")
    tok = auth.removeprefix("Bearer ")
    role = ROLES.get(tok.strip())
    if not role:
        return jsonify({"error": "Auth required"}), 401
    if role != "admin":
        return jsonify({"error": "Forbidden (admin only)"}), 403
    return jsonify({"status": "reset ok"}), 200


if __name__ == "__main__":
    c = app.test_client()
    print("Viewer:", c.delete("/admin/reset",
          headers={"Authorization": "Bearer tok-read"}).status_code)
    print("Admin :", c.delete("/admin/reset",
          headers={"Authorization": "Bearer tok-admin"
          }).status_code)
