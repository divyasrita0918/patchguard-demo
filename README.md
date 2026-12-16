# PatchGuard Demo Repository

This is a sample Python repository with an intentional bug in `app/calculator.py` (`calculate_discount` adds the discount instead of subtracting it) to demonstrate **PatchGuard** end-to-end.

## Included Files
- `app/calculator.py` — Sample billing/discount module (contains the intentional bug).
- `tests/test_calculator.py` — `pytest` suite (`test_calculate_discount` fails until fixed).
- `requirements.txt` — Pinned dependencies (`pytest==9.2.0`).
- `.github/workflows/ci.yml` — GitHub Actions CI workflow running `pytest` and `pip-audit`.
