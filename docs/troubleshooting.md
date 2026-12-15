# Troubleshooting

## Error Pages Show a Reference

When EIM's sign-in or connect page shows an error, it also shows a **Reference** code. Copy it into your message to [EIM support](https://empoweredinvestormarketplace.com/app/support) so the connection attempt can be found. Do not send tokens or codes.

## The App Says It Cannot Connect

- Check the URL is exactly `https://empoweredinvestormarketplace.com/app/mcp`.
- The client must support remote MCP servers over Streamable HTTP with OAuth. See the [client guides](clients/README.md).
- Apps register in one of two ways, and EIM supports both: a Client ID Metadata Document (CIMD, for example ChatGPT, Claude and VS Code) or Dynamic Client Registration (DCR). Sign-in always uses PKCE (S256) and the scopes `listings:read`, `hotsheets:read` and `hotsheets:write`. If a client lets you type a client ID or secret, leave them empty.
- AI Connections may be temporarily turned off by EIM; try again later.

## The Browser Shows "Unknown App" or "App Blocked"

- **Unknown App:** the app's registration expired or was never completed. Remove the server from your app and add it again.
- **App Blocked:** EIM has blocked this app for everyone. Contact EIM support if you think this is a mistake.

## The Approve Button Does Not Appear

- Confirm your email first: the Connect page waits and continues by itself once your account is verified.
- If your account is disabled, contact EIM support.

## The Browser Says the Request Expired

Connection requests last 60 minutes. Start connecting again from your app.

## Approved, but the App Is Not Connected

Apps that return to your computer (Claude Code, Codex, Cursor and similar) must be approved in a browser on the same computer where the app runs.

## "Sign-In Required" After It Worked Before

The app was disconnected, unused for 90 days, or its access was revoked (for example after a password reset). Reconnect from your app.

## Tool Errors

- `RENT_REQUIRED`: no market rent is stored for that area; give the monthly rent.
- `PROFORMA_UNAVAILABLE`: the listing has no complete pro forma; run `calculate_proforma` with `listingId` to use EIM defaults.
- `LIMIT_REACHED`: you have the maximum number of hot sheets; delete one on the website.
- `NAME_EXISTS`: choose another hot sheet name.
- HTTP 429: too many calls in a minute; the app should wait and retry.

## Write Tools Missing in ChatGPT

Some ChatGPT plans do not allow connectors to change data; creating or updating hot sheets then is not available. Use the website instead.
