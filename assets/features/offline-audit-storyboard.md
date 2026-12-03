# Offline Meta Ads audit storyboard

The storyboard uses two synthetic CSVs. The same two panes stay on screen throughout. The left pane shows the inputs and the right pane shows the audit. Keep the **Synthetic data** label visible in every state.

| State | Inputs pane | Audit pane |
|---|---|---|
| Files ready | Show `adsets-28d.csv` and `ads-weekly-8w.csv` as two file cards. | Show an empty attachment area and the audit prompt. |
| Files attached | Move each file card into the attachment area. Keep the file names visible and mark each as attached. | Show both attachments above the prompt, “Use meta-ads-audit with these files only. Report purchase CPA by attribution setting.” |
| Audit started | Keep the attached state visible for both files. | Activate **Run audit**. Show a short running state without a time estimate. |
| Result ready | Keep both files visible. Note that weekly rows cover 3 of 13 ad sets. | Show **EUR 28.12 per purchase** and **EUR 9,925 / 353 purchases** under **7-day click or 1-day view**. In the next row show **1-day click** and its observed **EUR 540 / 27 purchases** alongside “Separate attribution window.” Mark the main CPA provisional pending confirmation of the performance goals. |

The [rendering source](../../.github/animation/render-offline-audit.py) uses Pillow and DejaVu Sans or Arial. From the repository root, run `python -B .github/animation/render-offline-audit.py` to recreate the GIF. The renderer calculates the displayed CPA from the synthetic CSV. It uses plain file cards and result rows with no product logos. Hold the final view long enough to read both attribution rows. The [Quick start](../../README.md#quick-start) provides the full prompt and the [audit reference](../../tests/meta-ads-audit/expected.md) shows the fixture calculations.
