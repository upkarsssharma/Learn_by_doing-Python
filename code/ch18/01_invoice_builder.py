def make_invoice(
    customer: str,
    *items: float,
    discount: float = 0.0,
    **meta: str,
) -> float:
    """Calculate final bill with optional discount and metadata."""
    subtotal = sum(items)
    payable = subtotal - (subtotal * discount / 100)
    city = meta.get("city", "N/A")
    mode = meta.get("mode", "Cash")
    print(f"Customer: {customer} ({city}) | Mode: {mode}")
    print(f"Items   : {len(items)} | Subtotal: Rs {subtotal:,.2f}")
    print(f"Payable : Rs {payable:,.2f}")
    return round(payable, 2)

make_invoice("Asha", 250, 150, 600, discount=10, city="Gwalior")
