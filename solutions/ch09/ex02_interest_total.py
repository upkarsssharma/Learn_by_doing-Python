emi = float(input("Monthly EMI (Rs): "))
months = int(input("Months: "))
principal = float(input("Loan amount (Rs): "))
total_paid = emi * months
print(f"Total paid    : Rs {total_paid:,.2f}")
print(f"Extra interest: Rs {total_paid - principal:,.2f}")
