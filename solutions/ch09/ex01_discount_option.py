bill = float(input("Bill (Rs): "))
pct = float(input("Discount (%): "))
saved = bill * pct / 100
print(f"Bachat: Rs {saved:,.2f} | Final: Rs {bill - saved:,.2f}")
