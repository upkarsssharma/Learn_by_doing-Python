import numpy as np

rng = np.random.default_rng(42)
vals = rng.integers(10, 100, size=6)
labels = np.where(vals >= 50, "High", "Low")
print("vals  :", vals.tolist())
print("labels:", labels.tolist())

# Solve 2x + y = 5, x + 3y = 10
A = np.array([[2.0, 1.0], [1.0, 3.0]])
y = np.array([5.0, 10.0])
sol = np.linalg.solve(A, y)
print("Solve [x, y]:", np.round(sol, 2).tolist())

# NaN-safe stats
arr = np.array([12.0, np.nan, 18.0, 30.0])
print("nanmean:", float(np.nanmean(arr)))
