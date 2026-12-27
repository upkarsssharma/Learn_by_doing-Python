def factorial(n: int) -> int:
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)

def nested_sum(data) -> int:
    total = 0
    for item in data:
        if isinstance(item, list):
            total += nested_sum(item)
        else:
            total += item
    return total

print("5! =", factorial(5))
print("Nested sum:", nested_sum([10, [20, 30], [5, [15]]]))
