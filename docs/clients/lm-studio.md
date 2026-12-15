# LM Studio

**Status: partly unverified.** The LM Studio docs page (lmstudio.ai/docs/app/mcp) could not be fetched on 2026-12-15. A web search of LM Studio's own docs reported:

- `mcp.json` uses Cursor's notation, so a remote entry needs only a `url` (plus `headers` if a token is needed).
- LM Studio supports OAuth for MCP servers: you add the integration and log in in the browser. For servers where you bring your own OAuth app the entry takes an `auth` object; LM Studio's callback URL is `http://127.0.0.1:33389/mcp-oauth-callback`. EIM needs no registered app.

Based on that, the entry would be:

```json
{
  "mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Edit `mcp.json` from LM Studio's MCP settings (Program tab). Confirm the exact file location, the sign-in button and OAuth support in your LM Studio version: a third-party directory said LM Studio's docs do not say whether remote OAuth is handled. If sign-in does not start, EIM cannot be used there.

Local models also need strong tool calling to use the four `eim-*` skills well; skills support is not covered.

Verified 2026-12-15 against https://lmstudio.ai/docs/app/mcp (NOT fetched: network error; claims above come from web search summaries)
