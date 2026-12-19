"""Greeting helper with one simple formatting bug."""


def format_greeting(name: str) -> str:
    """Return 'Hello, <Name>!' or 'Hello, Guest!' when name is blank."""
    cleaned = name.strip()
    if not cleaned:
        return "Hello, Guest!"
    return f"Hello, {cleaned.capitalize()}!"
