from werkzeug.security import (
    check_password_hash,
    generate_password_hash,
)

stored = generate_password_hash("chai@123")
print("DB me save :", stored[:30] + "...")
print("Sahi pwd   :", check_password_hash(stored, "chai@123"))
print("Galat pwd  :", check_password_hash(stored, "chai@124"))
is_new = generate_password_hash("chai@123") != stored
print("Same pwd, naya hash:", is_new)
