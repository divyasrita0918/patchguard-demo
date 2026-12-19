"""Number helper with one simple parity bug."""


def is_even(value: int) -> bool:
    """Return True if value is even."""
    return value % 2 == 1
