"""Domain models for Capstone 1: Inventory & Billing System."""


class Product:
    def __init__(
        self, sku: str, name: str, price: float, stock: int
    ):
        self.sku = sku.strip().upper()
        self.name = name.strip().title()
        self.price = price
        self.stock = stock

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("Price negative nahi ho sakta")
        self._price = float(value)

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, value: int) -> None:
        if value < 0:
            raise ValueError("Stock negative nahi ho sakta")
        self._stock = int(value)

    def __str__(self) -> str:
        return f"{self.sku} | {self.name} | Rs {self.price:.2f}"


class InvoiceItem:
    def __init__(self, product: Product, qty: int):
        if qty <= 0:
            raise ValueError("Quantity positive honi chahiye")
        self.product = product
        self.qty = qty

    def line_total(self) -> float:
        return round(self.product.price * self.qty, 2)
