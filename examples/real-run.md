# Meta Ads audit

Codex ran `meta-ads-audit` on the [sample exports](README.md) on 1 December 2026. All data is synthetic.

**About €1,673 of €12,315 in spend needs verification.** The biggest item is €620 with no purchases on Site visitors 180d - Feed. Check tracking and conversion lag before calling it waste. Confirm whether the €1,850 in landing-page-view spend serves the campaign’s goal.

## Scope and tracking

The audit covers 26 October to 22 November 2026. With no target cost supplied, the baseline is €9,925 ÷ 353 purchases = **€28.12 per purchase** on 7-day click or 1-day view. The export shows the result counted. Confirm each ad set’s performance goal in Ads Manager before using the baseline to make changes.

Add to cart 14d spent €540 for 27 purchases (€20 each) on 1-day click. Keep it separate. The shop order count, Events Manager data, and conversion lag were unavailable.

## Spend to verify

| Ad set or ad | Spend | Purchases | Cost per purchase | Amount to verify | Finding |
|---|---:|---:|---:|---:|---|
| Site visitors 180d - Feed | €620 | 0 | - | €620.00 | About 22 purchases expected at the baseline. Check tracking before pausing. |
| Lookalike 3% purchasers | €900 | 11 | €81.82 | €590.72 | Cost was 2.91× the baseline. Review before cutting or rebuilding. |
| Meme video - cat | €800 | 12 | €66.67 | €462.61 | Cost was 2.37× the baseline. Quality and conversion rate ranked below average. |

For high-cost rows, the amount is spend less purchases × €28.116147… . Count each row once. The conditional total is **€1,673.33**. Engagers 30d - Stories spent **€85** with no purchases but reached only 900 impressions. Review it separately.

Broad - Landing page views spent **€1,850** and recorded **4,100 landing page views**. Check the performance goal and whether this traffic was intentional before counting it as waste.

## Learning, creative and budget

- The five Prospecting - Interests ad sets are learning limited. They spent **€1,120** for 34 purchases, or **8.5 a week combined**. That suggests possible fragmentation. Verify the ad set performance goals and comparable attribution before considering a merge. €1,120 is the spend with unstable delivery.
- **Static - 20% off bundle is fatigued.** Link CTR fell from 1.80% and 1.75% to 1.05%. Frequency rose from 1.40 and 1.50 to 2.40. Cost per purchase rose from €20.00 to €38.89. Estimated extra cost is **€170 a week**.
- **Founder story video is on watch.** CTR fell from 1.50% and 1.48% to 1.05%. Frequency moved from 1.20 and 1.21 to 1.21. Cost per purchase rose from €25.00 to €30.00. Estimated extra cost is **€50 a week**.
- The other four ads in the weekly export are healthy by the fatigue rule. Weekly ad data covers three ad sets. The placement check needs a placement export.
- Advantage+ Audience - Broad averaged €100 per day against its current €100 daily budget. The last three weeks each cost **€16.28 per purchase**, below the €22.49 threshold. Check daily spend and budget history for headroom. Verify margins before expanding spend.

## First five actions

1. Open **Ads Manager → Ad sets → Broad - Landing page views**. Check the performance goal and confirm the business purpose.
2. Open **Events Manager** and check purchase events. Then open **Retargeting → Site visitors 180d - Feed** and reassess the €620.
3. Open **Prospecting - Lookalikes → Lookalike 3% purchasers**. Review targeting and cost per purchase before a cut or rebuild.
4. Open **Prospecting - Video → Ads → Meme video - cat**. Review the creative and compare its replacement’s cost and rankings.
5. Open **Prospecting - Lookalikes → Ads → Static - 20% off bundle**. Rotate in a fresh creative and compare the next full week’s clicks and frequency.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=example_meta_ads_audit) I can pull the next four weeks of spend and purchases for Site visitors 180d - Feed after you check tracking.
