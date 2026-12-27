# Compound assignment & clean precedence
wallet = 1000
wallet += 500
wallet -= 220
print("Wallet balance: Rs", wallet)

# Precedence check: bracket clarifies intent
print("Without brackets:", 100 + 20 * 2)
print("With brackets   :", (100 + 20) * 2)
