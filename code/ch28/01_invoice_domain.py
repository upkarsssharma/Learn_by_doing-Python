class Invoice:
    gst_rate = 5.0

    def __init__(self, inv_id: str, amount: float):
        self.inv_id = inv_id
        self.amount = amount

    @property
    def amount(self) -> float:
        return self._amount

    @amount.setter
    def amount(self, value: float) -> None:
        if value < 0:
            raise ValueError("Amount negative nahi ho sakta")
        self._amount = value

    @classmethod
    def with_gst_rate(cls, rate: float) -> None:
        cls.gst_rate = rate

    @staticmethod
    def is_valid_id(inv_id: str) -> bool:
        return inv_id.startswith("INV-")

    def total(self) -> float:
        return round(self._amount * (1 + self.gst_rate / 100), 2)

    def __str__(self) -> str:
        return f"{self.inv_id}: Rs {self.total():,.2f}"

    def __repr__(self) -> str:
        return f"Invoice({self.inv_id!r}, {self._amount})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Invoice):
            return False
        return (self.inv_id, self._amount) == (
            other.inv_id, other._amount
        )

inv1 = Invoice("INV-101", 1000)
inv2 = Invoice("INV-101", 1000)
print(str(inv1))
print(repr(inv1))
print("Equal?:", inv1 == inv2)
print("Valid ID?:", Invoice.is_valid_id("INV-101"))
