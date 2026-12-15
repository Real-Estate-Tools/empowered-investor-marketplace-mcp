# Kiro

Kiro runs the browser OAuth flow automatically for remote servers that require it, and most servers use Dynamic Client Registration, so EIM needs no extra configuration.

## Connect

Config files: workspace `.kiro/settings/mcp.json` or user `~/.kiro/settings/mcp.json` (workspace wins over user).

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

`url` must be HTTPS. Optional keys documented: `headers`, `oauth`, `oauthScopes`, `disabled`, `autoApprove`, `disabledTools`. Do not set `oauth.clientId` for EIM.

## Sign In

Kiro opens a browser at EIM: log in or sign up for a free investor account and click **Approve**. Kiro Web and Mobile sessions do not use the `oauth` settings (they connect remote servers with `headers`), so EIM works in the Kiro IDE and CLI, not in those sessions.

## Skills

Not covered on the page checked.

Verified 2026-12-15 against https://kiro.dev/docs/mcp/configuration/
