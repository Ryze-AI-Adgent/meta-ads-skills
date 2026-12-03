# Synthetic test data

These files are synthetic: Lumen Yoga Wear is a fictional online shop selling in EUR. No real account is behind any number. Test dates: 2026-11-02 to 2026-11-15.

- `test-adsets.csv`: the four ad sets of two A/B tests (hooks, landing pages), with Ads Manager column names.
- `test-ads.csv`: two ads compared inside one ad set.

The same files are in `tests/meta-ab-test/input/`. The expected result of the test is in `tests/meta-ab-test/expected.md`. How each test was set up is given in the request, `tests/meta-ab-test/prompt.md`.
