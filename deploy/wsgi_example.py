"""Render / Gunicorn WSGI entry example (see Ch. 62 Deep Dive).

Start command:
    gunicorn wsgi_example:app --bind 0.0.0.0:$PORT
"""

import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok", env=os.environ.get("APP_ENV", "production"))
