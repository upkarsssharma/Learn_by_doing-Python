# Implicit conversion (Python apne aap karta hai)
qty = 3
price = 49.5
total = qty * price
print("Total:", total, "->", type(total).__name__)

# Explicit casting (hum khud batate hain)
age = int("28")
label = str(2026)
word = "CHAI"
print("str->int  :", age + 1)
print("int->str  :", "Year " + label)
print("str->list :", list(word))
print("str->tuple:", tuple(word))
print("str->set  :", sorted(set("MISSISSIPPI")))
