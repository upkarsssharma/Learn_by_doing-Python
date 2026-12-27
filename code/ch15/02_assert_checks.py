def apply_discount(price, pct):
    assert price >= 0, "Price negative nahi ho sakta"
    assert 0 <= pct <= 100, "Discount 0 se 100 ke beech ho"
    return price - (price * pct / 100)

final = apply_discount(1000, 15)
assert final == 850.0, f"Expected 850.0, got {final}"
print("Discounted price:", final)
print("Saare assert checks pass!")
