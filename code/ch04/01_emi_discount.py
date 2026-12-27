mrp = 2000
discount_pct = 15
final_price = mrp - (mrp * discount_pct / 100)
print("Discounted Price: Rs", final_price)

principal = 100_000
annual_rate = 12
months = 12
r = annual_rate / (12 * 100)
emi = principal * r * ((1 + r) ** months)
emi = emi / (((1 + r) ** months) - 1)
print(f"Monthly EMI     : Rs {emi:,.2f}")
