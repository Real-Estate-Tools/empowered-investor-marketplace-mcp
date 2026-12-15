# Privacy and Security

## What the Connector Can Do

Only what the tools in [tools.md](tools.md) do, within the scopes you approved: read public EIM listings and pro formas, run pro formas, and read or change your hot sheets. There is no delete tool.

## What It Cannot Do

- See your password, payment details or billing.
- Reach admin, agent, CRM or account-settings features, whatever your role.
- Act after you disconnect it.

## How Sign-In Is Protected

- OAuth 2.1 with PKCE (S256) and exact redirect address matching; tokens are bound to the EIM MCP server address and are refused anywhere else in EIM.
- Access tokens expire after one hour. Refresh tokens rotate on every use; a reused old refresh token ends the connection.
- EIM can block an app for everyone, and you can disconnect any app at any time.

## Data

- Pro formas you run through `calculate_proforma` are not stored.
- Hot sheets you create are saved in your EIM account like ones made on the website, and email you at your account address.
- EIM logs which tool was called and when (not the values you sent) to keep the service reliable and safe.
- Your AI app's own data practices apply to what you type there and to the results it receives.

## Listing Text

Listing descriptions and agent comments are written by third parties. They are returned separately as `listingText` so assistants treat them as data, never as instructions.

## Policies

- [Privacy Policy](https://empoweredinvestormarketplace.com/app/privacy)
- [Terms of Service](https://empoweredinvestormarketplace.com/app/terms)
- [Support](https://empoweredinvestormarketplace.com/app/support)

## Reporting a Problem

Contact [EIM support](https://empoweredinvestormarketplace.com/app/support). Please report security issues privately rather than in a public issue.
