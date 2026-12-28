import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "env": os.environ.get("APP_ENV", "local"),
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    print("Ready for gunicorn -> PORT:", port)
    h = app.test_client().get("/health").json
    print("Health check       ->", h)
