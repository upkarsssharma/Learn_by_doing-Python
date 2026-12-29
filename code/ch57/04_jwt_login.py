import datetime as dt
import os

import jwt
from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
SECRET = os.environ.get("JWT_SECRET", "dev-secret-change-me-32-bytes-long!")
USERS = {"asha": {"pwd": generate_password_hash("chai@123"), "role": "admin"}}


@app.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    user = USERS.get(body.get("username", ""))
    if not user or not check_password_hash(user["pwd"], body.get("password", "")):
        return jsonify(error="invalid credentials"), 401
    exp = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=30)
    token = jwt.encode(
        {"sub": body["username"], "role": user["role"], "exp": exp},
        SECRET,
        algorithm="HS256",
    )
    return jsonify(access_token=token)


@app.get("/me")
def me():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    try:
        claims = jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return jsonify(error="token expired"), 401
    except jwt.InvalidTokenError:
        return jsonify(error="invalid token"), 401
    return jsonify(user=claims["sub"], role=claims["role"])


if __name__ == "__main__":
    c = app.test_client()
    bad = c.post("/login", json={"username": "asha", "password": "x"})
    print("Bad login :", bad.status_code)
    tok = c.post(
        "/login", json={"username": "asha", "password": "chai@123"}
    ).get_json()["access_token"]
    print("Token     :", tok[:20] + "...")
    print(
        "/me       :",
        c.get("/me", headers={"Authorization": f"Bearer {tok}"}).get_json(),
    )
    print(
        "Tampered  :",
        c.get("/me", headers={"Authorization": f"Bearer {tok}x"}).get_json(),
    )
