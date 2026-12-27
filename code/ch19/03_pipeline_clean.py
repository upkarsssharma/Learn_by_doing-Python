prices = [120, 450, 80, 300, 50]
# Compare: comprehension + sum is often clearer in Python
big_gst = [round(p * 1.18, 2) for p in prices if p >= 100]
print("Clean total:", round(sum(big_gst), 2))
