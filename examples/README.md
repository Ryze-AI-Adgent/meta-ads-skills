# Examples

All data here is synthetic: invented shops in EUR, no real ad account.

| Skill | Request | Sample exports | Real answer |
|---|---|---|---|
| `meta-ads-audit` | "Audit my Meta ads. Exports attached: ad sets for the last 28 days and ads by week for 8 weeks. Where am I wasting money, are any ads fatigued, and where should I put more budget?" ([full prompt](../tests/meta-ads-audit/prompt.md)) | [ad sets, 28 days](data/adsets-28d.csv), [ads by week, 8 weeks](data/ads-weekly-8w.csv) | [real-run.md](real-run.md) |
| `meta-creative-fatigue` | "Which of my Meta ads are fatigued? Ads by week for 8 weeks attached." ([full prompt](../tests/meta-creative-fatigue/prompt.md)) | [ads by week, 8 weeks](data/ads-weekly-8w.csv) | [real-run-fatigue.md](real-run-fatigue.md) |
| `meta-audience-overlap` | "Are my Meta ad sets competing with each other? Targeting and weekly ad set data attached." ([full prompt](../tests/meta-audience-overlap/prompt.md)) | [targeting](data/overlap/adsets-targeting.csv), [ad sets by week](data/overlap/adsets-weekly.csv) | [real-run-overlap.md](real-run-overlap.md) |
| `meta-performance-drop` | "Why did my Meta cost per purchase go up? Ad sets by week for the last 4 weeks attached." ([full prompt](../tests/meta-performance-drop/prompt.md)) | [ad sets by week, 4 weeks](data/performance-drop/adsets-weekly-4w.csv) | [real-run-performance-drop.md](real-run-performance-drop.md) |
| `meta-ab-test` | "Did my Meta tests find a winner?" ([full prompt](../tests/meta-ab-test/prompt.md)) | [test ad sets](data/ab-test/test-adsets.csv), [ads in one ad set](data/ab-test/test-ads.csv) | [real-run-ab-test.md](real-run-ab-test.md) |

Codex ran all five skills on these exports on 1 December 2026. The reports use the sample prompts and data. For earlier runs and differences, see the per-skill records in [Tests](../tests/README.md).
