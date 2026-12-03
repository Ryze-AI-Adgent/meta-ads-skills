# Meta Ads performance drop

Codex ran `meta-performance-drop` on the [sample exports](README.md) on 1 December 2026. All data is synthetic.

**Cost per purchase rose from €20.24 to €29.55 (+46%).** Purchases fell from 336 to 264 as spend rose from €6,800 to €7,800. The change exceeds the skill’s normal-variation cutoff (z = −4.63). Higher auction costs on Broad - Advantage+ had the largest impact. The known budget increase explains about 12% of the rise.

I compared 26 October-8 November with 9-22 November 2026. Both periods use the same purchase event and 7-day click or 1-day view. The most recent week is past the one-day conversion lag given in the request.

With the old purchase rate, the recent period’s share of spend was p = €7,800 ÷ €14,600. Expected purchases were 600 × p = 320.5. The test is z = (observed − expected) ÷ √(600 × p × (1 − p)).

| Ad set | Spend | Purchases | Cost per purchase | z | CPM × / CTR × / conversion rate × | Main signal | Extra cost at old rate |
|---|---:|---:|---:|---:|---|---|---:|
| Broad - Advantage+ | €4,000 → €4,000 | 200 → 148 | €20.00 → €27.03 | −2.79 | 1.35 / 1.00 / 1.00 | Auction | €1,040 |
| Lookalike 1% purchasers | €1,500 → €1,500 | 75 → 47 | €20.00 → €31.91 | −2.54 | 1.00 / 0.63 / 1.00 | Fewer clicks | €560 |
| Retargeting - site visitors 30d | €600 → €600 | 40 → 20 | €15.00 → €30.00 | −2.58 | 1.00 / 1.00 / 0.50 | After the click | €300 |
| Broad - Video | €400 → €1,400 | 12 → 42 | €33.33 → €33.33 | 0.00 | 1.00 / 1.00 / 1.00 | More spend at the same rate | €0 |
| Interests - Pilates | €300 → €300 | 9 → 7 | €33.33 → €42.86 | −0.50 | 1.00 / 0.96 / 0.81 | Within normal variation | - |

The three ad sets with a clear change account for an estimated **€1,900 extra**. For each, the estimate is recent spend less recent purchases × old cost per purchase.

**Budget mix added €1.07 per purchase (12%).** The recent spend would have bought 366 purchases at each ad set’s old rate, or €21.31 per purchase. Rate changes added **€8.23 (88%)**. On 9 November, Broad - Video’s daily budget rose from €29 to €100. That moved spend into a pricier ad set whose rate held steady.

1. In **Ads Manager → Broad - Advantage+**, review audience, exclusions and placements. Compare CPM next week.
2. In **Lookalike 1% purchasers → Ads**, run the creative fatigue check. CTR fell from 1.60% to 1.00% while weekly frequency rose from 1.40 to 2.30.
3. For **Retargeting - site visitors 30d**, check the landing page and checkout, then use `conversion-tracking-check` to compare shop orders with Meta results.
4. Confirm whether the spend increase on **Broad - Video** was intentional. Watch **Interests - Pilates** for another full week.

Shop orders and other edit dates were unavailable.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=example_meta_performance_drop) I can pull next week’s results to see whether Broad - Advantage+ CPM fell from €13.50.
