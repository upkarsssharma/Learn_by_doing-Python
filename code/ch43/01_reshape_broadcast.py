import numpy as np

# 12 sales values -> 3 stores x 4 weeks
sales = np.arange(100, 1300, 100).reshape(3, 4)
print("Shape:", sales.shape)
print("Store totals (axis=1):", sales.sum(axis=1))
print("Weekly totals (axis=0):", sales.sum(axis=0))

# Broadcasting: har store par alag bonus add kijiye
bonus = np.array([[50], [100], [150]])
print("With bonus row-0:", (sales + bonus)[0].tolist())
