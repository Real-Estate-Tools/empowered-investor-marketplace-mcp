# Client Compatibility

EIM is a remote Streamable HTTP MCP server at `https://empoweredinvestormarketplace.com/app/mcp` with OAuth 2.1 sign-in. Status below is from each vendor's official docs as of 2026-12-13. "Unconfirmed" means the official docs checked do not say.

| Client | How to connect | OAuth sign-in supported | Write tools | Skills support | Doc |
| --- | --- | --- | --- | --- | --- |
| Claude (web, desktop, mobile) | Customize > Connectors > Add custom connector | Yes (CIMD, DCR) | Yes; disable them for Research runs | Yes (upload zip) | [claude.md](claude.md) |
| Claude Code | `claude mcp add --transport http` or plugin from this repo | Yes (`/mcp`, `claude mcp login`) | Yes | Yes (plugin or `.claude/skills/`) | [claude-code.md](claude-code.md) |
| ChatGPT | Plugins > Add custom MCP server (web) | Yes (CIMD, DCR) | Yes, with confirmation; plan wording conflicts | Unconfirmed | [chatgpt.md](chatgpt.md) |
| OpenAI Codex | `codex mcp add eim --url ...` | Yes (`codex mcp login`) | Yes | Yes (`.agents/skills`) | [codex.md](codex.md) |
| Cursor | `.cursor/mcp.json` with `url` | Yes per search of official docs; docs page not fully readable | Yes | Unconfirmed | [cursor.md](cursor.md) |
| VS Code (GitHub Copilot) | Chat: Open Customizations > MCP Servers, or `.vscode/mcp.json` | Yes (CIMD, DCR) | Yes | Unconfirmed location | [vscode.md](vscode.md) |
| Gemini CLI | `gemini extensions install` or `gemini mcp add --transport http` | Yes (`/mcp auth`) | Yes | Yes (extension `skills/`) | [gemini-cli.md](gemini-cli.md) |
| Windsurf | Docs moved to Devin Desktop; `mcp_config.json` | Unconfirmed for Windsurf (documented for Devin) | Unconfirmed | Yes (`.windsurf/skills/` read; `.devin/skills/`) | [windsurf.md](windsurf.md) |
| Cline | Remote Servers tab or `cline_mcp_settings.json` (`streamableHttp`) | Partly: "Authorize OAuth" documented in CLI only | Yes | Unconfirmed | [cline.md](cline.md) |
| Zed | Settings > AI > MCP Servers, `context_servers` | Yes | Yes | Unconfirmed | [zed.md](zed.md) |
| Goose | Extensions > Add custom extension (Streamable HTTP) | Yes (CIMD, DCR) | Yes | Skills extension on by default; location unconfirmed | [goose.md](goose.md) |
| JetBrains AI Assistant / Junie | Settings > Tools > AI Assistant > MCP | **Not confirmed** in official docs | Unconfirmed | Unconfirmed | [jetbrains.md](jetbrains.md) |
| Amp | `amp mcp add eim <url>` | Yes (CIMD, DCR) | Yes | Yes (`.agents/skills/`) | [amp.md](amp.md) |
| Any other client | Manual settings | Required | Depends on client | Depends on client | [generic.md](generic.md) |

Write tools are `create_hot_sheet` and `update_hot_sheet`. Clients that run tools without approval (for example Claude Research) should have them disabled unless you want unattended edits.

Clients that receive the OAuth callback on a loopback address (Claude Code, Codex, Cursor, VS Code, Gemini CLI, Goose, Amp, and others) need you to approve in a browser on the same computer.
