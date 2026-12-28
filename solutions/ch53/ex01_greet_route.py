from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/greet/<city>")
def greet(city: str):
    return jsonify({"msg": f"Namaste {city.title()}!"})


if __name__ == "__main__":
    r = app.test_client().get("/greet/gwalior")
    print(r.status_code, r.get_json())
