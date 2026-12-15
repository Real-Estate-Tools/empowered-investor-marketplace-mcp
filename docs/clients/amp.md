# Amp

Amp supports remote MCP servers with OAuth, using Client ID Metadata Documents and falling back to dynamic client registration.

## Requirements

- Amp CLI or editor extension. A browser on the same computer; manual OAuth clients use the redirect `http://localhost:8976/oauth/callback`.

## Connect

```bash
amp mcp add eim https://empoweredinvestormarketplace.com/app/mcp
```

Or in `settings.json`:

```json
{
  "amp.mcpServers": {
    "eim": {
      "url": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

Amp also supports remote definitions stored on ampcode.com (`amp mcp remote --personal add eim <url>`, with `amp mcp remote login`). This guide covers the local config.

## Sign In

When Amp starts after you add the URL, it opens EIM in your browser. Log in or sign up for a free investor account and click **Approve**. To reset after a revoked token, run `amp mcp oauth logout eim`; Amp reauthenticates on next start. No `amp mcp oauth login` with a client ID is needed for EIM.

## Skills

Install into `.agents/skills/` in the project (can be committed), or globally with `amp skill add <source> --global` (`~/.config/agents/skills/`). `amp skill add` accepts a GitHub repository, Git URL or local path. Amp also reads `~/.agents/skills/`, `.claude/skills/` and `~/.claude/skills/`. The directory name must match the skill `name`. Run `amp skills list` to check, and reload configuration to pick up changes.

## Troubleshooting

- **No browser prompt:** restart the Amp TUI after adding the entry.
- **Skill not found:** confirm the folder name equals the `name` in `SKILL.md`.
- **Stale credentials:** `amp mcp oauth logout eim`.

Sources: [Amp MCP](https://ampcode.com/docs/customize/mcp), [Amp skills](https://ampcode.com/docs/customize/skills)

Verified 2026-12-15 against https://ampcode.com/docs/customize/mcp (CIMD with DCR fallback; `localhost:8976/oauth/callback` is listed only for manual OAuth client registration)
