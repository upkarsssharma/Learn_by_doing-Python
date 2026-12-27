phone = input("10-digit phone: ").strip()
masked = "*" * 6 + phone[-4:]
print("Masked:", masked)
