print("=== Bill & EMI Toolkit ===")

while True:
    print("\n1. Chai/Kirana Bill")
    print("2. Simple EMI Estimate")
    print("3. Friends Bill Split")
    print("4. Exit")
    choice = input("Option (1-4): ").strip()

    if choice == "1":
        raw = input("Amount (Rs): ").strip()
        if not raw.isdigit():
            print("Sirf positive number daliye.")
            continue
        amt = int(raw)
        gst = amt * 0.05
        print(f"Total with 5% GST: Rs {amt + gst:,.2f}")
    elif choice == "2":
        p = int(input("Loan amount (Rs): "))
        rate = float(input("Yearly rate (%): "))
        months = int(input("Months: "))
        r = rate / (12 * 100)
        emi = p * r * ((1 + r) ** months)
        emi = emi / (((1 + r) ** months) - 1)
        print(f"Monthly EMI: Rs {emi:,.2f}")
    elif choice == "3":
        bill = float(input("Total bill (Rs): "))
        people = int(input("Kitne log: "))
        if people <= 0:
            print("Kam se kam 1 person hona chahiye.")
            continue
        print(f"Per person: Rs {bill / people:,.2f}")
    elif choice == "4":
        print("Dhanyavaad! Milte hain Part II mein.")
        break
    else:
        print("Galat option. 1 se 4 chuniye.")
