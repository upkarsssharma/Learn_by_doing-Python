import numpy as np

scores = np.array([42, 78, 91, 55, 84, 67, 95])
high = scores[scores >= 80]
print("High (>=80):", high.tolist())

# Fancy indexing by positions
picked = scores[[0, 2, 6]]
print("Picked [0,2,6]:", picked.tolist())
print("Count passed (>=60):", int((scores >= 60).sum()))
