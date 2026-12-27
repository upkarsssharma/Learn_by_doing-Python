sms = "  upi paid rs 499 to chai point  "
cleaned = sms.strip().replace("upi", "UPI").replace("rs", "Rs")
print(cleaned)
print("Starts with UPI?:", cleaned.startswith("UPI"))
print("Position of Rs  :", cleaned.find("Rs"))
