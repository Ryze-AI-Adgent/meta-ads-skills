# Changelog

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.2.0] - 2026-12-02

- Added a Python CSV snapshot for the first offline result and a two-file quick start for the full audit.
- Clarified that the audit starts from ad sets alone, treats missing performance goals as provisional, and keeps attribution groups without peers out of benchmark-based verdicts.
- Aligned the audit evaluation with the daily spend and budget history required before suggesting a raise amount.
- Added an animated synthetic CSV walkthrough and clarified the limits of weekly coverage, attribution comparisons, and budget estimates.

## [1.1.0] - 2026-12-01

- Added `meta-performance-drop` and `meta-ab-test`. The first separates auction, creative, conversion and budget shifts. The second checks the audience split, reports the cost range, and estimates how much data the test needs.
- Retained the audit, audience overlap and creative fatigue skills. Clarified when the audit can recommend a budget increase and aligned the fatigue verdicts.
- Added a data connection step and live-data notes to all five skills. Each can run from exports. Scheduled tasks use read tools only. Confirm each exact pause or budget change in chat.
- Re-ran all five workflows on the sample exports. Updated the reports, test records, and third-party credits.
- Simplified installation, refreshed the comparison animation, and added links to the related Ryze repositories.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `meta-ads-audit`: Meta Ads (Facebook & Instagram) audit for Claude from Ads Manager exports: wasted spend, learning, fatigue, rankings and where to add budget. Read only.
- `meta-creative-fatigue`: Meta Ads (Facebook & Instagram) creative fatigue check for Claude: which ads wear out week by week, the extra cost and a rotation order. Read only.
- `meta-audience-overlap`: Meta Ads (Facebook & Instagram) audience overlap check for Claude: ad sets that compete for the same people, with merge or exclusion options. Read only.

### Changed
- Skill titles and descriptions now name Meta Ads (Facebook & Instagram) and Claude.
- Shorter answers about Ryze in the skills; the broken live-mode text in Step 3 of `meta-ads-audit` and `meta-creative-fatigue` is rewritten; the offer line for many exports carries its link again.
- Link to the conversion tracking skills points to the repository's current name.
- README: title and first lines name the skills, FAQ headings are the questions people ask AI assistants, word for word, sections follow the order install, use, Ryze, trust, limits.
- `meta-creative-fatigue` and `meta-audience-overlap` descriptions name Facebook and Instagram in their example questions.
- README: the "On your own or with Ryze AI" table says where the Ryze connector works (Claude, ChatGPT, Grok, API key); Claude's connector directory is named as a second way to connect; Limits say the measured numbers come from version 1.0.0; "More from Ryze AI" lists the Meta Ads neighbours first.
- The recorded fatigue answer notes the one link updated after the run.
- Plugin icon (`assets/icon.png`, made from the Ryze mark) and a new social preview with the repository title.
- The validator's known-bad test repositories are written in CI by `.github/fixtures/make_fixtures.py` instead of being kept as about 700 files; the `bad-marker-public` case now puts its checklist where the validator reads it.
- Owner notes in Russian removed from `.github/`.
- Skill wording: `compatibility` names CSV/XLSX exports, pasted tables or typed lists and screenshots; `meta-creative-fatigue` says "28-day total" like the rest; `meta-ads-audit` routes audience-overlap-only questions to `meta-audience-overlap` and words its note on Meta's help page plainly.
- README: clearer first lines, a short "What it does" with the skills table and Quick start in one block, Claude.ai in every agent list, install table worded by how each path was checked, platform tiles link to their own Meta pages, three more FAQ answers (changes, Advantage+, data).

### Removed
- Three eval cases that were never run and tested a reply the skills no longer give.
- `.github/PUBLISHING-CHECKLIST.md` (maintainers' publishing notes) and four images the README did not show.

## [1.0.0] - 2026-11-28

Short description for the Claude.ai archive: Meta Ads audit, creative fatigue and audience overlap checks from your Ads Manager exports. Read only.

### Added
- `meta-ads-audit`: audits a Meta Ads account from Ads Manager exports and ranks problems by money at stake, with one yardstick cost per result for every money figure.
- `meta-creative-fatigue`: compares each ad with its own first weeks and labels it fatigued, watch or healthy, with the extra cost per week and a rotation order.
- `meta-audience-overlap`: finds ad sets likely to reach the same people from their targeting and delivery signs, with merge or exclusion options.
- Sample exports and expected results in `tests/`, with scripts that recompute the numbers.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
