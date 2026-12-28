from pathlib import Path
import tempfile
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Tiny illustrative EDA + synthetic loan approval demo
X = np.array([
    [22000, 580], [28000, 610], [35000, 690], [42000, 720],
    [55000, 760], [70000, 800], [18000, 550], [60000, 740],
])
y = np.array([0, 0, 1, 1, 1, 1, 0, 1])

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression()),
])
pipe.fit(X, y)

out = Path(tempfile.gettempdir()) / "loan_demo_model.joblib"
joblib.dump(pipe, out)
print("EDA mean salary:", int(X[:, 0].mean()))
print("Train accuracy :", round(float(pipe.score(X, y)), 2))
print("Saved model    :", out.name)
