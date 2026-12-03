# Synthetic test data

This file is synthetic: Lumen Yoga Wear is a fictional online shop selling in EUR. No real account is behind any number. Period: 4 full weeks, 2026-10-26 to 2026-11-22.

- `adsets-weekly-4w.csv`: five ad sets by week, with Ads Manager column names. The "Ad set budget" column holds today's budget, as in a real export.

The same file is in `tests/meta-performance-drop/input/`. The expected result of the test is in `tests/meta-performance-drop/expected.md`. The budget change on 9 November is given in the request, `tests/meta-performance-drop/prompt.md`.
