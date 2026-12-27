def greet(name: str, msg: str = "Namaste") -> str:
    return f"{msg}, {name}!"

print(greet("Asha"))
print(greet("Ravi", msg="Good morning"))
