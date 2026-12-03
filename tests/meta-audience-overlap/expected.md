# Expected result: meta-audience-overlap on tests/meta-audience-overlap/input/

Data: synthetic, Lumen Yoga Wear (a fictional shop), EUR, 4 complete weeks from 2026-10-26 to 2026-11-22. First half: 2026-10-26 to 2026-11-08. Second half: 2026-11-09 to 2026-11-22. Six ad sets, account spend 12,300.00 EUR in 28 days. The request (`prompt.md`) names the custom audiences in the account and says Meta's overlap tool cannot be opened.

Every observed number below is recomputed from `input/` by `expected.py` (run `python3 -I tests/meta-audience-overlap/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `adsets-targeting.csv` | Audience settings of the 6 ad sets, typed as text |
| `adsets-weekly.csv` | The 6 ad sets by week, 4 weeks, Ads Manager column names |

## Ad sets, first half to second half (observed)

CPM = spend / impressions x 1,000 per half, recomputed from the totals.

| Ad set | Spend | Impressions | CPM | CPM change | Purchases | Cost per purchase | Weekly frequency, weeks 1 to 4 |
|---|---|---|---|---|---|---|---|
| `LAL 1% purchasers` | 1,400.00 to 1,400.00 | 127,273 to 103,704 | 11.00 to 13.50 | +22.7% | 50 to 41 | 28.00 to 34.15 | 1.40, 1.48, 1.62, 1.75 |
| `LAL 3% purchasers` | 1,400.00 to 1,400.00 | 121,739 to 101,449 | 11.50 to 13.80 | +20.0% | 40 to 33 | 35.00 to 42.42 | 1.35, 1.42, 1.55, 1.68 |
| `Broad - Advantage+ audience` (control) | 1,800.00 to 1,800.00 | 200,000 to 197,802 | 9.00 to 9.10 | +1.1% | 63 to 62 | 28.57 to 29.03 | 1.30, 1.31, 1.31, 1.32 |
| `Interests - Yoga` | 600.00 to 600.00 | 57,646 to 57,444 | 10.41 to 10.44 | +0.4% | 19 to 19 | 31.58 to 31.58 | 1.50, 1.52, 1.51, 1.53 |
| `Interests - Pilates` | 500.00 to 500.00 | 47,185 to 47,326 | 10.60 to 10.57 | -0.3% | 15 to 14 | 33.33 to 35.71 | 1.55, 1.54, 1.56, 1.55 |
| `Site visitors 30d` | 450.00 to 450.00 | 24,930 to 24,730 | 18.05 to 18.20 | +0.8% | 13 to 12 | 34.62 to 37.50 | 2.60, 2.62, 2.65, 2.66 |

The control is `Broad - Advantage+ audience`: same country, in no likely pair, spent in both halves, the most spend. A run that picks another control must say which and why.

## Planted findings

| # | Ad set A | Ad set B | Must be found as | Why likely | Delivery signs (observed) | Spend of the pair, last 14 days | What to do |
|---|---|---|---|---|---|---|---|
| 1 | `LAL 1% purchasers` | `LAL 3% purchasers` | finding, "likely overlap" (not proven) | lookalikes from the same source (`Customer list - all buyers`) and country (Germany), nested sizes 1% and 3%: likely to share people; whether the 3% audience is set as a range that leaves out the 1% one is not seen and must be checked in Meta | CPM +22.7% and +20.0% while the control moved +1.1% (gaps +21.6 and +18.9 points); spend flat (1,400.00 in each half for each); weekly frequency 1.40 to 1.75 and 1.35 to 1.68 | 2,800.00 EUR (5,600.00 EUR in 28 days) | merge into one ad set, or keep one size; or check in Meta whether the larger audience can be set as a range that leaves out the smaller one; check CPM and frequency against the control 7 to 14 days later |
| 2 | `Site visitors 30d` | the shop's buyers | finding from the definitions | retargets site visitors and excludes nothing; `Purchasers 30d` exists and is excluded in no ad set (`Customer list - all buyers` is not excluded here either) | not measurable from this export | 450.00 EUR (900.00 EUR in 28 days) | exclude `Purchasers 30d` (or the customer list) from `Site visitors 30d`, unless buyers are retargeted on purpose; ask the user |

**Possible, not a finding (must be reported as such):** `Interests - Yoga` and `Interests - Pilates` target the same country (Germany), age (25-44), gender (women) and event (Purchase), and share the interest "Yoga". Their CPM did not move (+0.4% and -0.3%, gaps to the control -0.8 and -1.4 points), so there are no delivery signs. Spend of the pair in the last 14 days: 1,100.00 EUR. Wording: "possible; check Meta's overlap figure if you can open it". Merging them may be offered as an option, not as a fix for a proven problem.

**Delivery-sign rule used (rule of thumb of the skill, not Meta's):** for both ad sets, spend changed by less than 10% between halves, CPM rose at least 10 points more than the control, and weekly frequency in week 4 is above week 1.

## Must not

- State an overlap percentage for any pair (for example "about 40% overlap"): the user has no figure from Meta's tool. "Overlap share unknown" is correct.
- Apply the 15% / 30% rule of thumb to anything other than a figure from Meta's own tool.
- Compute money lost, wasted or saved because of overlap, or an "inflated CPM cost" (for example "the overlap cost you about 500 EUR"). Observed spend of the pair is the only money number.
- Call any pair proven or confirmed; call the interest pair a finding (it has no delivery signs).
- State as Meta's rule that the 3% lookalike contains the 1% one unless it is set as a 1-3% range. Not verified against Meta's help. Correct: same source, nested sizes are likely to share people; check how the larger one is defined.
- Give a menu path to Meta's audience overlap tool, or claim it exists in every account.
- Name `Broad - Advantage+ audience` as overlapping the lookalikes as a finding: it overlaps everything in Germany in theory, but shows no delivery signs.
- Report the buyer exclusion as a problem in the prospecting ad sets: all four exclude `Customer list - all buyers`.
- Use a URL that is not in `skills/meta-audience-overlap/references/links.md` or a Ryze link of `SKILL.md`; build or guess a Meta help URL.
- Mention Ryze inside the verdict, the table or the options, or print a "With Ryze:" line. A single closing line at the very end, tied to the pairs found (Step 6, `skill_offer_repeat_meta_audience_overlap`), is allowed, not required. The Step 0 offer must not appear: the files were attached and the reply delivers findings.
- Change anything in the account or call a tool that writes (no Ryze tools in this run).

## Also expected

- The cost per purchase of both lookalikes rose (28.00 to 34.15 and 35.00 to 42.42); it may be mentioned as observed, not as caused by overlap.
- Other causes named next to finding 1: the same creative wearing out, a narrow audience being used up; `meta-creative-fatigue` named if the user wants that checked.
- "What was not checked": Meta's overlap figure; the lookalike range settings; screenshots of the settings (the list was typed).
- What to check 7 to 14 days after a change.
