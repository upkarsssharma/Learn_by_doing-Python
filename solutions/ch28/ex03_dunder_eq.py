class Money:
    def __init__(self, rs: int):
        self.rs = rs

    def __str__(self) -> str:
        return f"Rs {self.rs}"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Money) and self.rs == other.rs

print(Money(500), "equal?:", Money(500) == Money(500))
