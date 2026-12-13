# Cursor

Cursor reads remote MCP servers from `mcp.json`.

## Requirements

- Cursor desktop. Plan limits for MCP are not confirmed in official docs as of 2026-12-13.
- A browser on the same computer for the OAuth callback.
- Documentation caveat: cursor.com/docs/mcp redirects to a different host (docs.grok.com) that could not be fetched during this check. The details below come from search results of Cursor's official MCP pages and were not read in full. Re-verify before relying on them.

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

For a remote server, `url` alone is enough to start an OAuth flow. Do not add an `auth` block; that is only for providers without dynamic registration. Enable the server in Cursor Settings > MCP if it is off.

## Sign In

Cursor shows a connect or login action on the server. A browser opens at EIM: log in or sign up for a free investor account, then click **Approve**. Tokens refresh silently.

## Skills

Cursor's skills support and folder location are not confirmed in official docs as of 2026-12-13. Fallback: copy the content of a `SKILL.md` into a project rule (Cursor Rules) or User Rules.

## Troubleshooting

- **Connection failure:** check the URL, then restart Cursor to retry the OAuth flow.
- **Callback differs by install:** Cursor's redirect has varied between a `cursor://` URI and `http://localhost:8787/callback`, according to its forum. EIM accepts these automatically through dynamic registration; nothing to configure.
- **Server toggled off:** enable it in Settings > MCP.

Last checked against official docs: 2026-12-13 (partial, see caveat)
Sources: [Cursor MCP docs](https://cursor.com/docs/mcp) (redirects; not fully readable), [Cursor forum: OAuth redirect URI change](https://forum.cursor.com/t/oauth-redirect-uri-changed-from-cursor-to-http-localhost-for-streamable-http-mcp/165019)
