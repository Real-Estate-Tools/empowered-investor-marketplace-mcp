# VS Code (GitHub Copilot)

VS Code connects to remote MCP servers for Copilot agent mode.

## Requirements

- VS Code with GitHub Copilot. Organization policy can restrict MCP.
- A browser on the same computer for the OAuth flow.

## Connect

Config files, current first (from the VS Code MCP configuration reference):

| File | Use |
| --- | --- |
| `.mcp.json` at the workspace root, top-level `mcpServers` | Workspace config shared with your team (the current native Copilot format). Guided setup offers it when the experimental setting `chat.mcp.workspaceRootConfig.enabled` is on. |
| `$COPILOT_HOME/mcp-config.json`, or `~/.copilot/mcp-config.json` | User config for all workspaces. |
| `.vscode/mcp.json`, top-level `servers` | Older, editor-managed location of the **deprecated Local harness**, scheduled for removal in February 2027. Do not use it for new setups. |

Native format (workspace `.mcp.json` or user file):

```json
{
  "mcpServers": {
    "eim": {
      "type": "http",
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

This repo ships both `.mcp.json` and the older `.vscode/mcp.json` (with `servers`) so either harness works until the old one is removed. Do not add an `oauth.clientId`; VS Code registers itself.

## Sign In

On first connection VS Code opens a browser. For servers other than GitHub and Microsoft Entra, VS Code tries a configured client ID, a saved registration, then a Client ID Metadata Document, and EIM supports CIMD and Dynamic Client Registration (DCR). Log in or sign up, then click **Approve**.

## Skills

In the editor you create an Agent Skill in the **Workspace** (shared with the project) or **User** (all your workspaces) location. The exact folder names depend on the agent harness and were not printed on the page checked; see the "Skill locations" part of the VS Code Agent Skills reference. Fallback: paste `SKILL.md` content into a Copilot custom instructions file.

## Troubleshooting

- **Server not listed:** check which config format your VS Code build reads; try the guided flow (**Chat: Open Customizations**, **MCP Servers**).
- **Auth window blocked:** allow VS Code to open the browser; the loopback callback port must be free.
- **Copilot sessions do not share credentials with other clients:** sign in once per client.

The Sign In paragraph (CIMD client ID `https://vscode.dev/oauth/client-metadata.json`) is from the 2026-12-13 check and was not re-fetched.

Verified 2026-12-15 against https://code.visualstudio.com/docs/agents/reference/mcp-configuration
Verified 2026-12-15 against https://code.visualstudio.com/docs/copilot/customization/mcp-servers
Verified 2026-12-15 against https://code.visualstudio.com/docs/copilot/customization/agent-skills
