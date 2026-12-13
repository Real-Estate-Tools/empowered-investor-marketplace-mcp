# Zed

Zed connects to remote MCP servers as context servers and supports the standard MCP OAuth flow.

## Requirements

- A current Zed release. Plan limits: none documented on the page checked.
- A browser on the same computer.

## Connect

UI: Settings > AI > MCP Servers, click **Add Server**, choose **Add Remote Server**. Or add to your settings file under `context_servers`:

```json
{
  "context_servers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Do not add an `Authorization` header: Zed only starts OAuth when no `Authorization` header is configured.

## Sign In

Zed prompts you to sign in using the standard MCP OAuth flow. A browser opens at EIM: log in or sign up for a free investor account and click **Approve**. The dot next to the server name turns green with "Server is active" when it works.

Per-tool permissions use keys like `mcp:eim:create_hot_sheet`, which you can use to require confirmation for the write tools.

## Skills

Agent Skills support is not confirmed in the page checked. Fallback: paste the content of a `SKILL.md` into Zed's Rules.

## Troubleshooting

- **No sign-in prompt:** remove any `headers` entry from the server.
- **Server dot not green:** hover for the tooltip; check the URL.
- **Tools list stale:** Zed reloads tools on `notifications/tools/list_changed`; otherwise restart the server from the settings panel.

Last checked against official docs: 2026-12-13
Sources: [Zed MCP](https://zed.dev/docs/ai/mcp)
