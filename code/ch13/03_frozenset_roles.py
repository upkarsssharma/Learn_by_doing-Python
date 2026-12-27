admin_perms = frozenset(["read", "write", "delete"])
viewer_perms = frozenset(["read"])

print("Can delete?:", "delete" in admin_perms)
print("Subset?    :", viewer_perms.issubset(admin_perms))
print("Type       :", type(admin_perms).__name__)
