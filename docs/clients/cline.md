# Cline

Cline supports remote MCP servers over Streamable HTTP in its IDE extensions and CLI.

## Requirements

- The Cline extension or CLI.
- OAuth: Cline's remote-server page mentions OAuth only as an **Authorize OAuth** action in the CLI MCP wizard ("run or rerun browser authorization for a remote server"). OAuth in the IDE extension and its loopback callback ports are not documented on the pages checked. (Earlier research reported callback ports 1456 to 1461; no Cline page or search result confirmed it, so treat it as unverified. If your firewall blocks local ports, allow loopback in that range.)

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

Not covered on the pages checked. Fallback: paste `SKILL.md` content into Cline's custom instructions or a rules file.

## Troubleshooting

- **Server connects but returns errors:** confirm `type` is `streamableHttp`.
- **No OAuth action:** update Cline, or try the CLI.
- **Tools not shown:** toggle the server off and on, then check the server list for errors.

Verified 2026-12-15 against https://docs.cline.bot/mcp/connecting-to-a-remote-server
Verified 2026-12-15 against https://docs.cline.bot/mcp/mcp-overview
