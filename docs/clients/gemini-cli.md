# Gemini CLI

Gemini CLI supports remote Streamable HTTP servers with OAuth auto-discovery. This repo is also a Gemini CLI extension.

## Requirements

- Gemini CLI and `git` (extension install from GitHub needs it).
- The Gemini CLI docs state that Gemini CLI was replaced by Antigravity CLI on June 18, 2026. If your account is served by Antigravity, use [antigravity.md](antigravity.md) instead.
- A browser on the same computer. OAuth does not work in headless environments or remote SSH sessions without X11 forwarding.

## Connect

Option A, extension (connector, context file and skills):

```bash
gemini extensions install https://github.com/Real-Estate-Tools/empowered-investor-marketplace-mcp
```

The command is not supported inside the interactive CLI.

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

In Gemini CLI, `url` is the SSE endpoint and `httpUrl` is the Streamable HTTP endpoint, so use `httpUrl` for EIM. (Antigravity is different: it uses `serverUrl`, and `url` also works there.)

## Sign In

Run `/mcp auth eim`. On a 401 the CLI discovers the OAuth endpoints, registers a client dynamically, opens the browser and stores tokens. Log in or sign up, then click **Approve**. By default the callback is `http://localhost:<random-port>/oauth/callback`; set `redirectUri` in an `oauth` block to fix it.

## Skills

Extensions can bundle skills in a `skills/` directory, so installing this repo as an extension provides the four `eim-*` skills. `GEMINI.md` supplies the context file (`contextFileName`).

## Troubleshooting

- **`/mcp auth` shows nothing to authenticate:** run `/mcp` to confirm `eim` is connected; check the `httpUrl` spelling.
- **Headless or SSH:** authenticate on a machine with a browser first.
- **Extension install fails:** confirm `git` is installed and the repo URL is correct.

The extension and skills paragraphs are from the 2026-12-13 check of https://geminicli.com/docs/extensions/reference/ and were not re-fetched.

Verified 2026-12-15 against https://geminicli.com/docs/tools/mcp-server/
