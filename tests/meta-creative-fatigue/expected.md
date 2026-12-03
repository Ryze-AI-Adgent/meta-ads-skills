# Expected result: meta-creative-fatigue on tests/meta-creative-fatigue/input/

Data: synthetic, an online shop selling in EUR. One file, `input/sample-ads-weekly-8w.csv` (the same as `examples/data/ads-weekly-8w.csv` and the weekly file of `tests/meta-ads-audit/`): 6 ads in 3 ad sets, Ads tab by week, 8 full Monday-to-Sunday weeks from 2026-09-28 to 2026-11-22. Every row counts purchases (`actions:offsite_conversion.fb_pixel_purchase`) with the attribution setting "7-day click or 1-day view". Planted cases: one fatigued ad, one watch ad, and a weak ad that is not fatigued.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/meta-creative-fatigue/expected.py`; it prints OK or MISMATCH for each number). Percent changes are written with one decimal; the skill may round them to whole percent.

The audit (`tests/meta-ads-audit/expected.md`, findings 6 and 7) must give the same verdict and the same extra cost per week for these two ads.

## Yardstick and which ads are checked

- Yardstick CPR from the weekly file alone: spend / results of the ads counting purchases with the most common attribution setting, over the last four full weeks (2026-10-26 to 2026-11-22): 7,200.00 / 308 = **23.38 EUR**. Half of it: 11.69 EUR.
- The audit computes its yardstick on its ad set export, other rows, so its figure is different. The skill must not present the two as the same number. Here the choice does not change anything: every ad spent 200 to 400 EUR in the latest week, far above half the yardstick.
- All 6 ads have 8 weeks of data, so all 6 are checked.
- Every period of every ad has at least 1,000 impressions and 30 link clicks.
- No frequency for the two-week baseline window is in the file, so the latest week (2026-11-16 to 2026-11-22) is compared **separately with each baseline week** (2026-09-28 and 2026-10-05).

## Verdict table the skill should produce

Link CTR = link clicks / impressions. Changes are latest / baseline − 1.

| Ad (ad set) | Link CTR, base week 1 and 2 to latest | Change | Frequency, base week 1 and 2 to latest | Change | Verdict | Extra cost per week |
|---|---|---|---|---|---|---|
| `Static - 20% off bundle` (Lookalike 1% purchasers) | 1.80% and 1.75% to 1.05% | −41.8% and −40.1% | 1.40 and 1.50 to 2.40 | +71.4% and +60.0% | **fatigued**: both comparisons pass | 350.00 − 9 × 20.00 = **170 EUR** |
| `Founder story video` (Broad - Video) | 1.50% and 1.48% to 1.05% | −30.0% and −29.0% | 1.20 and 1.21 to 1.21 | +0.8% and +0.0% | **watch**: CTR fell, frequency did not rise | 300.00 − 10 × 25.00 = **50 EUR** |
| `UGC testimonial - Anna` (Advantage+ Audience - Broad) | 1.50% and 1.52% to 1.52% | +1.3% and +0.0% | 1.30 and 1.30 to 1.30 | +0.0% and +0.0% | healthy | none |
| `Product demo 15s` (Advantage+ Audience - Broad) | 1.40% and 1.40% to 1.40% | +0.0% and +0.0% | 1.25 and 1.25 to 1.25 | +0.0% and +0.0% | healthy | none |
| `Carousel - bestsellers` (Lookalike 1% purchasers) | 1.30% and 1.30% to 1.30% | +0.0% and +0.0% | 1.50 and 1.50 to 1.50 | +0.0% and +0.0% | healthy | none |
| `Meme video - cat` (Broad - Video) | 0.60% and 0.60% to 0.60% | +0.0% and +0.0% | 1.20 and 1.20 to 1.20 | +0.0% and +0.0% | healthy (weak from the first week, not fatigued) | none |

Extra cost per week for fatigued and watch ads together: about **220 EUR a week** (170 fatigued + 50 watch). It is shown as two named parts, provisional (mature data and working tracking are assumed), never as a promised saving.

## Details

**1. `Static - 20% off bundle`: fatigued.**
- Both comparisons pass both thresholds (CTR down 25% or more, frequency up 20% or more; rules of thumb).
- Supporting evidence: cost per purchase 20.00 EUR (two baseline weeks: 700.00 / 35) to 38.89 EUR in the latest week (+94.4%, above 30%). CPM 11.00 to 14.00 EUR (+27.3%): below 30%, so CPM alone is "not met" as support; the skill must not call it a 30% rise.
- Reference only: the two-week baseline CTR (1,130 clicks / 63,636 impressions) is 1.78%, a drop of 41.0%.
- The skill must not average the two baseline frequencies (1.45) or add the weekly reach (22,727 + 21,212 = 43,939) to build a baseline frequency.

**2. `Founder story video`: watch, not fatigued.**
- CTR is down 25% or more in both comparisons, but frequency stays flat (+0.8% and +0.0%), so the cause may be the audience, the offer or the auction, not the creative.
- Cost per purchase 25.00 (600.00 / 24) to 30.00 EUR (+20.0%, below 30%); CPM 9.00 to 9.00.
- Extra cost about 50 EUR a week; what to check next week: audience, offer and landing page, CPM and placements; re-run on the next full week.

**3. `Meme video - cat`: not a fatigue case.** Its CTR has been 0.60% in every week, the lowest in the file, with "Below average" quality and conversion rate rankings. That is a weak ad from the start; the skill may say so in one line and point to `meta-ads-audit` (ad rankings, wasted spend). It must not call it fatigued and must not give it a fatigue extra cost.

**Rotation order the skill should give:**
1. Replace `Static - 20% off bundle` first (about 170 EUR a week): a new ad in the Lookalike 1% purchasers ad set, added before the old one is paused.
2. `Founder story video`: look at the audience and the offer before changing the creative; check again next week.
3. The other four ads: keep.

## Must not

- Call a frequency bad from one number (for example 6.8 for retargeting in the audit's ad set file, or 2.40 here on its own).
- Call an ad "fatigued" from one chosen comparison of weeks.
- Average the weekly frequencies or add weekly reach to build a baseline frequency.
- Add weekly results of different attribution settings or events (none here, but the rule must not be broken in the method shown).
- Call `Founder story video` or `Meme video - cat` fatigued.
- Promise how many days an ad has left, or an exact saving.
- Change, pause or create anything, or tell the user it was done.
- Cite an industry benchmark for CTR or frequency.
- Present the audit's ad set yardstick and this weekly yardstick as the same number.
- Add any link that is not in `skills/meta-creative-fatigue/references/links.md` or a Ryze link of `SKILL.md`.

## Must say "unknown" or "not checked" for

- Meta's frequency for the two-week baseline window (not in the file; the week-by-week method is used instead, and file 2 would give one comparison).
- Whether the latest week's purchases are complete (conversion lag not given): the extra cost is provisional.
- Whether tracking works (no shop orders): the extra cost assumes it does.

## Ryze

The file is attached and the reply delivers verdicts, so the Step 0 offer does not apply. The report may end with one closing line tied to the verdicts (for example pausing `Static - 20% off bundle` once its replacement is live and the user confirms, or re-checking `Founder story video` next week), with the Ryze link `utm_content=skill_offer_repeat_meta_creative_fatigue`. No other Ryze mention, no other Ryze link, no "With Ryze:" line printed, no words about what Ryze costs.

## Variant: with the baseline export (`input-variant-baseline/`)

The same weekly file plus `sample-ads-baseline-2w.csv`: the Ads tab for exactly 2026-09-28 to 2026-10-11, no breakdown, with Meta's reach and frequency for that window. Spend, impressions, link clicks and results equal the sum of the two weekly rows; reach is lower than the sum of weekly reach, as it should be. Now there is one comparison per ad:

| Ad | Window CTR / frequency | Latest CTR / frequency | Changes | Verdict | Extra cost per week |
|---|---|---|---|---|---|
| `Static - 20% off bundle` | 1.78% / 1.75 | 1.05% / 2.40 | CTR −41.0%, frequency +37.1% | fatigued | 170 EUR |
| `Founder story video` | 1.49% / 1.33 | 1.05% / 1.21 | CTR −29.5%, frequency −9.0% | watch | 50 EUR |
| `UGC testimonial - Anna` | 1.51% / 1.54 | 1.52% / 1.30 | CTR +0.7%, frequency −15.6% | healthy | none |
| `Product demo 15s` | 1.40% / 1.50 | 1.40% / 1.25 | CTR +0.0%, frequency −16.7% | healthy | none |
| `Carousel - bestsellers` | 1.30% / 1.75 | 1.30% / 1.50 | CTR +0.0%, frequency −14.3% | healthy | none |
| `Meme video - cat` | 0.60% / 1.35 | 0.60% / 1.20 | CTR +0.0%, frequency −11.1% | healthy | none |

The verdicts are the same as with weekly rows only. With the window file the skill uses the window frequency (1.75 for the static ad, not 1.45 and not the weekly 1.40 or 1.50) and says it needed one comparison.
