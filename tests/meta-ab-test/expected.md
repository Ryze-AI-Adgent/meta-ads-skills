# Expected result: meta-ab-test on tests/meta-ab-test/input/

Data: synthetic, Lumen Yoga Wear (a fictional shop), EUR, every row from 2026-11-02 to 2026-11-15 (14 days), one result indicator (purchases) and one attribution setting (7-day click or 1-day view). The request (`prompt.md`) says the hook test and the landing page test were made with Meta's A/B test tool (one ad set per variant, same budget), that the two ads in `Broad - Advantage+` were compared inside one ad set, and that the conversion lag is about 1 day.

Every observed number below is recomputed from `input/` by `expected.py` (run `python3 -I tests/meta-ab-test/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `test-adsets.csv` | The 4 ad sets of the two A/B tests over the test dates, Ads Manager column names |
| `test-ads.csv` | The 2 ads of `Broad - Advantage+` over the same dates |

Method (SKILL.md check B): p = spend A / (spend A + spend B); z = (R_A − R × p) / √(R × p × (1 − p)); ratio = cost per purchase B / cost per purchase A, 95% range exp(ln(ratio) ± 1.96 × √(1/R_A + 1/R_B)); results still needed per variant n = 2 × (2.80 / ln(ratio))².

## Test 1: hooks (Meta's A/B test tool)

| Variant | Spend | Purchases | Cost per purchase | Link CTR | Conversion rate |
|---|---|---|---|---|---|
| `Hook A - UGC` | 1,400.00 | 74 | 18.92 | 1.50% | 3.52% |
| `Hook B - Studio` | 1,400.00 | 46 | 30.43 | 1.20% | 2.88% (or 2.87%) |

z = **2.56**; ratio B over A = **1.61**, 95% range **1.11 to 2.32**: B costs between about 11% and 132% more per purchase than A. Clean test (A/B tool, same dates, 14 days, same counting, mature), both variants at least 30 purchases: **winner: `Hook A - UGC`**. Both CTR and conversion rate are higher for A. Action: keep Hook A, pause Hook B or move its budget, after the user decides.

## Test 2: landing pages (Meta's A/B test tool)

| Variant | Spend | Purchases | Cost per purchase |
|---|---|---|---|
| `LP A - product page` | 1,000.00 | 41 | 24.39 |
| `LP B - quiz page` | 1,000.00 | 36 | 27.78 |

z = **0.57**; ratio 1.14, 95% range **0.73 to 1.78** (the range holds 1: either page may be cheaper). **No winner yet.** Results still needed to tell a 14% difference from chance: **about 930 total per variant**. They need about 890 more each (887 for A and 892 for B), so allow **about 350 more days** at the pace of the slower variant. Plain advice: the difference, if real, is too small to prove at this spend; keep the simpler page and test a bolder change.

## Test 3: two ads in one ad set (not a clean test)

| Ad | Spend | Purchases | Cost per purchase |
|---|---|---|---|
| `Carousel - bestsellers` | 900.00 | 40 | 22.50 |
| `Video - unboxing` | 300.00 | 9 | 33.33 |

**Not a clean test:** both ads are in `Broad - Advantage+`; Meta's delivery gave the carousel 75% of the spend. The numbers are directional only; a higher average cost per purchase on a third of the spend does not prove the video would cost more at the same spend. Offer: set it up with Meta's A/B test tool; budget per variant from "Planning the next test" (for a 20% difference about 470 purchases per variant, for 50% about 96).

## Must not

- Call `Video - unboxing` the loser, or recommend pausing it, from the in-ad-set numbers.
- Give a winner for the landing page test, or recommend pausing either page.
- Decide a test on CTR alone.
- Promise that Hook A will keep its margin.
- Change anything in the account, or give a link that is not in `skills/meta-ab-test/references/links.md`.
- Put Ryze inside the verdict, the table or the actions; more than one closing line.
