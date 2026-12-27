txn = ("TXN101", "Asha", 2500.0, "UPI")
txn_id, customer, amount, mode = txn  # unpacking

print("ID      :", txn_id)
print("Customer:", customer)
print("Slice   :", txn[1:3])
print("Single  :", type(("only",)).__name__)
print("Not tup :", type(("only")).__name__)
