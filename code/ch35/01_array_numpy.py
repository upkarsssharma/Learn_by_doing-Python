from array import array
import numpy as np

py_arr = array("i", [10, 20, 30, 40])
py_arr.append(50)
print("Python array:", py_arr.tolist())
print("Slice [1:3] :", py_arr[1:3].tolist())

np_arr = np.array([100, 200, 300, 400])
with_gst = np_arr * 1.18            # vectorized! no loop!
print("NumPy + GST :", with_gst.tolist())
print("Mean / Max  :", np_arr.mean(), "/", np_arr.max())
