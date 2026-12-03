# Meta Ads Manager export guide

How to give the user the export instructions, and which columns each file needs.

Start with file 1 (ad sets) for the last four full weeks (Monday to Sunday). Use the same 28 days for files 3 and 4. File 2 covers the last eight full weeks, including those 28 days. It adds fatigue, ad rankings and weekly trends. Use the Result indicator as the reported event and keep it separate from the performance goal in ad set settings. When goals are unavailable, use matching reported events and known attribution settings for provisional grouping and cost checks. Verify goals before recommending changes.

## How to export (send this to the user)

1. Open Ads Manager and choose the ad account.
2. Set the date range (top right).
3. Open the tab the file needs: Campaigns, Ad sets or Ads.
4. Columns: use the Columns menu, choose "Customize columns", tick the columns below, and save the set as "Audit" so the next export is one click.
5. Breakdown (only for files 2, 3 and 4): use the Breakdown menu, "By time" > "Week" (file 2), "By delivery" > "Placement" (file 3) or "By time" > "Day" (file 4). If the weekly breakdown is not offered, export the Ads tab once per week instead (one Monday-to-Sunday date range per export).
6. Export: the export or download option above the table (in many accounts Reports > "Export table data"), CSV.

These menu names come from third-party guides and vary between accounts. Meta's help page on exporting (may need a login): https://www.facebook.com/business/help/205067636197240. If the user's screen differs, describe the table and file they need.

Column names in the CSV can differ slightly from the names on screen. That is fine: map them by meaning.

## Columns

| Column on screen | Needed in file |
|---|---|
| Campaign name | 1, 2, 3 |
| Ad set name | 1, 2, 3, 4 |
| Ad name | 2 |
| Delivery (shows Active, Learning, Learning limited) | 1, 2 |
| Objective | 1 |
| Ad set budget, Ad set budget type (daily or lifetime) | 1, 4 |
| Attribution setting | 1, 2 |
| Amount spent | 1, 2, 3, 4 |
| Impressions | 1, 2, 3 |
| Reach | 1, 2 |
| Frequency | 1, 2 |
| CPM (cost per 1,000 impressions) | 1, 2, 3 |
| Link clicks | 1, 2, 3 |
| CTR (link click-through rate) | 1, 2 |
| Results | 1, 2, 3 |
| Result indicator (what is counted as a result; not the delivery setting) | 1, 2 |
| Performance goal (ad set setting; a column if offered, otherwise a screenshot of the ad set list). Required before a goal-mismatch amount enters the total | 1 |
| Cost per result | 1, 2, 3 |
| Purchases, Purchases conversion value | 1, 2 |
| Purchase ROAS (return on ad spend) | 1, 2 |
| Quality ranking | 2 |
| Engagement rate ranking | 2 |
| Conversion rate ranking | 2 |

File 5 is a screenshot, not an export: Events Manager, the dataset (pixel) Overview, with the events, the browser and server counts and the event match quality of the optimisation event.

## Sanity checks before the analysis

- Compare only the files supplied. Files 1, 3 and 4 cover the same 28 days. If both files 1 and 2 are available, the weekly rows of file 2 for those four weeks should add up to roughly the 28-day totals of file 1. Say which ad sets or weeks are missing if they do not.
- Reach and frequency cannot be added or averaged across weeks; frequency is only valid for the exact window it was exported for.
- One currency.
- Group results by known event and known attribution setting before calculating cost per result. For the budget check, retain those two fields on every weekly row alongside the ad set and week. If a matching comparison is missing for any of the last three full weeks, keep the scale verdict open.
- Rankings show "-" for ads with 500 impressions or fewer; treat as unknown, not as bad.
