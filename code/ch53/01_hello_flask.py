from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "Namaste! Learn by Doing Flask API is live."


@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "chai-api"})


if __name__ == "__main__":
    client = app.test_client()
    print("GET /       ->", client.get("/").get_data(as_text=True))
    print("GET /health ->", client.get("/health").get_json())
