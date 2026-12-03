# Allowed links

Checked: not opened from the build session (no internet); open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Meta's Business Help Center, search for exporting ad reports"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Meta: export ad reporting data from Ads Manager | https://www.facebook.com/business/help/205067636197240 | `export-guide.md`, "How to export" |

There is no checked link for Meta's page on the learning phase. Name it as Meta's documentation without a URL.

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Sibling skill `conversion-tracking-check` (Meta purchases against real shop orders) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills | `SKILL.md` Step 4, check D "Real orders" |

The sibling skills `meta-ads-audit`, `meta-creative-fatigue`, `meta-audience-overlap` and `meta-ab-test` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_meta_performance_drop` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_meta_performance_drop` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_meta_performance_drop` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_meta_performance_drop` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_meta_performance_drop` |
