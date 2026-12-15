# Mistral Le Chat

Le Chat supports custom MCP connectors with OAuth 2.1 and dynamic client registration.

## Requirements

Adding a custom connector is an administrator-only feature. On Free and Pro plans the account owner is the administrator by default.

## Connect

1. Open the **Connectors** page and click **+ Add Connector**, then the **Custom MCP Connector** tab.
2. Enter a connector name (no spaces or special characters), the server URL `https://empoweredinvestormarketplace.com/app/mcp` and an optional description.
3. Click **Connect**. Le Chat detects the authentication method from the server; choose OAuth 2.1 if asked.
4. Complete the sign-in: log in or sign up at EIM for a free investor account and click **Approve**.

## Skills

Not covered on the page checked. Fallback: paste `SKILL.md` content into your instructions.

Tip from Mistral: test servers with the MCP Inspector before adding them.

Verified 2026-12-15 against https://docs.mistral.ai/le-chat/knowledge-integrations/connectors/mcp-connectors
