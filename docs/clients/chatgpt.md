# ChatGPT

ChatGPT connects to remote MCP servers through custom MCP servers (shown as plugins/apps) on ChatGPT web.

## Requirements

OpenAI's own pages disagree on plans, so check which applies to your account:

- The OpenAI Help Center article "Developer mode and full MCP connectors in ChatGPT" says custom MCP server connections are available for **Business** and **Enterprise/Edu** on ChatGPT web only. On Business only admins and owners can create and publish; on Enterprise/Edu admins can use RBAC to let selected members create connections, and only admins and owners publish.
- A search summary of OpenAI's developer docs said developer mode is available to Pro, Plus, Business, Enterprise and Education accounts on the web. The developer docs page fetched for this guide did not itself state plans. Pro and Plus availability is therefore not confirmed in official docs as of 2026-12-13.
- The Help Center says you do not need to turn on Developer Mode first in the current Plugins experience.

Write actions: both pages say write tools are supported. The developer docs say ChatGPT treats any tool without the MCP `readOnlyHint` annotation as a write action and asks for confirmation by default. The Help Center says ChatGPT may ask for confirmation based on permissions and context, and may block especially risky actions. Enterprise/Edu admins can enable or disable individual tools with Tool control.

## Connect

1. In ChatGPT on the web, open **Plugins** and click the plus button, then **Add custom MCP server**.
2. Enter a name (for example "Empowered Investor Marketplace") and an optional description.
3. Under Connection, enter the URL:

   ```
   https://empoweredinvestormarketplace.com/app/mcp
   ```

4. Set authentication to **OAuth**. Leave client fields empty; ChatGPT uses a Client ID Metadata Document when the server advertises support, or Dynamic Client Registration.
5. Read the risk warning, tick the acknowledgment, and click **Create as a plugin**. Review the discovered tools.
6. Install the plugin before using it in a conversation. On Business/Enterprise, an admin may need to publish it first.

## Sign In

When you first use the plugin, ChatGPT opens EIM in the browser. Log in or sign up for a free investor account and click **Approve**. Tokens refresh silently; you re-approve only after 90 days unused or after disconnecting at <https://empoweredinvestormarketplace.com/app/account/connected-apps>.

## Skills

Skills are not confirmed for ChatGPT chat in official docs as of 2026-12-13 (the OpenAI skills page covers Codex and "ChatGPT Work"). Fallback: paste the text of the relevant `SKILL.md` into Custom Instructions or a Project's instructions.

## Troubleshooting

- **No "Add custom MCP server" option:** your plan or workspace role may not allow it; ask a Business or Enterprise admin.
- **Connection fails or sign-in repeats:** ChatGPT registers with a Client ID Metadata Document (CIMD) when EIM advertises support, and uses Dynamic Client Registration (DCR) otherwise; EIM supports both, with PKCE S256, scopes `listings:read`, `hotsheets:read` and `hotsheets:write`, one-hour access tokens and 90-day refresh tokens. If a connection fails, the EIM error page shows a **Reference** code; copy it into your message to EIM support (see [troubleshooting](../troubleshooting.md)). Then disconnect and reconnect the plugin.
- **A read tool asks for confirmation:** ChatGPT treats tools without `readOnlyHint` as writes. Approve or deny per conversation.
- **Not available on mobile:** the Help Center says custom MCP connections are for ChatGPT web.

Sources: [Developer mode (API docs)](https://developers.openai.com/api/docs/guides/developer-mode), [Help Center: Developer mode and full MCP connectors](https://help.openai.com/en/articles/12584461-developer-mode-and-full-mcp-connectors-in-chatgpt)

Verified 2026-12-15 against https://developers.openai.com/api/docs/guides/developer-mode
