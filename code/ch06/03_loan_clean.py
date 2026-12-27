salary = int(input("Monthly salary (Rs): "))
cibil = int(input("CIBIL score: "))

if salary < 20000 or cibil < 650:
    print("Result: Not Eligible")
elif salary >= 30000 and cibil >= 700:
    print("Result: Approved")
else:
    print("Result: Manual Review")
