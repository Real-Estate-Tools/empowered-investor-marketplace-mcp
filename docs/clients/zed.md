# Zed

Zed connects to remote MCP servers as context servers and supports the standard MCP OAuth flow.

## Requirements

- A current Zed release and a browser on the same computer.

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

Do not add an `Authorization` header: Zed only starts OAuth when none is configured.

## Sign In

Zed prompts you to sign in with the standard MCP OAuth flow. A browser opens at EIM: log in or sign up for a free investor account and click **Approve**. The dot next to the server name turns green with "Server is active" when it works.

Client registration: Zed's own docs do not name Client ID Metadata Documents (CIMD). A third-party compatibility page (Zuplo) says Zed prefers CIMD and falls back to dynamic registration and has no field for a pre-registered client ID. EIM supports both, so nothing needs configuring.

Per-tool permissions use keys like `mcp:eim:create_hot_sheet`, which you can use to require confirmation for the write tools.

## Skills

Agent Skills support is not confirmed. Fallback: paste the content of a `SKILL.md` into Zed's Rules.

## Troubleshooting

- **No sign-in prompt:** remove any `headers` entry from the server.
- **Server dot not green:** hover for the tooltip; check the URL.

Verified 2026-12-15 against https://zed.dev/docs/ai/mcp (via search result; page itself could not be fetched directly)
