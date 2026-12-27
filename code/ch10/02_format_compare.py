name = "Ravi"
balance = 14250.5

# Purana tarika (.format)
print("Dear {}, balance: Rs {:,.2f}".format(name, balance))

# Naya, saaf tarika (f-string)
print(f"Dear {name}, balance: Rs {balance:,.2f}")
print(f"Upper: {name.upper()} | Len: {len(name)}")
