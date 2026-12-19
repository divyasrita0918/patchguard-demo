"""Inventory stock helpers with intentional simple bugs."""


def is_in_stock(quantity: int) -> bool:
    """Return True when quantity is greater than zero."""
    return quantity > 0


def restock_item(current: int, added: int) -> int:
    """Add positive stock quantity; raise ValueError if added <= 0."""
    if added <= 0:
        raise ValueError("added quantity must be positive")
    return current + added
