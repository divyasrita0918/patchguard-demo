"""Temperature conversion helper with one simple sign bug."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius temperature to Fahrenheit."""
    return round((celsius * 9 / 5) - 32, 2)
