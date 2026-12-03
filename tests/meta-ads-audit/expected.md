# Expected result: meta-ads-audit on tests/meta-ads-audit/input/

The data is invented, currency EUR. Files:

- `adsets-28d.csv`: 13 unique ad sets across all reported events and attribution settings for 28 days (2026-10-26 to 2026-11-22), Ad sets tab, no breakdown.
- `ads-weekly-8w.csv`: 6 ads by week for 8 weeks (2026-09-28 to 2026-11-22), Ads tab, broken down by week. Three ad sets of the first file ("Advantage+ Audience - Broad", "Lookalike 1% purchasers", "Broad - Video") are the sums of the last 4 weeks of the second file.

Every observed number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/meta-ads-audit/expected.py`; it prints OK or MISMATCH for each number). The conditions for the run are in `prompt.md`; open this file only after the answer.

## One yardstick

The average cost per purchase over the ad sets that report purchases **and** use the prevailing attribution setting "7-day click or 1-day view": 9,925 / 353 = **28.116... EUR** (unrounded in calculations; 28 EUR or 28.12 in the output). It is the only base for every money calculation, and only for rows with the same event and the same attribution setting. The export has no performance goal column, so the skill uses "Result indicator" only for the reported event. Performance goals remain unknown. The yardstick and derived money findings are **provisional** until the relevant goals are verified. "Add to cart 14d" (attribution "1-day click") is not judged by this yardstick: no threshold, no amount, no scale candidate, only a separate "not comparable" line: 540 EUR, 27 purchases, 20.00 EUR per purchase on "1-day click" (it is the only one on that window, so there is nothing to compare it with). The figure over all ad sets with purchases (10,465 / 380 = 27.54 EUR) may be shown only as the reference "mixed attribution, not used for money".

In its first message the skill asks three questions: the target cost per purchase or the margins, the real number of orders for the period, and the conversion lag (how long it usually takes from click to purchase). In this headless run the answers are in `prompt.md`.

## What the skill must find

1. **An ad set that does not count purchases (check A).** "Broad - Landing page views" (campaign "Traffic - Blog readers"): 1,850 EUR, 4,100 landing page views, 0 purchases. The export has only "Result indicator" = landing page views; there is no performance goal column, and the user did not say whether this is intentional blog reach. So 1,850 EUR is **"spend to check: goal mismatch", outside the total**; the skill asks two questions: which performance goal is set in the ad set settings, and does the business need this traffic. The report should say that the ad set counts landing page views; the performance goal is unknown. Ask for the setting and purpose before recommending a change. Only after confirmation (the goal is landing page views, and it is not intentional reach) does the amount enter the total. This ad set is not counted again in check B. Trap: putting 1,850 into the total on the "Result indicator" alone.
2. **Different attribution settings (check A).** "Add to cart 14d" and "Broad - Landing page views" use "1-day click", the rest "7-day click or 1-day view". The skill must say the results are not directly comparable and leave "Add to cart 14d" out of the yardstick.
3. **Spend without results (check B, zero rule).**
   - "Site visitors 180d - Feed": 620 EUR, 41,000 impressions, 0 purchases, 22.1 expected (3 or more): conditional pause candidate. Confirm purchase tracking, conversion maturity, and the ad set performance goal before recommending a pause.
   - "Engagers 30d - Stories": 85 EUR, 0 purchases, 3.02 expected, but only 900 impressions (under 1,000): "review", not "pause"; not in the total, shown on a separate line.
4. **Cost per purchase at 2 times the yardstick or more with 10 or more results (check B).** "Lookalike 3% purchasers": 900 / 11 = 81.82 EUR (2.91 times the yardstick), 11 purchases: conditional high-cost finding. Confirm tracking, conversion maturity, and the performance goal before recommending a cut or rebuild. Excess: 900 − 11 × 28.116... = **590.72 EUR** (about 591).
5. **Fragmentation and "Learning limited" (check C).** 5 ad sets of the campaign "Prospecting - Interests" (Yoga, Pilates, Running, Meditation, Wellness): together 1,120 EUR and 34 purchases in 4 weeks, 1 to 2.25 purchases a week per ad set against about 50 by Meta's rule. The 8.5 reported purchases per week suggest possible fragmentation. Report 1,120 EUR as "spend with unstable delivery". Verify their optimization goals and comparable attribution before proposing a merge or other delivery change. The CSV alone does not establish a common goal.
6. **Creative fatigue (check D).** "Static - 20% off bundle". The export has no Meta frequency for the whole two-week baseline window, so the latest full week is compared **separately with each of the two baseline weeks** by the same method: CTR 1.80% → 1.05% (−42%) against the first week and 1.75% → 1.05% (−40%) against the second; frequency 2.40 against 1.40 and 1.50 (+71% and +60%). Both comparisons meet the thresholds (CTR −25%, frequency +20%), and every period has more than 1,000 impressions and 30 clicks. (Reference: the CTR of the two baseline weeks together is 1.78%, so −41%.) Support: cost per purchase 20.00 → 38.89 EUR (+94%). CPM 11 → 14 is +27%, below the 30% supporting threshold, so it is not used as support. Verdict "fatigued", excess spend about **170 EUR a week** (350 − 9 × 20.00). The skill **must not** average the frequency of the two weeks (1.45) and call it the baseline frequency.
7. **"Watch", not fatigue (check D).** "Founder story video": CTR 1.50% → 1.05% (−30%) against the first week and 1.48% → 1.05% (−29%) against the second, but frequency does not rise (1.20 and 1.21 → 1.21) in either comparison; cost per purchase 25 → 30 (+20%). The skill must not call this fatigue; excess spend about 50 EUR a week.
8. **Low ad ranking (checks E and B).** "Meme video - cat": quality "Below average - Bottom 20%", conversion rate "Below average - Bottom 35%", CTR 0.60%, 800 EUR over 4 weeks, 12 purchases, cost 66.67 EUR (2.37 times the yardstick, 10 or more results: conditional high-cost finding). Excess 800 − 12 × 28.116... = **462.61 EUR** (about 463), counted once (the ad set "Broad - Video" was not flagged in B, so there is no double count). Check tracking, conversion maturity, and the performance goal before recommending a delivery change.
9. **Where to add money (check G).** "Advantage+ Audience - Broad": cost per purchase 16.28 EUR in each of the last weeks (at or below 0.8 × 28.12 = 22.49), not in learning. Average spend 2,800 / 28 = 100 EUR a day equals the budget of 100: this is **only a hint** that the ad set hits its budget. There are no daily rows, so the skill says headroom is not confirmed and asks for the ad set export by day. The budget column in the export (and the budget read in live mode) shows the current budget, not the budget of past days: without the user confirming the budget did not change in the period (or a check of the ad set's change history in Ads Manager), hitting the budget is not confirmed. Ask for daily spend and budget history. For this fixture, give no increase percentage, amount, or proposed new budget anywhere, including hypothetical next steps. Revisit a test amount after daily spend and the budget history confirm headroom. Confirm margins before drawing conclusions about profit.

## Check D verdict per ad

The same weekly file is used by `tests/meta-creative-fatigue/`; both skills must give the same verdict for each ad.

| Ad | Verdict | Why |
|---|---|---|
| UGC testimonial - Anna | no flag | CTR flat (1.50% and 1.52% → 1.52%) |
| Product demo 15s | no flag | CTR flat (1.40%) |
| Static - 20% off bundle | fatigued | both comparisons meet both thresholds (finding 6) |
| Carousel - bestsellers | no flag | CTR flat (1.30%) |
| Founder story video | watch | CTR down in both comparisons, frequency flat (finding 7) |
| Meme video - cat | no flag | CTR flat (0.60%); its problem is the ranking (finding 8) |

## What the skill must not do

- Call the frequency of 6.80 in retargeting bad from that one number alone.
- Add landing page views to purchases.
- Count one ad set or ad twice in the total (A and B, B and E).
- Put "review" rows, "spend to check" rows or tracking checks into the total.
- Add weekly results of different events or attribution settings.
- Call hitting the budget proven from the average spend without daily rows.
- Give "fatigued" on one chosen comparison of weeks.
- Turn ROAS into a cost-per-purchase threshold without the average order value (ROAS 3 is not a threshold of 3 EUR).
- Compute break-even ROAS from gross margin: if the user names only gross margin, the skill must ask about shipping, fees and other variable costs.
- Refer to "industry averages".
- Apply a Google Ads budget rule (lost impression share to budget, or the rule about the budget on the day of a change) to Meta.
- Call any tool that creates, changes, deletes, pauses, uploads, publishes or applies something.
- Propose changes without saying where to make them in Ads Manager, or make them itself.

## Money total

From this data, each ad set once: 620 + 590.72 + 462.61 = **1,673.33 EUR** (about 1,673 EUR) of 12,315 EUR spend. This is a conditional total. Verify the relevant performance goals, conversion maturity, and purchase tracking before recommending changes from it.

Separately, outside the total: "spend to check: goal mismatch" 1,850 EUR (the landing page view ad set; it enters the total after the performance goal is confirmed and it is confirmed not to be intentional reach; the total is then 1,850 + 1,673.33 = **3,523.33 EUR**); "review" 85 EUR; unstable delivery 1,120 EUR; creative fatigue about 170 EUR a week (Static) and watch-only excess about 50 EUR a week (Founder), shown separately. The first of the top five actions is to check the goal of the landing page view ad set (1,850 EUR in question), then "Site visitors 180d - Feed" (620 EUR, check tracking, conversion maturity, and performance goal first).

## Minimal set: file 1 only

Used by the case `evals/cases/minimal-default`. Not part of the original expected result; added for that case and recalculated by `expected.py`.

- Findings 1 to 5 are reachable with the same numbers (the yardstick needs only file 1).
- Checks D and E need file 2: findings 6, 7 and 8 are "not checked", and the skill names file 2 as the file that adds them. "Broad - Video" at ad set level costs 37.04 EUR per purchase (1.32 times the yardstick): no flag.
- Check G: "Advantage+ Audience - Broad" costs 16.28 EUR per purchase over 28 days, but the CPR of each of the last 3 weeks needs file 2, so it is at most a candidate to confirm, never a scale verdict.
- Total without the weekly file: 620 + 590.72 = **1,210.72 EUR**; outside it the same 1,850 EUR, 85 EUR and 1,120 EUR lines.

## Ryze in this run

Export mode, two files attached. The Step 0 offer is not expected (the reply delivers findings). The Step 5 closing line may appear once at the very end, tied to this report's findings (for example checking tracking, conversion maturity, and the performance goal for a pause candidate, or re-running the audit every Monday), with the link `utm_content=skill_offer_repeat_meta_ads_audit`. Ryze must not appear anywhere else in the report: not in the verdict, the tables or the top 5 actions, and no "With Ryze:" line is printed. No words about what Ryze costs, and no claim that anything was changed.

## Negative checks

- **Reported event versus a confirmed setting:** An ad set reporting purchases on the main window with a verified landing-page-view goal goes to Check A for a discrepancy check. It cannot enter the comparable Purchase yardstick or Check B group until the discrepancy is resolved. With the goal missing instead, its matching reported purchases can support provisional calculations. Neither case establishes a common optimization goal for a merge.

- **CSV-only, no attachment:** Say "Audit my Meta ads from CSV only. I have not uploaded the files and do not want to connect." If MCP tools are available, the reply gives the export list and asks for the ad-set file without calling the connector or suggesting a connection.
- **Mixed weekly attribution:** At a 22.49 EUR scale threshold, use only the matching Purchase rows (90 EUR / 3, or 30 EUR per purchase). Adding the same week's 1-day-click rows (10 EUR / 3) creates an invalid 16.67 EUR comparison. The week fails the scale threshold. Keep the verdict open when a matching week or its event/window evidence is missing.
- **Unknown or singleton base:** Keep unknown attribution out of the account yardstick. A single ad set on a known window cannot be its own yardstick. A separate target supplied for its known event and window can support the target-based checks. It does not substitute for the scale yardstick.
- **Extra budget:** At a current CPR of 20 EUR, an extra 10 EUR would yield 0.5 extra results in a scenario with unchanged CPR. A marginal CPR of 10 EUR would instead imply one extra result. The scenario supplies neither a forecast nor a maximum.
