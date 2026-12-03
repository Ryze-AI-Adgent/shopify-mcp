# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. The plugin stores the server address.

Ryze AI connects Claude to your marketing accounts by MCP. Through the connector you can ask about your Shopify orders, products and stock, and about connected ad accounts. Add older order exports for history beyond the live window. The tools you see are the ones for the platforms connected in the Ryze workspaces you pick.

## Install

After adding this repository's marketplace, run this in Claude Code:

```
/plugin install ryze-connector@shopify-mcp
```

In Claude.ai or Claude Desktop, add the Ryze URL as a custom connector under **Customize > Connectors**, then select and authorize the relevant Ryze workspace. See the provider's setup steps. [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=connector_readme_claude)

Then connect Shopify inside Ryze and start a new chat. If you connect another platform later, start a new chat so the new tools show up.

The local check covered the Claude Code skills plugin and synthetic CSV reports. Hosted authorization, live reads and account actions were outside that check.

## Permissions

The Shopify skills in this repository change nothing in your store. An ad for a confirmed sold-out product can only be paused if the matching ad tool and account permission are available and you confirm the exact ads. Keep tool approval on in your agent; in Claude, set write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-shopify-mcp&utm_content=connector_readme_permissions)).

To remove the plugin: `/plugin uninstall ryze-connector@shopify-mcp`.