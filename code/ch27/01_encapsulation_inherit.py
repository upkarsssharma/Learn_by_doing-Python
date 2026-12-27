class Account:
    def __init__(self, holder: str, balance: float):
        self.holder = holder
        self.__balance = balance   # private (encapsulation)

    def get_balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.__balance += amount

class SavingsAccount(Account):     # single inheritance
    def add_interest(self, pct: float) -> None:
        self.deposit(self.get_balance() * pct / 100)

class SeniorSavings(SavingsAccount):  # multi-level
    def bonus(self) -> None:
        self.deposit(500)

sa = SeniorSavings("Asha", 10000)
sa.add_interest(5)
sa.bonus()
print(sa.holder, "balance:", sa.get_balance())
