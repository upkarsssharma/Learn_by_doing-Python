from functools import wraps
import hmac
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
# Always read secrets from env vars — never hardcode real keys!
EXPECTED_KEY = os.environ.get("APP_API_KEY", "demo-key-change-me")


def require_api_key(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        sent = request.headers.get("X-API-Key", "")
        if not hmac.compare_digest(sent, EXPECTED_KEY):
            return jsonify({"error": "Unauthorized"}), 401
        return fn(*args, **kwargs)
    return wrapper


@app.get("/secret-report")
@require_api_key
def secret_report():
    return jsonify({"revenue_inr": 125000})


if __name__ == "__main__":
    c = app.test_client()
    r1 = c.get("/secret-report")
    print("No key  :", r1.status_code, r1.get_json())
    hdr = {"X-API-Key": EXPECTED_KEY}
    r2 = c.get("/secret-report", headers=hdr)
    print("Good key:", r2.status_code, r2.get_json())
