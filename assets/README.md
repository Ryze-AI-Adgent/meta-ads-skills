# Images in this folder

This folder contains brand assets and the synthetic CSV audit walkthrough.

| File | What it is | Source |
|---|---|---|
| `ryze-logo-light.png`, `ryze-logo-dark.png` | Ryze mark, black for light theme, white for dark theme | Unchanged copies of `logo/light.png` and `logo/dark.png` from Ryze's public help-centre source, github.com/Ryze-AI-Adgent/mintlify-docs, commit eb9644b (2026-11-27), served at `help.get-ryze.ai` |
| `ryze-wordmark-light.png`, `ryze-wordmark-dark.png` | The Ryze mark plus the words "Ryze AI" | Made by a script from the two files above and the DejaVu Sans Bold font, no other drawing |
| `icon.png` (also `connector/.claude-plugin/icon.png`) | Plugin icon, 512 x 512 | The Ryze mark from `ryze-logo-dark.png`, scaled and centred on black by a script, no other drawing |
| `social-preview.png` | Social preview, 1280 x 640: "Meta Ads (Facebook & Instagram) Claude skills" and "Audit, creative fatigue and audience overlap, from your Ads Manager exports or live through Ryze AI" | Plain HTML text with `ryze-wordmark-light.png`, rendered by headless Chrome |
| `logos/*.svg`, `tiles/*.svg` | Platform and agent logos; tiles are the same logos in white on the brand colour | simple-icons 16.38.1 and, for Facebook, Instagram and Messenger, 13.21.0 (CC0-1.0), see `logos/SOURCE.txt` and `logos/SIMPLE-ICONS-LICENSE-CC0.md`. Brand marks remain trademarks of their owners |
| `features/offline-audit.gif` | Synthetic CSV audit walkthrough | Original graphics generated from the fixture with the [offline audit renderer](../.github/animation/render-offline-audit.py). See [the storyboard](features/offline-audit-storyboard.md) |

Permission to reuse the Ryze logo is not stated on the Ryze pages.
