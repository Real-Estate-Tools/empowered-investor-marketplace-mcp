# Gemini CLI

Gemini CLI supports remote Streamable HTTP servers with OAuth auto-discovery. This repo is also a Gemini CLI extension.

## Requirements

- Gemini CLI and `git` (extension install from GitHub needs it).
- Notice from the Gemini CLI docs: unpaid-tier and Google One users were moved from Gemini CLI to Antigravity CLI on June 18, 2026. Check your account is still served by Gemini CLI.
- A browser on the same computer. OAuth does not work in headless environments, remote SSH without X11 forwarding, or containers without a browser.

## Connect

Option A, extension (connector, context file and skills):

```bash
gemini extensions install https://github.com/empowered-investor-marketplace/eim-mcp
```

The repository URL is to be confirmed (see [publishing.md](../publishing.md)). The command is not supported inside the interactive CLI.

Option B, server only:

```bash
gemini mcp add --transport http eim https://empoweredinvestormarketplace.com/app/mcp
```

or in `settings.json`:

```json
{
  "mcpServers": {
    "eim": {
      "httpUrl": "https://empoweredinvestormarketplace.com/app/mcp"
    }
  }
}
```

(`url` is for SSE endpoints; use `httpUrl` for Streamable HTTP.)

## Sign In

Run `/mcp auth eim`. On a 401 the CLI discovers the OAuth endpoints, registers a client dynamically, opens the browser, and stores tokens. Log in or sign up, then click **Approve**. Re-run the command if tokens expire. The callback uses a random local port (`http://localhost:<port>/oauth/callback`); a fixed one can be set with `redirectUri` in an `oauth` block.

## Skills

Extensions can bundle skills in a `skills/` directory (for example `skills/security-audit/SKILL.md`), so installing this repo as an extension provides the four `eim-*` skills. `GEMINI.md` supplies the context file (`contextFileName`). Manual copies of skills outside an extension: location not confirmed in the pages checked.

## Troubleshooting

- **`/mcp auth` shows nothing to authenticate:** run `/mcp` to confirm `eim` is connected; check the `httpUrl` spelling.
- **Headless or SSH:** authenticate on a machine with a browser first.
- **Extension install fails:** confirm `git` is installed and the repo URL is correct.
- **Tools not updating after a change:** restart Gemini CLI.

Last checked against official docs: 2026-12-13
Sources: [MCP servers with Gemini CLI](https://geminicli.com/docs/tools/mcp-server/), [Extension reference](https://geminicli.com/docs/extensions/reference/)
