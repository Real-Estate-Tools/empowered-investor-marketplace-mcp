# OpenAI Codex (CLI and IDE Extension)

Codex supports remote Streamable HTTP MCP servers with OAuth. CLI and IDE extension share `~/.codex/config.toml`.

## Requirements

- A browser on the same computer, or use `--no-browser` and paste the redirect URL back.
- Plan limits for Codex itself are outside this connector; MCP use is not documented as plan-gated on the page checked.

## Connect

```bash
codex mcp add eim --url https://empoweredinvestormarketplace.com/app/mcp
```

Or edit `~/.codex/config.toml`:

```toml
[mcp_servers.eim]
url = "https://empoweredinvestormarketplace.com/app/mcp"
```

`auth` defaults to `oauth`. Do not set a client ID. Optional: `scopes = ["listings:read", "hotsheets:read", "hotsheets:write"]` limits what Codex requests; if unset, Codex uses the scopes from the server's challenge or metadata.

## Sign In

```bash
codex mcp login eim
```

A browser opens at EIM. Log in or sign up for a free investor account, then click **Approve**. Use `codex mcp login eim --no-browser` on a machine without a browser: open the printed URL elsewhere and paste the full redirect URL back. `--scopes` overrides scopes for one login; `--oauth-client-registration auto|cimd|dcr` picks the registration method (EIM supports DCR and CIMD).

## Skills

Codex reads skills from `$REPO_ROOT/.agents/skills` (and `$CWD/.agents/skills` up to the root), `$HOME/.agents/skills` for all repos, and `/etc/codex/skills` for admins. Copy the four `eim-*` folders into one of them; each folder contains `SKILL.md`. Codex detects changes automatically; restart if a skill does not appear. Disable one with a `[[skills.config]]` entry (`path`, `enabled = false`) in `config.toml`.

## Troubleshooting

- **Redirect fails:** set a fixed port with `mcp_oauth_callback_port` (global) or `[mcp_servers.eim.oauth] callback_port`. EIM accepts loopback redirects, so no pre-registration is needed.
- **Startup timeout:** raise `startup_timeout_sec` (default 10) or `tool_timeout_sec` (default 60).
- **Remote or SSH machine:** use `--no-browser`.
- **Need to re-authenticate:** run `codex mcp login eim` again.

Sources: [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) (redirected from developers.openai.com/codex/mcp), [Codex skills](https://learn.chatgpt.com/docs/build-skills.md)

Verified 2026-12-15 against https://learn.chatgpt.com/docs/extend/mcp?surface=cli
