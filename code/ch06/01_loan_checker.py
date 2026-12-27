salary = int(input("Monthly salary (Rs): "))
cibil = int(input("CIBIL score (300-900): "))
existing_emi = int(input("Current EMI (Rs): "))

if salary >= 30000 and cibil >= 700:
    if existing_emi <= salary * 0.4:
        print("Result: Loan Approved")
    else:
        print("Result: Hold - EMI limit cross")
elif salary >= 20000 and cibil >= 650:
    print("Result: Manual Review")
else:
    print("Result: Not Eligible")
