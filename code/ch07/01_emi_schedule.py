balance = 12000
monthly_pay = 4000

print("Month | Paid   | Balance")
print("-" * 26)
for month in range(1, 4):
    balance -= monthly_pay
    print(f"  {month}   | {monthly_pay:,}  | {balance:,}")
