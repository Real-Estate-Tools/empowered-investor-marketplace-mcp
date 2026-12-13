# JetBrains (AI Assistant and Junie)

## Requirements and Status

JetBrains AI Assistant (2026.3 docs) supports Streamable HTTP MCP servers configured with a `url`. **The official AI Assistant MCP page does not mention OAuth**, so OAuth sign-in to EIM is not confirmed in official docs as of 2026-12-13. Junie's own MCP settings (config file and OAuth) are also not confirmed; the AI Assistant page lists Junie only as an external client that can be auto-configured to use the IDE's built-in MCP server.

Because EIM requires OAuth and has no API keys, treat JetBrains as unconfirmed. If your build shows no sign-in flow after adding the server, EIM will not work there. Do not use a static token workaround; EIM does not issue API keys. A stdio bridge such as `mcp-remote` is described by third parties only and is not endorsed here.

## Connect

Settings > Tools > AI Assistant > Model Context Protocol (MCP) > **Add**. Choose the Streamable HTTP connection type, paste the JSON, set the level (global or project), click **OK** then **Apply**:

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

The URL must be the Streamable HTTP endpoint (a URL ending in `/sse` selects the legacy transport).

## Sign In

If your version starts an OAuth flow, a browser opens at EIM: log in or sign up for a free investor account and click **Approve**. Whether it does is not confirmed.

## Skills

Not confirmed. Fallback: paste `SKILL.md` content into AI Assistant or Junie project guidelines/custom instructions.

## Troubleshooting

- **Server shows an auth error:** your build may not support remote OAuth; use another client from the table in [README.md](README.md).
- **Connection fails:** check the URL has no `/sse` suffix.
- **Junie:** check JetBrains' Junie docs for its current MCP settings.

Last checked against official docs: 2026-12-13
Sources: [AI Assistant: MCP](https://www.jetbrains.com/help/ai-assistant/mcp.html)
