from dataclasses import asdict, dataclass, field


@dataclass
class Product:
    sku: str
    name: str
    price: float
    stock: int = 0

    def __post_init__(self):
        self.sku = self.sku.strip().upper()
        if self.price < 0:
            raise ValueError("price cannot be negative")


@dataclass(frozen=True)
class GSTSlab:
    name: str
    rate: float


@dataclass
class Cart:
    items: list[Product] = field(default_factory=list)

    def total(self) -> float:
        return sum(p.price for p in self.items)


if __name__ == "__main__":
    rice = Product(" rice5 ", "Basmati Rice", 420.0, 10)
    print(rice)
    print(rice == Product("RICE5", "Basmati Rice", 420.0, 10))
    print(asdict(rice))
    cart = Cart([rice, Product("chai1", "Chai Patti", 180.0)])
    print("Cart total:", cart.total())
    print(GSTSlab("Food", 0.05))
