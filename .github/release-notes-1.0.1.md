# Meta Ads (Facebook & Instagram) Claude skills 1.0.1

## Highlights
- The three skills now name Meta Ads, Facebook, Instagram and Claude in their titles and descriptions, so your agent picks the right one when you ask about Facebook or Instagram ads.
- Shorter, clearer answers about Ryze AI inside the skills, and a rewritten live-data step in `meta-ads-audit` and `meta-creative-fatigue`.
- The README FAQ answers the questions people ask AI assistants about Meta ads and Claude, word for word.

## Fixes
- The link to the conversion tracking skills points to the repository's current name.
- Plugin icon added for Claude Code.

## Upgrade notes
- Claude Code plugin: `/plugin marketplace update meta-ads-skills`, then `claude plugin update meta-ads@meta-ads-skills`.
- `npx skills`: run `npx skills update`.
- Gemini CLI: `gemini extensions update meta-ads-skills`.
- Claude.ai: upload the new `meta-ads-audit.zip`, `meta-creative-fatigue.zip` and `meta-audience-overlap.zip` attached to this release.

The checks and thresholds are the same as in 1.0.0; the recorded test runs are from 1.0.0. Full list of changes: [CHANGELOG.md](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills/blob/main/.github/CHANGELOG.md).

Connect [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=release&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=release_notes_1_0_1) and Claude reads your Facebook and Instagram campaigns itself, with no exports.
