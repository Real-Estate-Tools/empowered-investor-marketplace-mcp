# Cline

Cline supports remote MCP servers over Streamable HTTP in its IDE extensions and CLI.

## Requirements

- The Cline extension or CLI. Plan limits: none documented on the page checked.
- OAuth: the docs mention OAuth only as an "Authorize OAuth" action in the CLI MCP wizard ("run or rerun browser authorization for a remote server"). OAuth in the IDE extension, redirect handling and dynamic registration are not confirmed in official docs as of 2026-12-13.

## Connect

IDE extension: click the MCP Servers icon in the Cline toolbar, open the **Remote Servers** tab, enter a unique name (`eim`) and the URL `https://empoweredinvestormarketplace.com/app/mcp`, choose **Streamable HTTP**, and click **Add Server**.

Or edit the settings file (CLI default `~/.cline/data/settings/cline_mcp_settings.json`, override with `CLINE_MCP_SETTINGS_PATH`):

```json
{
  "mcpServers": {
    "eim": {
      "type": "streamableHttp",
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Set `type` explicitly: omitting it defaults to the legacy SSE transport, which EIM does not serve.

## Sign In

Use **Authorize OAuth** on the server (CLI wizard). A browser opens at EIM: log in or sign up for a free investor account, then click **Approve**. If your build shows no such action, OAuth for this connector is unconfirmed for your version.

## Skills

Skills and rules for Cline are not covered on the page checked and not confirmed. Fallback: paste `SKILL.md` content into Cline's custom instructions or a rules file.

## Troubleshooting

- **Server connects but returns errors:** confirm `type` is `streamableHttp`.
- **No OAuth action:** update Cline, or try the CLI.
- **Tools not shown:** toggle the server off and on, then check the server list for errors.

Last checked against official docs: 2026-12-13
Sources: [Connecting to a remote server](https://docs.cline.bot/mcp/connecting-to-a-remote-server)
