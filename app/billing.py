"""Billing formatting helper with an intentional TypeError bug."""


def format_total(amount: float) -> str:
    """Format a dollar total with two decimal places."""
    return "Total: $" + f"{amount:.2f}"
