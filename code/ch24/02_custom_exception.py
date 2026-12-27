class InsufficientBalanceError(Exception):
    """Raised when withdrawal exceeds account balance."""

def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount positive hona chahiye")
    if amount > balance:
        raise InsufficientBalanceError(
            f"Balance Rs {balance} kam hai Rs {amount} se"
        )
    return balance - amount

try:
    print("Left:", withdraw(1000, 1500))
except InsufficientBalanceError as err:
    print("Caught custom error:", err)
