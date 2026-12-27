from functools import reduce

nums = [1, 2, 3, 4, 5, 6]
evens = filter(lambda x: x % 2 == 0, nums)
product = reduce(lambda a, b: a * b, evens)
print("Even product:", product)
