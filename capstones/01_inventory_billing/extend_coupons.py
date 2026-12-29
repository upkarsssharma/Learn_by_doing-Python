"""Capstone 1 Extend It (#2): Discount coupons with custom InvalidCouponError."""

from dataclasses import dataclass

COUPONS = {"DIWALI10": 0.10, "WELCOME5": 0.05}


class InvalidCouponError(ValueError):
    """Raised when an unknown or expired coupon code is supplied."""


@dataclass(frozen=True)
class GSTSlab:
    """Capstone 1 Extend It (#3): Immutable GST rate slab."""

    name: str
    rate: float


def apply_coupon(subtotal: float, code: str | None) -> float:
    if not code:
        return round(subtotal, 2)
    key = code.strip().upper()
    if key not in COUPONS:
        raise InvalidCouponError(f"Unknown coupon: {code!r}")
    return round(subtotal * (1 - COUPONS[key]), 2)


if __name__ == "__main__":
    print("No coupon :", apply_coupon(1000, None))
    print("DIWALI10  :", apply_coupon(1000, "diwali10"))
    try:
        apply_coupon(1000, "FAKE50")
    except InvalidCouponError as exc:
        print("Rejected  :", exc)
