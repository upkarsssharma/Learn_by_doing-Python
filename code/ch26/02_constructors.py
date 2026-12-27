class Product:
    def __init__(self, name: str = "Item", price: float = 0.0):
        self.name = name
        self.price = price

    @classmethod
    def from_other(cls, other: "Product") -> "Product":
        """Copy constructor style helper."""
        return cls(other.name, other.price)

p_default = Product()                       # default
p_param = Product("Basmati Rice", 425.0)    # parameterized
p_copy = Product.from_other(p_param)        # copy
p_copy.price = 450.0

print("Default:", p_default.name, p_default.price)
print("Orig   :", p_param.name, p_param.price)
print("Copy   :", p_copy.name, p_copy.price)
