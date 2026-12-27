import re

note = "Mail me at a@test.in or help@demo.com today."
found = re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}", note)
print("Emails:", found)
