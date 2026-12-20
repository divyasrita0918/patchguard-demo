"""Shopping cart billing helpers with intentional simple bugs."""


def apply_coupon(amount: float, discount_pct: int) -> float:
    """Apply a percentage discount to amount and round to 2 decimal places."""
    return round(amount - (amount * discount_pct / 100), 2)


def split_bill(total: float, people: int) -> float:
    """Split total evenly; raise ValueError when people <= 0."""
    if people <= 0:
        raise ValueError("people must be greater than zero")
    return round(total / people, 2)
