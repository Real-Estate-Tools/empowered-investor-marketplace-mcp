# Continue

**Status: remote OAuth not confirmed.** Continue's MCP docs page (docs.continue.dev/customize/deep-dives/mcp) could not be fetched on 2026-12-15. Web search results describe a `config.yaml` `mcpServers` entry with `type: streamable-http` and a `url` (type value case-sensitive; MCP runs in agent mode only; workspace files in `.continue/mcpServers/`), and found no Continue documentation about OAuth for remote servers. EIM requires OAuth and issues no API keys, so a working EIM connection from Continue is unconfirmed.

Entry to try, if your Continue version supports OAuth for remote servers:

```yaml
mcpServers:
  - name: eim
    type: streamable-http
    url: https://empoweredinvestormarketplace.com/app/mcp
```

If no sign-in starts, use another client from [README.md](README.md).

Verified 2026-12-15 against https://docs.continue.dev/customize/deep-dives/mcp (NOT fetched: DNS error; claims above come from web search summaries)
