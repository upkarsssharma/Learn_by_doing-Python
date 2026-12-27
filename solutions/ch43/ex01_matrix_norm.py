import numpy as np

mat = np.array([[10, 20], [30, 40], [50, 60]])
col_mean = mat.mean(axis=0)
centered = mat - col_mean
print("Column means:", col_mean.tolist())
print("Centered:\n", centered)
