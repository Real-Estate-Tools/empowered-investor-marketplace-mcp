# Client Compatibility

EIM is a remote Streamable HTTP MCP server at `https://empoweredinvestormarketplace.com/app/mcp` with OAuth 2.1 sign-in. Status below is from each vendor's official docs, re-verified 2026-12-15 (each guide ends with the exact page it was verified against). "Unconfirmed" means the official docs checked do not say.

| Client | How to connect | OAuth sign-in supported | Doc |
| --- | --- | --- | --- |
| Claude (web, desktop, mobile) | Customize > Connectors > Add custom connector | Yes (CIMD, DCR) | [claude.md](claude.md) |
| Claude Code | `claude mcp add --transport http` or plugin from this repo | Yes (`/mcp`, `claude mcp login`) | [claude-code.md](claude-code.md) |
| ChatGPT | Plugins > Add custom MCP server (web) | Yes (CIMD, DCR) | [chatgpt.md](chatgpt.md) |
| OpenAI Codex (CLI, IDE) | `codex mcp add eim --url ...`, `config.toml` | Yes (`codex mcp login`) | [codex.md](codex.md) |
| Cursor | `.cursor/mcp.json` with `url` | Yes (callback `localhost:8787`) | [cursor.md](cursor.md) |
| VS Code (GitHub Copilot) | Workspace `.mcp.json` (older: `.vscode/mcp.json`) | Yes (CIMD, DCR) | [vscode.md](vscode.md) |
| GitHub Copilot CLI | `copilot mcp add --transport http` | **Not confirmed** (docs show headers only) | [copilot-cli.md](copilot-cli.md) |
| GitHub Copilot cloud agent | n/a | **No**: no OAuth remote servers | [copilot-cloud-agent.md](copilot-cloud-agent.md) |
| Gemini CLI | `gemini extensions install` or `gemini mcp add --transport http` (`httpUrl`) | Yes (`/mcp auth`) | [gemini-cli.md](gemini-cli.md) |
| Google Antigravity | `mcp_config.json` with `serverUrl` | Yes (paste-code flow) | [antigravity.md](antigravity.md) |
| Windsurf, Devin CLI | `mcp_config.json` (Devin docs) | Yes per Devin docs | [windsurf.md](windsurf.md) |
| Kiro | `.kiro/settings/mcp.json` | Yes (DCR) | [kiro.md](kiro.md) |
| OpenCode | `opencode mcp add eim --url ...` | Yes (CIMD, DCR) | [opencode.md](opencode.md) |
| LM Studio | `mcp.json` | Reported by docs search; unverified | [lm-studio.md](lm-studio.md) |
| Cline | Remote Servers tab or `cline_mcp_settings.json` (`streamableHttp`) | Partly: CLI action documented | [cline.md](cline.md) |
| Zed | Settings > AI > MCP Servers, `context_servers` | Yes | [zed.md](zed.md) |
| Goose | Extensions > Add custom extension (Streamable HTTP) | Yes (CIMD, DCR) | [goose.md](goose.md) |
| JetBrains Junie | `.junie/mcp/mcp.json` | Yes (Authorize) | [jetbrains.md](jetbrains.md) |
| JetBrains AI Assistant | Settings > Tools > AI Assistant > MCP | **Not confirmed** | [jetbrains.md](jetbrains.md) |
| Continue | `config.yaml` `mcpServers` | **Not confirmed** | [continue.md](continue.md) |
| Roo Code | `mcp_settings.json` (`streamable-http`) | **Not documented** (headers only) | [roo-code.md](roo-code.md) |
| Amp | `amp mcp add eim <url>` | Yes (CIMD, DCR) | [amp.md](amp.md) |
| Factory (Droid) | `droid mcp add eim <url> --type http` | Yes (`droid mcp auth`) | [factory.md](factory.md) |
| Microsoft Copilot Studio, M365 Copilot | Tools > New tool > Model Context Protocol | Yes (DCR); live test needed | [copilot-studio.md](copilot-studio.md) |
| Mistral Le Chat | Connectors > Custom MCP Connector (admin) | Yes (OAuth 2.1, DCR) | [le-chat.md](le-chat.md) |
| Perplexity | Plugins > Add custom > MCP connector | Yes (OAuth) | [perplexity.md](perplexity.md) |
| Raycast (Pro) | Install MCP Server command | Yes (DCR with PKCE) | [raycast.md](raycast.md) |
| Any other client | Manual settings | Required | [generic.md](generic.md) |

Write tools are `create_hot_sheet` and `update_hot_sheet`. Clients that run tools without approval (for example Claude Research) should have them disabled unless you want unattended edits.

Clients that receive the OAuth callback on a loopback address (Claude Code, Codex, Cursor, VS Code, Gemini CLI, Goose, Amp, OpenCode and others) need you to approve in a browser on the same computer.
