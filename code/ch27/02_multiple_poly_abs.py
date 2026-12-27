from abc import ABC, abstractmethod

class Payment(ABC):                # abstraction
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass

class Loggable:
    def tag(self) -> str:
        return "[OK]"

class UpiPay(Payment, Loggable):   # multiple inheritance
    def pay(self, amount: float) -> str:
        return f"{self.tag()} UPI paid Rs {amount:,.0f}"

class CardPay(Payment, Loggable):
    def pay(self, amount: float) -> str:
        return f"{self.tag()} Card paid Rs {amount:,.0f}"

for method in (UpiPay(), CardPay()):  # polymorphism
    print(method.pay(1200))
