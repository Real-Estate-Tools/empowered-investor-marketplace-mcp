# Microsoft Copilot Studio and Microsoft 365 Copilot

## Copilot Studio

Copilot Studio supports Streamable HTTP MCP servers (SSE is no longer supported) and OAuth 2.0. In your agent: **Tools** > **Add a tool** > **New tool** > **Model Context Protocol**, then:

1. Enter **Server name**, **Server description** and **Server URL**: `https://empoweredinvestormarketplace.com/app/mcp`.
2. Authentication type: **OAuth 2.0**, type **Dynamic discovery** (the client discovers the endpoints and registers itself with Dynamic Client Registration, DCR). Choose **Create**.
3. **Create a new connection**, sign in at EIM (log in or sign up for a free investor account) and click **Approve**, then **Add to agent**.

Power Platform data policies that regulate connectors also regulate the MCP server. Use **Dynamic** or **Manual** only if Dynamic discovery fails; they ask for endpoints and (for Manual) a client ID and secret that EIM does not issue manually.

Risk to confirm live: a search summary of Microsoft's Microsoft 365 Copilot plugin pages says DCR there requires the authorization server to return a client secret and does not support secret-less DCR yet. Whether Copilot Studio shares this limit is not stated on the page fetched, and Microsoft's DCR request body is not public. Test the connection after deploying EIM changes to registration.

## Microsoft 365 Copilot

Microsoft 365 Copilot declarative agents can use remote MCP servers as plugins with OAuth (dynamic client registration is documented for MCP plugins; it is created through Microsoft 365 Agents Toolkit, not the Teams developer portal). The setup requires an agent package built by your organization and an admin to approve it, so this repo gives no step-by-step guide. See the Microsoft pages below.

Verified 2026-12-15 against https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent
Verified 2026-12-15 against https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/plugin-authentication-dynamic-client-registration (via search result only; page not read in full)
