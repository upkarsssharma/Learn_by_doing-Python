def make_multiplier(k: int):
    def multiply(x: int) -> int:
        return x * k
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(7), triple(7))
