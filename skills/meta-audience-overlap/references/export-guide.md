# Export guide

Checked: the menu paths below were written from Meta's help pages and third-party guides, not clicked through in a live account. Meta changes menus. If the user's screen differs, describe what the file must contain.

Use the same complete weeks for everything: the last 4 complete weeks, Monday to Sunday (up to 8 is fine).

## 1. Audience settings of each ad set

**File:** one screenshot per active ad set, or one list typed as text (CSV, a table or plain lines)
**Path:** Ads Manager > Ad sets tab > tick the ad set > Edit > the Audience section. Take the screenshot with every part of the section open: custom audiences included and excluded, locations, age, gender, detailed targeting, and whether Advantage+ audience is on.
**Columns of a typed list:** `Ad set name`, `Campaign name`, `Included audiences`, `Excluded audiences`, `Lookalike source and size`, `Detailed targeting`, `Age`, `Gender`, `Locations`, `Optimisation event`, `Advantage+ audience`
**Also needed:** the names of the custom and lookalike audiences in the account (the Audiences page lists them), so the skill can see an audience that exists but is excluded nowhere. For each lookalike, its source, country and size as shown in its settings.
**Required:** yes. Without it the skill names no pair.

A typed list is one file instead of one screenshot per ad set. Names must match the ad set names in file 2 exactly.

## 2. Ad sets by week

**File:** ad set table with a weekly breakdown
**Path:** Ads Manager > Ad sets tab, date range = the full weeks, Breakdown > By time > Week, then export the table as CSV. If the weekly breakdown is not offered, export the Ad sets tab once per week (one Monday-to-Sunday range per export).
**Columns the skill uses:** `Reporting starts`, `Reporting ends`, `Campaign name`, `Ad set name`, `Amount spent`, `Impressions`, `Reach`, `Frequency`, `CPM (cost per 1,000 impressions)`, `Results`, `Result indicator`
**Required:** yes for delivery signs

Column names in the CSV can differ slightly from the names on screen; map them by meaning. Reach and frequency are valid only for the exact week they were exported for; never add or average them across weeks.

Help: https://www.facebook.com/business/help/1798966537090251 (breakdowns) and https://www.facebook.com/business/help/205067636197240 (export table data).

## 3. Meta's overlap figure (optional)

**What:** if the user can open Meta's audience overlap tool, the overlap figure for each likely pair the skill named (a screenshot or the number typed in).
**Path:** not given. Whether the tool is still available, and where, is not verified. If the user cannot find it, continue without it: the pairs stay "likely" or "possible".

## 4. Sanity checks before the analysis

- Both files cover the same ad sets; say which ad sets are missing from either.
- The weeks are complete and the same for every ad set; an ad set that did not run in some weeks is left out of check B.
- One currency.
- `Results` can mix events between ad sets; compare results only within one ad set and one result indicator.
