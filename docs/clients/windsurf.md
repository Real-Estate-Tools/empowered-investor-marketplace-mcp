# Windsurf and Devin CLI

Windsurf's MCP documentation now lives in the Devin docs (docs.windsurf.com redirects to docs.devin.ai). The Devin docs say "Devin Local supports the `stdio`, `Streamable HTTP`, and `SSE` transports, plus OAuth for remote servers", so EIM's remote OAuth sign-in is supported. A browser on the same computer is needed.

## Connect

Config files documented by Devin:

| Scope | File |
| --- | --- |
| Project (shared) | `.devin/mcp_config.json` |
| Project (local override, gitignored) | `.devin/mcp_config.local.json` |
| User | `~/.config/devin/mcp_config.json` |

Use the MCP settings in the app to add a remote server with the URL below. If you edit the file yourself, the remote URL key for Windsurf's file is `serverUrl` (`url` is also accepted):

```json
{
  "mcpServers": {
    "eim": {
      "serverUrl": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Do not add a `transport` key. Unverified: the Devin page fetched on 2026-12-15 does not print a remote-server JSON example, so the `serverUrl` and `url` key names come from earlier research and not from that page. If the server does not load, use the in-app MCP settings or `devin mcp add eim https://empoweredinvestormarketplace.com/app/mcp` (command from the earlier check of docs.devin.ai/cli, not re-fetched).

## Sign In

When the server shows **Needs authentication**, click **Authenticate** (or run `devin mcp login eim`). A browser opens at EIM: log in or sign up for a free investor account and click **Approve**. If stored credentials expire, the same state returns and **Authenticate** repeats the flow.

## Skills

Skills live in folders with a `SKILL.md`: `.devin/skills/<name>/` (workspace) or `~/.config/devin/skills/<name>/` (global). Copy the four `eim-*` folders into one of them.

## Troubleshooting

- **No MCP settings in your build:** your Windsurf version may predate the Devin Desktop change; update it.
- **Tool approval prompts:** the agent asks before calling MCP tools by default.

Verified 2026-12-15 against https://docs.devin.ai/desktop/cascade/mcp (redirect target of docs.windsurf.com/windsurf/cascade/mcp)
