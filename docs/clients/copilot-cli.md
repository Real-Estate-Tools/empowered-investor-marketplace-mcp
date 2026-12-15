# GitHub Copilot CLI

Add EIM with the CLI:

```bash
copilot mcp add --transport http eim https://empoweredinvestormarketplace.com/app/mcp
```

Or in interactive mode run `/mcp add`, select **HTTP** and enter the URL. The server is saved to the user configuration `~/.copilot/mcp-config.json`:

```json
{
  "mcpServers": {
    "eim": {
      "type": "http",
      "url": "https://empoweredinvestormarketplace.com/app/mcp",
      "tools": ["*"]
    }
  }
}
```

## OAuth status

**Not confirmed.** The GitHub page for adding MCP servers to Copilot CLI documents authentication for generic remote servers only through static HTTP headers (for example a bearer token). It shows OAuth sign-in only for the **Connectors** flow in `/mcp`, where GitHub handles configuration for supported services. EIM does not issue static tokens, so EIM sign-in from Copilot CLI is unconfirmed. If adding the server leads to a browser sign-in on your version, approve at EIM as usual; otherwise use another client from [README.md](README.md). Do not put credentials in a project-level MCP configuration.

## Skills

Not covered on the page checked.

Verified 2026-12-15 against https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers
