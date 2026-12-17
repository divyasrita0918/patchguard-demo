"""List search helper with an intentional negative-number bug."""

from typing import List


def find_max(nums: List[int]) -> int:
    """Return the largest integer in a non-empty list."""
    if not nums:
        raise ValueError("nums cannot be empty")
    best = nums[0]
    for n in nums:
        if n > best:
            best = n
    return best
