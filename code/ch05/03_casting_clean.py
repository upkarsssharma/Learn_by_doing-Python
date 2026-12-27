raw = input("Amount daliye: ").strip()
if raw.isdigit():
    amt = int(raw)
    print(f"Valid amount: Rs {amt:,}")
else:
    print("Ye valid number nahi hai:", raw)
