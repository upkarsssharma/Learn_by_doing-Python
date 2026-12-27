bill = float(input("Bill (Rs): "))
if bill >= 5000:
    disc = 20
elif bill >= 2000:
    disc = 10
elif bill >= 500:
    disc = 5
else:
    disc = 0
final_bill = bill - (bill * disc / 100)
print(f"Discount: {disc}% | Payable: Rs {final_bill:,.2f}")
