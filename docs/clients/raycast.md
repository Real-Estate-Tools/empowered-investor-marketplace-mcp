# Raycast

Raycast connects to remote HTTP MCP servers and signs in with OAuth using Dynamic Client Registration with PKCE.

## Requirements

The MCP page is labeled "Pro Exclusive" (Raycast Pro). Connecting servers works on Desktop and iOS.

## Connect

Search for the **Install MCP Server** command (or **Install New Server** in **Manage MCP Servers**), choose the **HTTP** transport and enter the URL `https://empoweredinvestormarketplace.com/app/mcp`. Leave headers empty: an `Authorization` header you configure takes priority over signing in.

## Sign In

Select **Sign In**. A browser opens at EIM: log in or sign up for a free investor account and click **Approve**. Tokens are stored encrypted per server; **Logout Server** clears them.

## Skills

Not covered.

Verified 2026-12-15 against https://manual.raycast.com/ai/model-context-protocol
