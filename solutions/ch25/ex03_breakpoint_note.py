# Real debugging mein niche wali line uncomment kijiye:
# breakpoint()
def total_with_tax(price: float, rate: float) -> float:
    tax = price * rate / 100
    return price + tax

print("Result:", total_with_tax(200, 18))
