# Factory (Droid)

Add EIM with the Droid CLI:

```bash
droid mcp add eim https://empoweredinvestormarketplace.com/app/mcp --type http
```

Servers added this way are saved to the user config `~/.factory/mcp.json`; a project or folder `.factory/mcp.json` also works (keep secrets out of project files).

## Sign In

Many remote servers use OAuth. After adding the server, run `droid mcp auth` or open `/mcp` in Droid to finish the browser sign-in; `droid mcp list` shows "needs authentication" until then. At EIM, log in or sign up for a free investor account and click **Approve**. Do not pass `--no-oauth` or `--header`.

## Skills

Not covered on the page checked.

Verified 2026-12-15 against https://docs.factory.com/cli/configuration/mcp (redirect target of docs.factory.ai)
