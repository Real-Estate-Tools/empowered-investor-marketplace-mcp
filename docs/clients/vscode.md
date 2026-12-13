# VS Code (GitHub Copilot)

VS Code connects to remote MCP servers for Copilot agent mode.

## Requirements

- VS Code with GitHub Copilot. Organization policy can restrict MCP; plan and policy details are not confirmed in the pages checked.
- A browser on the same computer for the OAuth flow.
- Config formats are in transition. Current docs say the native Copilot format (`.mcp.json` at the workspace root with `mcpServers`, or `~/.copilot/mcp-config.json`) is recommended for new setups, and the editor-managed `.vscode/mcp.json` (`servers` key) is the deprecated Local harness, scheduled for removal in February 2027. This repo ships `.vscode/mcp.json` because it is still widely used; the root `.mcp.json` also works for the native format if you enable the experimental `chat.mcp.workspaceRootConfig.enabled` setting (not tested here).

## Connect

Guided: run **Chat: Open Customizations**, choose **MCP Servers**, **Add Server (+)**, pick **HTTP**, enter the URL and the ID `eim`.

File: `.vscode/mcp.json`:

```json
{
  "servers": {
    "eim": {
      "type": "http",
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Do not add an `oauth.clientId`; VS Code registers itself.

## Sign In

On first connection VS Code opens a browser. For servers other than GitHub and Microsoft Entra, VS Code tries a configured client ID, a saved registration, then a Client ID Metadata Document (client ID `https://vscode.dev/oauth/client-metadata.json`, redirects `http://127.0.0.1:33418/` and `https://vscode.dev/redirect`), and EIM supports CIMD and DCR. Log in or sign up, then click **Approve**.

## Skills

Where VS Code stores Agent Skills is not confirmed in the pages fetched (the docs page for it could not be read). Fallback: paste `SKILL.md` content into a Copilot custom instructions file or a chat prompt file.

## Troubleshooting

- **Server not listed:** check which config format your VS Code build reads; try the guided flow.
- **Auth window blocked:** allow VS Code to open the browser; port 33418 on loopback must be free.
- **Copilot sessions do not share credentials with other clients:** sign in once per client.

Last checked against official docs: 2026-12-13
Sources: [MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/customization/mcp-servers), [MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), [MCP extension guide](https://code.visualstudio.com/api/extension-guides/ai/mcp)
