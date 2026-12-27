from functools import reduce

prices = [120, 450, 80, 300, 50]

# lambda + filter + map + reduce
big = list(filter(lambda p: p >= 100, prices))
with_gst = list(map(lambda p: round(p * 1.18, 2), big))
total = reduce(lambda a, b: a + b, with_gst)

print("Big (>=100):", big)
print("With GST   :", with_gst)
print("Grand total:", round(total, 2))
