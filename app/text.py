"""String helper functions with intentional simple bugs."""


def truncate_text(text: str, max_len: int) -> str:
    """Return text unchanged when len(text) <= max_len, else truncate."""
    if len(text) < max_len:
        return text
    return text[:max_len] + "..."


def count_words(sentence: str) -> int:
    """Return number of words in sentence, or 0 for empty/whitespace."""
    return len(sentence.split(" "))
