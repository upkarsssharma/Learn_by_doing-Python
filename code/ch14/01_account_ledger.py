account = {
    "acc_no": "SB1001",
    "holder": "Asha Sharma",
    "balance": 15000,
    "active": True,
}
print("Holder :", account["holder"])
print("Branch :", account.get("branch", "Not Assigned"))

account["balance"] += 5000
account["branch"] = "Gwalior"
print("Updated:", account)
