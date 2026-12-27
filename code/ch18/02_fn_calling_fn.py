def apply_gst(amount: float, rate: float = 5.0) -> float:
    """Add GST percentage to an amount."""
    return amount + (amount * rate / 100)

def format_rs(value: float) -> str:
    """Format a number as Indian-style Rs string."""
    return f"Rs {value:,.2f}"

def print_bill(amount: float, rate: float = 5.0) -> None:
    """Single-tasking helpers combined cleanly."""
    final = apply_gst(amount, rate)
    print("Final payable:", format_rs(final))

print_bill(1000, rate=18)
