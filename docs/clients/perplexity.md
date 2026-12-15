# Perplexity

Perplexity supports custom remote connectors, including OAuth.

## Connect

1. Open **Plugins** in the sidebar (organizations: **Organization settings** > **Connectors**).
2. Select **Add custom** > **Add MCP connector**, then choose **Remote**.
3. Enter a **Name** (up to 64 characters) and the **MCP server URL**: `https://empoweredinvestormarketplace.com/app/mcp`.
4. Under **Advanced** > **Authentication** select **OAuth**. If the server supports OAuth discovery the endpoints and scopes are detected automatically; EIM needs no client ID or secret.
5. Tick the risk acknowledgment and select **Add as plugin**. If the plugin page shows **Connect**, select it to start sign-in: log in or sign up at EIM and click **Approve**.

For organization connectors, an admin must turn the connector on, and chooses whether one admin signs in for everyone or each member signs in. Members can add their own connectors only if an admin enables "Allow members to add custom connectors" (off by default). The redirect URL Perplexity uses is `https://www.perplexity.ai/rest/connections/oauth_callback` (enterprise: `https://enterprise.perplexity.ai/rest/connections/oauth_callback`); EIM accepts it through dynamic registration, so there is nothing to register.

Plan availability is not stated on the page checked.

## Skills

Not covered.

Verified 2026-12-15 against https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors
