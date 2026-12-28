from flask import Flask
from flask_restx import Api, Resource, fields

app = Flask(__name__)
api = Api(app, title="Validation Demo")
order_m = api.model("Order", {
    "item": fields.String(required=True),
    "qty": fields.Integer(required=True, min=1),
})


@api.route("/orders")
class Orders(Resource):
    @api.expect(order_m, validate=True)
    def post(self):
        return {"accepted": True, **api.payload}, 201


if __name__ == "__main__":
    c = app.test_client()
    bad = c.post("/orders", json={"item": "Tea"}).status_code
    print("Bad qty:", bad)
    ok = c.post("/orders", json={"item": "Tea", "qty": 2})
    print("Good   :", ok.status_code, ok.get_json())
