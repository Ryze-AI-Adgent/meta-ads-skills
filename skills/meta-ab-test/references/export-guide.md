# Export guide

Checked: the menu names below come from the earlier skills of this series and from third-party guides. Meta's own help needs a login and was not opened from the build session, and the paths were not clicked through in a live account. If the user's screen differs, describe the table and file they need. If a path is wrong, please open a "Platform changed" issue.

## How to export (send this to the user)

1. Open Ads Manager and choose the ad account.
2. Set the date range (top right) to exactly the test dates: the day the test started to its last full day.
3. Open the **Ad sets** tab when the variants are ad sets (Meta's A/B test tool and duplicated ad sets), or the **Ads** tab when the variants are ads. Filter to the test campaign or tick the variants.
4. Columns: use the Columns menu, choose "Customize columns", tick the columns below, and save the set (for example as "Test readout") so the next test is one click.
5. No breakdown for file 1. For file 3, Breakdown > By time > Day.
6. Export: the export or download option above the table (in many accounts Reports > "Export table data"), CSV or XLSX.

Meta's help page on exporting: https://www.facebook.com/business/help/205067636197240

Column names in the file can differ slightly from the names on screen. That is fine: map them by meaning.

## File 1. The variants over the test dates (needed)

**Tab:** Ad sets (or Ads), no breakdown
**Period:** exactly the test dates
**Columns the skill uses:**

| Column on screen | Why |
|---|---|
| Reporting starts, Reporting ends | the test dates; every variant must share them |
| Campaign name, Ad set name (and Ad name for ads) | which variant and which test each row is |
| Attribution setting | variants with different settings are never compared |
| Result indicator | which event decides the test |
| Amount spent | results per unit of spend, ratio of cost per result |
| Impressions | link CTR |
| Link clicks | link CTR and conversion rate |
| Results, Cost per result | the verdict |
| Reach, Frequency, CPM (optional) | context only |

## File 2. Meta's own test result (optional)

If the test was made with Meta's A/B test tool, a screenshot of its result page (winner and Meta's confidence figure). The skill shows it next to its own verdict.

## File 3. The same rows by day (optional)

Shows whether one variant led all along or only on the last days.

## Sanity checks before the readout

- One currency in the file.
- Every variant has the same start and end date.
- One result indicator and one attribution setting per test.
- Say which rows belong to which test when one file holds several.
