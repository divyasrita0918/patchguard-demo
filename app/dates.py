"""Date helper functions with intentional simple bugs."""


def is_leap_year(year: int) -> bool:
    """Return True if year is a Gregorian leap year."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def due_status(days_left: int) -> str:
    """Return 'overdue' when days_left < 0, 'due today' when 0, else 'upcoming'."""
    if days_left < 0:
        return "overdue"
    if days_left == 0:
        return "due today"
    return "upcoming"
