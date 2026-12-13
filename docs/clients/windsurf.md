# Windsurf

## Requirements and Status

Windsurf's documentation has moved. docs.windsurf.com/windsurf/cascade/mcp now redirects to Devin Desktop docs (docs.devin.ai), and the page found does not contain a dedicated Windsurf MCP section. The classic Windsurf file `~/.codeium/windsurf/mcp_config.json` and its `serverUrl` field are not confirmed in official docs as of 2026-12-13. Use the in-app MCP settings in your Windsurf build where available, and treat the details below as the documented Devin format, which the Devin docs say Windsurf shares an OAuth client model with ("Each MCP client (Windsurf, Claude Code, Devin CLI) maintains its own OAuth session").

OAuth for remote servers is documented as supported in the Devin docs. Whether your installed Windsurf version supports it was not confirmed.

## Connect

Devin documents these MCP config files: project `.devin/mcp_config.json`, local override `.devin/mcp_config.local.json`, user `~/.config/devin/mcp_config.json`. Format:

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp",
      "transport": "http"
    }
  }
}
```

CLI equivalent: `devin mcp add eim https://empoweredinvestormarketplace.com/app/mcp`. Use the field names your Windsurf build documents if they differ; do not assume `serverUrl`.

## Sign In

If the server shows "Needs authentication", click **Authenticate** (or run `devin mcp login eim`). A browser opens at EIM: log in or sign up for a free investor account and click **Approve**. Tokens are stored locally and refreshed.

## Skills

The Devin docs say the legacy `.windsurf/skills/` folder is still read, and that skills live in `.devin/skills/` (workspace) or `~/.config/devin/skills/` (global). Windsurf rules in `.windsurf/rules/*.md` are also imported. Copy the four `eim-*` skill folders into one of those locations, or paste `SKILL.md` content into a rule.

## Troubleshooting

- **No MCP settings in your build:** your Windsurf version may predate or follow the Devin Desktop change; check its in-app help.
- **Needs authentication after expiry:** click **Authenticate** to clear and redo the flow.
- **Tool approval prompts:** the agent asks before calling MCP tools by default.

Last checked against official docs: 2026-12-13 (Windsurf-specific details unconfirmed)
Sources: [Cascade MCP (Devin Desktop)](https://docs.devin.ai/desktop/cascade/mcp), [Devin MCP configuration](https://docs.devin.ai/cli/extensibility/mcp/configuration.md)
