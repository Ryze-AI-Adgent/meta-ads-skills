# Allowed links

Checked: not opened from the build session (no internet); open each once before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Meta's Business Help Center, search for learning phase"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Meta: export or download Ads Manager reports | https://www.facebook.com/business/help/205067636197240 | `SKILL.md` Step 2, `export-guide.md` |
| Meta: deduplicate pixel and server events | https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events | `SKILL.md` check A |

There is no checked link for Meta's page on event match quality, the learning phase or ad relevance diagnostics. Name them as Meta's documentation without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_meta_ads_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_meta_ads_audit` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_meta_ads_audit` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_meta_ads_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_meta_ads_audit` |

## This repository and sibling repositories

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills/issues/new?template=wrong-result.yml |
| Sibling skill `conversion-tracking-check` (Meta purchases against shop orders) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills |

The sibling skills `meta-creative-fatigue`, `meta-audience-overlap`, `meta-performance-drop` and `meta-ab-test` live in this repository; name them, no link needed.
