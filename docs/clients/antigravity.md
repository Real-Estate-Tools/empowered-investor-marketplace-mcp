# Google Antigravity

Antigravity is Google's agent app and CLI; it replaced Gemini CLI for many accounts on June 18, 2026 (see [gemini-cli.md](gemini-cli.md)). It uses Streamable HTTP only: legacy HTTP+SSE and the `httpUrl` and `sseUrl` fields are not supported.

## Connect

Config files:

- Global: `~/.gemini/config/mcp_config.json`
- Workspace: `<workspace>/.agents/mcp_config.json`
- In the app: **Copy Config File Path** in the MCP Servers section of the Customizations page.

```json
{
  "mcpServers": {
    "eim": {
      "serverUrl": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

`serverUrl` is the key (`url` also works). For OAuth-protected servers omit `headers`; Antigravity handles the sign-in itself.

## Sign In (Paste-Code Flow)

- App: click **Authenticate** next to the server, sign in at EIM in your browser, click **Approve**, copy the authorization code, paste it into **Enter authorization code** and click **Submit**.
- CLI: run `/mcp`, select the server marked `[Auth Needed]`, press Enter, choose **Authenticate** and paste the code in the terminal.

Tokens are stored in `~/.gemini/antigravity/mcp_oauth_tokens.json`.

## Skills

Not covered on the page checked.

## Notes

Antigravity's dynamic client registration request body is not public, so confirm the connection live after any EIM change to registration.

Verified 2026-12-15 against https://antigravity.google/docs/mcp
