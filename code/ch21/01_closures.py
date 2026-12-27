def make_tax_fn(rate: float):
    def apply_tax(amount: float) -> float:
        return amount + (amount * rate / 100)
    return apply_tax

gst_5 = make_tax_fn(5)
gst_18 = make_tax_fn(18)

print("1000 @ 5% :", gst_5(1000))
print("1000 @ 18%:", gst_18(1000))
