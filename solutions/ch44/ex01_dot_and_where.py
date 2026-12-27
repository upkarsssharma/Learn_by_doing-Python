import numpy as np

prices = np.array([100, 250, 80, 400])
final = np.where(prices >= 200, prices * 0.9, prices)
print("Final:", final.tolist())
print("Dot total (qty 1..4):", float(np.dot(final, [1, 2, 1, 1])))
