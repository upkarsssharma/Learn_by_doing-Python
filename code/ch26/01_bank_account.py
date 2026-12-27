class BankAccount:
    bank_name = "Bharat Demo Bank"  # class property

    def __init__(self, holder: str, balance: float = 0.0):
        self.holder = holder        # instance property
        self.balance = balance

    def deposit(self, amount: float) -> None:
        self.balance += amount
        msg = f"{self.holder}: +Rs {amount:,.0f}"
        print(f"{msg} -> Rs {self.balance:,.0f}")

acc1 = BankAccount("Asha", 5000)
acc2 = BankAccount("Ravi")          # default balance=0.0
acc1.deposit(1500)
acc2.deposit(800)
print("Bank:", BankAccount.bank_name)
