# JetBrains (Junie and AI Assistant)

## Junie

Junie supports remote HTTP MCP servers with OAuth. Config files:

- Project: `.junie/mcp/mcp.json` (can be committed; keep secrets out).
- User: `~/.junie/mcp/mcp.json`.
- Air shared servers: `~/.jetbrains/mcp/mcp.json`. For remote HTTP servers in this file, omit `"type"` (do not use `"type": "remote"`).

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Remote servers that need OAuth show **Authorization required**. In the interactive Junie CLI, select the server, choose **Authorize** and finish the login in your browser. In ACP clients such as JetBrains Air, run `/mcp authorize eim` while Junie is idle. If a server needs a fixed redirect port, set `oauth.callbackPort`; EIM does not need one. At the EIM page, log in or sign up for a free investor account and click **Approve**.

## AI Assistant (IDE)

The official AI Assistant MCP page (2026.3 docs, checked 2026-12-13) supports Streamable HTTP servers configured with a `url` but does not mention OAuth, so EIM sign-in there is **not confirmed**. Settings > Tools > AI Assistant > Model Context Protocol (MCP) > **Add**, choose Streamable HTTP, paste the JSON above. A URL ending in `/sse` selects the legacy transport. If your build shows no sign-in flow, use Junie or another client from [README.md](README.md). EIM issues no API keys, so there is no token workaround.

## Skills

Not confirmed. Fallback: paste `SKILL.md` content into project guidelines or custom instructions.

Verified 2026-12-15 against https://junie.jetbrains.com/docs/junie-cli-mcp-configuration.html (Junie)
Verified 2026-12-15 against https://www.jetbrains.com/help/ai-assistant/mcp.html (AI Assistant, 2026-12-13 check, not re-fetched)
