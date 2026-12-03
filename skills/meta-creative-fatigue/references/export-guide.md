# Export guide

Checked: the menu names below come from the earlier audit skill of this series and from third-party guides. Meta's own help needs a login and was not opened from the build session, and the paths were not clicked through in a live account. If the user's screen differs, describe the table and file they need. If a path is wrong, please open a "Platform changed" issue.

## How to export (send this to the user)

1. Open Ads Manager and choose the ad account.
2. Set the date range (top right): the last 8 full weeks, Monday to Sunday, ending on the last Sunday.
3. Open the **Ads** tab. Do not select single ads: export all ads with spend.
4. Columns: use the Columns menu, choose "Customize columns", tick the columns below, and save the set (for example as "Fatigue") so next week's export is one click.
5. Breakdown: use the Breakdown menu, "By time" > "Week".
6. Export: the export or download option above the table (in many accounts Reports > "Export table data"), CSV or XLSX.

Meta's help page on exporting: https://www.facebook.com/business/help/205067636197240

Column names in the file can differ slightly from the names on screen. That is fine: map them by meaning.

## File 1. Ads by week (needed)

**Tab and breakdown:** Ads, Breakdown > By time > Week
**Period:** the last 8 full weeks
**Columns the skill uses:**

| Column on screen | Why |
|---|---|
| Reporting starts, Reporting ends | which week each row is; full weeks only |
| Campaign name, Ad set name, Ad name | the same ad in the same ad set is compared with itself |
| Attribution setting | results of different settings are never added |
| Result indicator | which event is counted as a result (not necessarily what the ad set optimises for) |
| Amount spent | yardstick, which ads to check, extra cost |
| Impressions | link CTR, minimum 1,000 per period |
| Reach | only to read frequency; never added across weeks |
| Frequency | the frequency comparison, valid only for the week it was exported for |
| CPM (cost per 1,000 impressions) | supporting evidence |
| Link clicks | link CTR, minimum 30 per period |
| CTR (link click-through rate) | cross-check; the skill recomputes it from link clicks and impressions |
| Results, Cost per result | baseline cost per result, extra cost |

**If the weekly breakdown is not offered:** export the Ads tab once per week instead, 8 exports, each with one Monday-to-Sunday date range and the same columns.

## File 2. Ads for exactly the two baseline weeks (optional)

**Tab and breakdown:** Ads, no breakdown
**Period:** exactly the ad's first two full weeks in file 1 (for ads that all started together, one export covers them all)
**Columns:** the same as file 1

Why: Meta measures reach and frequency for the exact window of the export. A two-week export gives one honest baseline frequency, so the check needs one comparison instead of two. Two weekly frequencies can never be added or averaged into it.

## Sanity checks before the check

- One currency in the file.
- Every row is a full week (7 days); drop a partial last week.
- The same columns in all 8 exports when they come one per week.
- "Results" rows can mix events or attribution settings; never add them together.
- If an ad set or ad you expect is missing, say which, before the verdicts.
