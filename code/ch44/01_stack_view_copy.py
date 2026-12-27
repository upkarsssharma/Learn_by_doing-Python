import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("vstack shape:", np.vstack([a, b]).shape)
print("hstack:", np.hstack([a, b]).tolist())

base = np.array([10, 20, 30, 40])
view = base[:2]          # shares memory!
copy = base[:2].copy()   # safe independent copy
view[0] = 99
print("base after view edit:", base.tolist())
print("copy untouched      :", copy.tolist())
