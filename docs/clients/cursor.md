# Cursor

Cursor reads remote MCP servers from `mcp.json`.

## Requirements

- Cursor desktop. A browser on the same computer for the OAuth callback.
- cursor.com/docs/mcp redirects to docs.grok.com/build/agents-window/mcp (a "Grok Build" branded page that documents the same `.cursor/mcp.json` and `~/.cursor/mcp.json` files). That page was read in full for this guide.

## Connect

Project file `.cursor/mcp.json` (this repo ships one) or global `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

A remote server takes a `url` (and optional `headers`). Do not add an `auth` block with `CLIENT_ID`: the docs say that is only for providers that give you a fixed client ID, need a whitelisted redirect URL or lack dynamic client registration. EIM supports dynamic registration. Enable the server in Cursor Settings > MCP if it is off.

## Sign In

Cursor shows a connect or login action on the server. A browser opens at EIM: log in or sign up for a free investor account, then click **Approve**. The desktop app's redirect URL is `http://localhost:8787/callback` (web and cloud agents use `https://www.cursor.com/agents/mcp/oauth/callback`). EIM accepts these through dynamic registration; nothing to configure.

## Skills

The page fetched does not mention Agent Skills or their folder, so a Cursor skills location is not confirmed here. Fallback: copy the content of a `SKILL.md` into a project rule or User Rules.

## Troubleshooting

- **Connection failure:** check the URL, then restart Cursor to retry the OAuth flow.
- **Callback differs by install:** Cursor's redirect has varied between a `cursor://` URI and `http://localhost:8787/callback` (Cursor forum: OAuth redirect URI changed from cursor:// to http://localhost). Port 8787 must be free.
- **Server toggled off:** enable it in Settings > MCP.

Verified 2026-12-15 against https://docs.grok.com/build/agents-window/mcp (redirect target of https://cursor.com/docs/mcp)
