from flask import Flask
from flask_restx import Api, Resource

app = Flask(__name__)
api = Api(app, title="Ping Docs")


@api.route("/ping")
class Ping(Resource):
    def get(self):
        return {"pong": True}


if __name__ == "__main__":
    spec = app.test_client().get("/swagger.json").get_json()
    print("Paths:", list(spec["paths"].keys()))
