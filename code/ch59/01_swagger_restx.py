from flask import Flask
from flask_restx import Api, Resource, fields

app = Flask(__name__)
api = Api(
    app, version="1.0", title="Kirana Demo API",
    description="Auto-generated Swagger UI docs",
)
ns = api.namespace("products", description="Product ops")
prod_model = api.model("Product", {
    "name": fields.String(required=True),
    "price": fields.Float(required=True),
})
STORE = [{"name": "Chai", "price": 15.0}]


@ns.route("/")
class ProductList(Resource):
    def get(self):
        return STORE, 200

    @ns.expect(prod_model, validate=True)
    def post(self):
        STORE.append(api.payload)
        return api.payload, 201


if __name__ == "__main__":
    c = app.test_client()
    spec = c.get("/swagger.json").get_json()
    print("OpenAPI title:", spec["info"]["title"])
    print("Paths        :", list(spec["paths"].keys()))
    print("GET products :", c.get("/products/").get_json())
