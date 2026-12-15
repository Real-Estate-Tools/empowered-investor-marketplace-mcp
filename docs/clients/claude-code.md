# Claude Code

Claude Code can connect to EIM two ways: install this repo's plugin (connector plus the four skills), or add only the MCP server.

## Requirements

- A current Claude Code release. Some install shortcuts in the docs need v2.1.275 or later (v2.1.339 for user-scope installs without a confirmation step); update to the latest.
- A browser on the same computer as Claude Code, because the OAuth callback returns to a local loopback address. Over SSH, see Troubleshooting.

## Connect

Option A, plugin (recommended). In a Claude Code session:

```text
/plugin marketplace add Real-Estate-Tools/empowered-investor-marketplace-mcp
/plugin install eim@eim-marketplace
```

Or from your shell:

```bash
claude plugin marketplace add Real-Estate-Tools/empowered-investor-marketplace-mcp
claude plugin install eim@eim-marketplace
```

Run `/reload-plugins` if the tools do not appear.

Option B, MCP server only:

```bash
claude mcp add --transport http eim https://empoweredinvestormarketplace.com/app/mcp
```

Add `--scope user` to use it in every project, or `--scope project` to write `.mcp.json`. The repo's `.mcp.json` is equivalent:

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

Note: an entry with a `url` but no `type` is a configuration error in Claude Code. Project-scoped servers need approval the first time.

## Sign In

Run `/mcp`, select `eim`, and follow the browser login. Or from your shell: `claude mcp login eim`. Log in or sign up for a free investor account in the browser, then click **Approve**. Tokens refresh automatically. Clear them with **Clear authentication** in `/mcp` or `claude mcp logout eim`. Do not set an `Authorization` header: Claude Code does not fall back to OAuth when a header is set.

## Skills

The plugin loads the `skills/` folder, and the skills appear as `/eim:<skill>` (for example `/eim:eim-property-search`). Without the plugin, copy each skill folder into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project); Claude Code loads skills from those directories.

## Troubleshooting

- **Browser does not open or the redirect fails:** copy the login URL into your browser; if the redirect page fails, paste the full callback URL from the address bar back into the prompt.
- **SSH or no display:** connect with `ssh -t`, run `claude mcp login eim --no-browser`, open the printed URL locally and paste the redirect URL back.
- **`claude -p` runs say the server needs auth:** sign in first with `/mcp` or `claude mcp login eim`, then start the run.
- **Plugin not found:** check `/plugin marketplace list` and the `owner/repo` you added; the marketplace name is `eim-marketplace`.

Sources: [Claude Code MCP](https://code.claude.com/docs/en/mcp), [Install plugins](https://code.claude.com/docs/en/plugins/install.md), [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces), [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference), [Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md)

Verified 2026-12-15 against https://code.claude.com/docs/en/mcp (first 100,000 characters; `claude mcp add --transport http`, `type` required, `/mcp`, `claude mcp login`, `--no-browser`)
Verified 2026-12-15 against https://code.claude.com/docs/en/plugins-reference (plugin manifest)
