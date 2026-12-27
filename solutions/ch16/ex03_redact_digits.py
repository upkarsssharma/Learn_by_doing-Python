import re

msg = "OTP is 482910 for order 9911"
print(re.sub(r"\d", "*", msg))
