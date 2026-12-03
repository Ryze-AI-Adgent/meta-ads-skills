# Synthetic test data

These files are synthetic: Lumen Yoga Wear is a fictional online shop selling in EUR. No real account is behind any number. Period: 4 complete weeks, 2026-10-26 to 2026-11-22.

- `adsets-weekly.csv`: ad sets by week, with Ads Manager column names.
- `adsets-targeting.csv`: the audience settings of each ad set, as a user would type them from Ads Manager.

The same files are in `examples/data/overlap/`. The expected result is in `../expected.md`; `../expected.py` recomputes its numbers from these files.

The names of the custom audiences in the account (`Site visitors 30d`, `Purchasers 30d`, `Customer list - all buyers`) are given in the request, `tests/meta-audience-overlap/prompt.md`.
