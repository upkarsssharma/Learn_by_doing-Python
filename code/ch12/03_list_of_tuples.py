txns = [
    ("TXN101", "Asha", 1200),
    ("TXN102", "Ravi", 850),
    ("TXN103", "Neha", 2100),
]
total = 0
for tid, name, amt in txns:
    print(f"{tid} | {name:<5} | Rs {amt:,}")
    total += amt
print(f"Total: Rs {total:,}")
