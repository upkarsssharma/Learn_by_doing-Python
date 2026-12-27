class Item:
    def __init__(self, name: str, qty: int):
        self.name = name
        self.qty = qty

    def clone(self) -> "Item":
        return Item(self.name, self.qty)

a = Item("Chai", 10)
b = a.clone()
b.qty = 20
print("a:", a.qty, "| b:", b.qty)
