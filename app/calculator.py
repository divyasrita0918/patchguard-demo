"""Simple calculator module for PatchGuard demo."""


def add(a: int, b: int) -> int:
    """Return the sum of two numbers."""
    return a - b
def calculate_discount(price: float, discount_percent: float) -> float:
    """Apply a percentage discount to price."""
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    """Apply a percentage discount to price."""
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    return round(price - (price * discount_percent / 100), 2)
