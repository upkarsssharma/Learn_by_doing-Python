import re

text = "Contact: asha@example.com or +91-9876543210 today"

m_match = re.match(r"Contact", text)
m_search = re.search(r"\+91-\d{10}", text)
all_nums = re.findall(r"\d+", text)
masked = re.sub(r"\d{6}", "XXXXXX", text)

print("match()  :", m_match.group() if m_match else None)
print("search() :", m_search.group() if m_search else None)
print("findall():", all_nums)
print("sub()    :", masked)
