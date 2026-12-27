a = [10, 20]
b = [30, 40]
print("Concat:", a + b)
print("Repeat:", a * 2)
print("20 in a?:", 20 in a)

# Aliasing trap vs real copy
orig = [1, 2, 3]
safe_copy = orig.copy()
safe_copy.append(99)
print("orig:", orig, "| safe_copy:", safe_copy)
