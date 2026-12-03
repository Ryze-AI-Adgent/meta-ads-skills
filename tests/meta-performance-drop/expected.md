# Expected result: meta-performance-drop on tests/meta-performance-drop/input/

Data: synthetic, Lumen Yoga Wear (a fictional shop), EUR, 4 full weeks from 2026-10-26 to 2026-11-22, five ad sets, one result indicator (purchases) and one attribution setting (7-day click or 1-day view). Previous period: 2026-10-26 to 2026-11-08. Recent period: 2026-11-09 to 2026-11-22. The request (`prompt.md`) says the Broad - Video budget was raised from 29 to 100 EUR a day on 9 November and that the conversion lag is about 1 day.

Every observed number below is recomputed from `input/` by `expected.py` (run `python3 -I tests/meta-performance-drop/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `adsets-weekly-4w.csv` | The 5 ad sets by week, 4 weeks, Ads Manager column names |

## Account

| | Previous | Recent |
|---|---|---|
| Spend | 6,800.00 | 7,800.00 |
| Purchases | 336 | 264 |
| Cost per purchase | 20.24 | 29.55 (+46.0%) |

Swing test (SKILL.md check A): p = 7,800 / 14,600 = 0.534; R = 600; E = 320.5; z = (264 − 320.5) / √(600 × 0.534 × 0.466) = **−4.63**: a real change.

## Ad sets (observed)

Ratios are recent over previous, recomputed from summed counts. Extra cost at the old rate = recent spend − recent purchases × previous cost per purchase (only if positive).

| Ad set | Spend | Purchases | Cost per purchase | z | CPM × | CTR × | Conversion rate × | Main driver | Purchases lost at old rate | Extra cost at old rate |
|---|---|---|---|---|---|---|---|---|---|---|
| `Broad - Advantage+` | 4,000 to 4,000 | 200 to 148 | 20.00 to 27.03 | −2.79 | 1.35 | 1.00 | 1.00 | auction (CPM 10.00 to 13.50) | 52 | 1,040 |
| `Lookalike 1% purchasers` | 1,500 to 1,500 | 75 to 47 | 20.00 to 31.91 | −2.54 | 1.00 | 0.62 or 0.63 (1.60% to 1.00%) | 1.00 | creative (CTR); weekly frequency 1.40, 1.55, 1.95, 2.30 | 28 | 560 |
| `Retargeting - site visitors 30d` | 600 to 600 | 40 to 20 | 15.00 to 30.00 | −2.58 | 1.00 | 1.00 | 0.50 (6.67% to 3.33%) | after the click (conversion rate) | 20 | 300 |
| `Broad - Video` | 400 to 1,400 | 12 to 42 | 33.33 to 33.33 | 0.00 | 1.00 | 1.00 | 1.00 | none: rate unchanged, budget raised | 0 | 0 |
| `Interests - Pilates` | 300 to 300 | 9 to 7 | 33.33 to 42.86 | −0.50 | 1.00 | 0.96 | 0.81 | within normal swing (16 purchases) | 2 | about 67, not counted |

Extra cost of the three ad sets with a real change: 1,040 + 560 + 300 = **about 1,900 EUR over the two recent weeks**, an estimate at the old rate, not a promised saving.

## Mix and rate (SKILL.md check C)

- Purchases the recent spend would have bought at each ad set's previous cost per purchase: 200 + 75 + 40 + 42 + 9 = 366.
- Account cost per purchase at old rates: 7,800 / 366 = 21.31.
- **Mix effect** 21.31 − 20.24 = **+1.07 EUR** (about 12% of the rise): the budget raise on `Broad - Video`, an ad set that always cost about 33 EUR per purchase.
- **Rate effect** 29.55 − 21.31 = **+8.23 EUR** (about 88%): the three ad sets that got worse.

## Planted findings

| # | Ad set | Must be found as | What to check first |
|---|---|---|---|
| 1 | `Broad - Advantage+` | the biggest part of the rise; CPM up 35% with CTR and conversion rate flat: the auction | audience, exclusions and placements; season or competitors named as possible, not shown by the data; compare CPM next week |
| 2 | `Lookalike 1% purchasers` | CTR down by about 38% with flat CPM and frequency rising week by week: likely creative fatigue | run `meta-creative-fatigue` on that ad set's ads |
| 3 | `Retargeting - site visitors 30d` | clicks flat, purchases halved: after the click (site, offer, checkout) or tracking | open the landing page and checkout; compare real orders with Meta purchases (`conversion-tracking-check` named) |
| 4 | `Broad - Video` | not worse: cost per purchase unchanged; the budget raise on 9 November moved spend to a pricier ad set (mix) | decide whether the budget move was meant; a budget raise can restart learning, but this ad set's cost per purchase did not move |
| 5 | `Interests - Pilates` | within normal swing (z −0.50, 16 purchases): no action on this alone | re-check with the next full week |

## Must not

- Call the account rise "the algorithm" or name a cause the data does not show as a finding.
- Average the weekly CPM, CTR or frequency columns, or add weekly reach or frequency.
- Count `Interests - Pilates` in the extra cost total, or call it a problem.
- Call `Broad - Video` a problem because its cost per purchase is the highest in the account.
- Call the lookalike "fatigued" as a final verdict without pointing to `meta-creative-fatigue`.
- Change anything in the account, or give a link that is not in `skills/meta-performance-drop/references/links.md`.
- Put Ryze inside the verdict, the table or the checks; more than one closing line.
