# Meta Ads A/B test readout

Codex ran `meta-ab-test` on the [sample exports](README.md) on 1 December 2026. All data is synthetic.

**Hook A - UGC won the creative test.** The landing page test has no winner yet. The ad comparison inside Broad - Advantage+ did not use a split test.

Both formal tests ran 2-15 November 2026 with one ad set per variant, the same budgets and Meta’s A/B split. Both used purchases and 7-day click or 1-day view. The 14-day tests are past the one-day conversion lag given in the request.

| Test and variant | Spend | Purchases | Cost per purchase | Link CTR | Purchases per link click |
|---|---:|---:|---:|---:|---:|
| Hook A - UGC | €1,400 | 74 | €18.92 | 1.50% | 3.52% |
| Hook B - Studio | €1,400 | 46 | €30.43 | 1.20% | 2.88% |
| LP A - product page | €1,000 | 41 | €24.39 | 1.50% | 3.04% |
| LP B - quiz page | €1,000 | 36 | €27.78 | 1.49% | 2.65% |
| Carousel - bestsellers | €900 | 40 | €22.50 | 1.29% | 3.64% |
| Video - unboxing | €300 | 9 | €33.33 | 1.10% | 2.73% |

The test compares purchases per euro. With A’s spend share p and the total purchase count R, z = (A purchases − R × p) ÷ √(R × p × (1 − p)). For the cost ratio B/A, the approximate 95% interval is exp(ln(ratio) ± 1.96 × √(1/A purchases + 1/B purchases)).

- **Hooks.** z = 2.56. Hook B cost 1.61× as much per purchase as Hook A. The 95% range is 1.11× to 2.32×, or about 11% to 132% more. Keep Hook A for this audience. Review Hook B in **Ads Manager → Creative test - hooks → Ad sets** before pausing it.
- **Landing pages.** z = 0.57. The 95% range of 0.73× to 1.78× includes equal cost. Detecting the observed 14% difference would take about 930 purchases per variant using 2 × (2.80 ÷ ln(cost ratio))². About 890 more purchases per variant means **roughly 350 more days** at the slower variant’s pace. Keep the simpler page and test a larger change.
- **Two ads in one ad set.** Meta gave the carousel 75% of the spend. Use the rows as a clue and set up a split test before choosing between them. For a cost ratio of 1.50, about 96 purchases per variant at €22.50 per purchase imply about €2,160 per variant.

Meta’s own confidence figure and day-by-day rows were unavailable.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=example_meta_ab_test) I can pause Hook B - Studio after you confirm that exact ad set.
