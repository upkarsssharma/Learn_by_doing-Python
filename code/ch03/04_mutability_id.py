# Immutable (str / int): naya dabba banta hai
city = "Gwalior"
old_id = id(city)
city = city + " MP"
print("str same id? :", old_id == id(city))

# Mutable (list): wahi dabba andar se badalta hai
cart = ["chai", "samosa"]
old_list_id = id(cart)
cart.append("poha")
print("list same id?:", old_list_id == id(cart))
print("cart now     :", cart)
