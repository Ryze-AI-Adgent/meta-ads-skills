# Ryze AI connector

This plugin connects Claude Code to Ryze AI at `https://connector.get-ryze.ai/mcp`. Ask Claude for live data from the accounts you connect, including Meta Ads and Google Ads. Ryze supports 50+ integrations and up to 20 workspaces per connection. The hosted connector also works with ChatGPT and Grok.

## Connect

At the Claude Code prompt, run `/plugin install ryze-connector@meta-ads-skills` after adding this repository’s marketplace. In Claude.ai or Claude Desktop, add the same URL under **Connectors → Add custom connector**. Connect your accounts in Ryze and start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=connector_readme_claude)

## Permissions

Set write and delete tools in Claude to **Needs approval**. The Meta Ads skills may pause an ad or ad set or change a budget only after you confirm that exact change. Scheduled checks use read tools only. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ads-skills&utm_content=connector_readme_permissions)
