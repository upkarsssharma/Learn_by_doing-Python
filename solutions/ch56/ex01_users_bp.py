from flask import Blueprint, Flask, jsonify

users_bp = Blueprint("users", __name__, url_prefix="/api/users")


@users_bp.get("/count")
def count():
    return jsonify({"count": 5})


app = Flask(__name__)
app.register_blueprint(users_bp)

if __name__ == "__main__":
    print(app.test_client().get("/api/users/count").get_json())
