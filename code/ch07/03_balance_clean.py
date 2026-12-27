balance = 10000
emi = 3500
month = 1

while balance > 0:
    paid = min(emi, balance)
    balance -= paid
    print(f"Month {month}: Paid {paid:,}, Left {balance:,}")
    month += 1
