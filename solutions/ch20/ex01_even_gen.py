def even_upto(n: int):
    for i in range(2, n + 1, 2):
        yield i

print(list(even_upto(10)))
