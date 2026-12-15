# Roo Code

**Status: remote OAuth not documented.** Roo Code's remote-server docs use this entry shape (`type` required and must be `"streamable-http"`; `url` required; custom `headers` supported; `alwaysAllow` and `disabled` optional) and describe authentication only through custom headers:

```json
{
  "mcpServers": {
    "eim": {
      "type": "streamable-http",
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

The page does not mention OAuth, so browser sign-in to EIM is unconfirmed. EIM issues no static tokens, so the `headers` approach does not apply. A stdio bridge such as `mcp-remote` is a third-party tool that this repo has not verified or endorsed; its configuration is not given here. If Roo Code starts no sign-in, use another client from [README.md](README.md).

Verified 2026-12-15 against https://roocodeinc.github.io/Roo-Code/features/mcp/using-mcp-in-roo (redirect target of docs.roocode.com)
