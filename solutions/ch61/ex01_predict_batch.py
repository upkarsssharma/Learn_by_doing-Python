import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([[20], [30], [50], [70]])
y = np.array([0, 0, 1, 1])
clf = LogisticRegression().fit(X, y)
print("Preds [25, 60]:", clf.predict([[25], [60]]).tolist())
