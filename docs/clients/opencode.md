# OpenCode

OpenCode enables OAuth for remote MCP servers by default and registers a client with a Client ID Metadata Document (CIMD) when the server supports it, falling back to Dynamic Client Registration (DCR). EIM supports both.

## Connect

```bash
opencode mcp add eim --url https://empoweredinvestormarketplace.com/app/mcp
```

(`--global` for every project.) Or in `opencode.jsonc`, using the layout shown on the OpenCode page:

```jsonc
{
  "mcp": {
    "servers": {
      "eim": {
        "type": "remote",
        "url": "https://empoweredinvestormarketplace.com/app/mcp"
      }
    }
  }
}
```

Leave `oauth` unset (do not set it to `false`, and do not set `client_id`, which takes priority over CIMD and DCR).

## Sign In

Run `opencode mcp auth eim` (or `/mcps` in OpenCode). Log in or sign up at EIM and click **Approve**. Over SSH or in a container, copy the failed callback page's URL into the sign-in prompt. `opencode mcp logout eim` removes credentials. A fixed port can be set with `oauth.callback_port`.

## Skills

Not covered on the page checked.

Note: the fetch tool summarized this page, and the `mcp.servers` nesting above was reported by that summary; if OpenCode rejects the file, use `opencode mcp add`, which writes the correct layout.

Verified 2026-12-15 against https://opencode.ai/docs/mcp-servers/
