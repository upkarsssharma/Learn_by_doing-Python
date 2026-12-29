import datetime as dt
import os

import jwt
from flask import Flask, jsonify, request
from werkzeug.security import (
    check_password_hash,
    generate_password_hash,
)

app = Flask(__name__)
SECRET = os.environ.get(
    "JWT_SECRET", "dev-secret-change-me-32-bytes-long!"
)
USERS = {
    "asha": {
        "pwd": generate_password_hash("chai@123"),
        "role": "admin",
    }
}


@app.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    user = USERS.get(body.get("username", ""))
    pwd = body.get("password", "")
    if not user or not check_password_hash(user["pwd"], pwd):
        return jsonify(error="invalid credentials"), 401
    exp = dt.datetime.now(dt.timezone.utc) + dt.timedelta(
        minutes=30
    )
    payload = {
        "sub": body["username"],
        "role": user["role"],
        "exp": exp,
    }
    token = jwt.encode(payload, SECRET, algorithm="HS256")
    return jsonify(access_token=token)


@app.get("/me")
def me():
    hdr = request.headers.get("Authorization", "")
    token = hdr.removeprefix("Bearer ")
    try:
        claims = jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return jsonify(error="token expired"), 401
    except jwt.InvalidTokenError:
        return jsonify(error="invalid token"), 401
    return jsonify(user=claims["sub"], role=claims["role"])


if __name__ == "__main__":
    c = app.test_client()
    bad_data = {"username": "asha", "password": "x"}
    bad_code = c.post("/login", json=bad_data).status_code
    print("Bad login :", bad_code)
    ok_data = {"username": "asha", "password": "chai@123"}
    tok = c.post("/login", json=ok_data).get_json()["access_token"]
    print("Token     :", tok[:20] + "...")
    ok_hdr = {"Authorization": f"Bearer {tok}"}
    print("/me       :", c.get("/me", headers=ok_hdr).get_json())
    bad_hdr = {"Authorization": f"Bearer {tok}x"}
    print("Tampered  :", c.get("/me", headers=bad_hdr).get_json())
