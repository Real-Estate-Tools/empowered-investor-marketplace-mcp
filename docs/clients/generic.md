# Any MCP Client (Manual Settings)

Use this page for clients without their own guide.

## Requirements

The client must support:

- Remote MCP over **Streamable HTTP** (not stdio-only, not SSE-only).
- **OAuth 2.1 with PKCE (S256)**, with discovery through protected-resource metadata, and either Dynamic Client Registration (RFC 7591) or Client ID Metadata Documents.
- A browser on the same computer if the client receives the callback on a loopback address.

If a client only supports static API keys or stdio, it cannot connect: EIM has no API keys.

## Connect

Settings to enter:

| Setting | Value |
| --- | --- |
| Name | `eim` (any name) |
| Transport | Streamable HTTP (sometimes "HTTP" or "streamable-http") |
| URL | `https://empoweredinvestormarketplace.com/app/mcp` |
| Authentication | OAuth (automatic registration). No client ID, secret or header. |
| Scopes | `listings:read`, `hotsheets:read`, `hotsheets:write` (usually requested automatically) |

Typical JSON (key names vary by client: `mcpServers`, `servers` or `context_servers`; `url`, `httpUrl` or `serverUrl`; `type` may be `http` or `streamable-http`):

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

Server facts: supports MCP protocol versions 2025-03-26, 2025-06-18, 2025-11-25 and 2026-07-28; tools only (no resources or prompts); single POST JSON-RPC responses, no SSE stream, no sessions.

Discovery documents, for client authors: `https://empoweredinvestormarketplace.com/.well-known/oauth-protected-resource/app/mcp` and `https://empoweredinvestormarketplace.com/.well-known/oauth-authorization-server`.

## Sign In

The client opens a browser at EIM. Log in or sign up for a free investor account, then click **Approve** on the consent page. Access tokens last 1 hour and refresh silently; you re-approve only after 90 days unused or after disconnecting at <https://empoweredinvestormarketplace.com/app/account/connected-apps>.

## Skills

If the client supports the Agent Skills format, copy the four `skills/eim-*` folders (each with `SKILL.md`) to the client's skills directory. Otherwise paste the `SKILL.md` text into custom instructions, project instructions or rules.

## Troubleshooting

- **401 loop:** the client may not support discovery or registration; try a client from [README.md](README.md).
- **Callback never completes:** approve in a browser on the same computer as the client.
- **Tools list empty:** confirm the transport is Streamable HTTP and the URL ends with `/app/mcp`.
- **Write tools:** `create_hot_sheet` and `update_hot_sheet` change saved hot sheets; require confirmation in the client if it allows.

Sources: [MCP client registration (CIMD)](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration), [Connect page](https://empoweredinvestormarketplace.com/app/connect-ai)

Verified 2026-12-15 against (generic guidance, no vendor page; protocol facts match the EIM contract)
