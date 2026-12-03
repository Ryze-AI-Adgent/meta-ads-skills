# Meta Ads audience overlap

Codex ran `meta-audience-overlap` on the [sample exports](README.md) on 1 December 2026. All data is synthetic.

**Check the two purchaser lookalikes first.** They share a source and country, and their CPMs rose 20% or more while the control barely moved. The pair spent **€2,800** in the latest 14 days. The overlap percentage is unknown.

I compared 26 October-8 November with 9-22 November 2026. Broad - Advantage+ audience is the control. It had the highest spend among ad sets outside the likely pairs and spent €1,800 in each half. Its CPM rose from €9.00 to €9.10 (+1.1%). CPM is spend ÷ impressions × 1,000 per period. Frequency is shown as exported each week.

| Ad set | CPM by half | Weekly frequency |
|---|---|---|
| LAL 1% purchasers | €11.00 → €13.50 (+22.7%) | 1.40, 1.48, 1.62, 1.75 |
| LAL 3% purchasers | €11.50 → €13.80 (+20.0%) | 1.35, 1.42, 1.55, 1.68 |
| Interests - Yoga | €10.41 → €10.44 (+0.4%) | 1.50, 1.52, 1.51, 1.53 |
| Interests - Pilates | €10.60 → €10.57 (−0.3%) | 1.55, 1.54, 1.56, 1.55 |
| Site visitors 30d | €18.05 → €18.20 (+0.8%) | 2.60, 2.62, 2.65, 2.66 |

| Pair or audience | Evidence | Spend, 14 days / 28 days | Action |
|---|---|---:|---|
| LAL 1% purchasers and LAL 3% purchasers | Likely overlap. Same buyer list and country. Spend held flat. CPM rose 21.6 and 18.9 percentage points more than the control. Frequency rose in both. | €2,800 / €5,600 | In **Ads Manager → Audiences**, check whether the 3% audience excludes the 1% band. If the audiences are nested, consider keeping one size or merging the ad sets. |
| Site visitors 30d and recent buyers | The visitor audience has no exclusions and Purchasers 30d exists. | €450 / €900 | In **Ads Manager → Site visitors 30d → Audience**, consider excluding Purchasers 30d if you do not want repeat sales. |
| Interests - Yoga and Interests - Pilates | Possible overlap. They share the Yoga interest, age, gender and country. CPM moved less than the control in both. | €1,100 / €2,200 | Keep both for now. Check Meta's overlap figure if it becomes available. |

The spend figures show what went through those ad sets. If you merge the lookalikes, check CPM, frequency and cost per purchase after 7 to 14 days. Allow for a return to the learning phase.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=example_meta_audience_overlap) I can pull the next two weeks of CPM and frequency for the lookalikes and their control.
