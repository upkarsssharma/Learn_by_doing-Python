from pathlib import Path
import tempfile
import joblib
import numpy as np
from flask import Flask, jsonify, request
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

MODEL_PATH = Path(tempfile.gettempdir()) / "loan_demo_model.joblib"
if not MODEL_PATH.exists():
    X = np.array([
        [22000, 580], [28000, 610], [35000, 690], [42000, 720],
        [55000, 760], [70000, 800], [18000, 550], [60000, 740],
    ])
    y = np.array([0, 0, 1, 1, 1, 1, 0, 1])
    pipe = Pipeline([
        ("s", StandardScaler()), ("c", LogisticRegression())
    ]).fit(X, y)
    joblib.dump(pipe, MODEL_PATH)

MODEL = joblib.load(MODEL_PATH)
app = Flask(__name__)


@app.post("/predict")
def predict():
    d = request.get_json(silent=True) or {}
    if "salary" not in d or "cibil" not in d:
        return jsonify({"error": "salary & cibil required"}), 400
    feat = np.array([[float(d["salary"]), float(d["cibil"])]])
    prob = float(MODEL.predict_proba(feat)[0, 1])
    res = {"approved": prob >= 0.5, "prob": round(prob, 3)}
    return jsonify(res)


if __name__ == "__main__":
    c = app.test_client()
    r1 = c.post("/predict", json={"salary": 62000, "cibil": 770})
    r2 = c.post("/predict", json={"salary": 20000, "cibil": 560})
    print("High:", r1.status_code, r1.get_json())
    print("Low :", r2.status_code, r2.get_json())
