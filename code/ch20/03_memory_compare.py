import sys

big_list = [x * x for x in range(10_000)]
big_gen = (x * x for x in range(10_000))

print("List bytes:", sys.getsizeof(big_list))
print("Gen  bytes:", sys.getsizeof(big_gen))
