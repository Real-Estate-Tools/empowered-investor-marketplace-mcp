# Publishing

Maintainer notes for releasing this repository. Placeholders: the GitHub repository `https://github.com/empowered-investor-marketplace/eim-mcp` is **to be confirmed**. It appears in `server.json`, `.claude-plugin/plugin.json` and the client docs.

## MCP Registry (DNS Namespace)

The server name `com.empoweredinvestormarketplace/eim` is the reverse-DNS form of `empoweredinvestormarketplace.com`, so you prove domain ownership with DNS (or HTTP) authentication. The registry is in preview; re-check the pages in Sources before publishing. The registry limits `description` to 100 characters; `server.json` uses 74. The registry verifies you control the namespace, not that the remote URL belongs to you.

1. Install the publisher (macOS/Linux):

   ```bash
   curl -L "https://github.com/modelcontextprotocol/registry/releases/latest/download/mcp-publisher_$(uname -s | tr '[:upper:]' '[:lower:]')_$(uname -m | sed 's/x86_64/amd64/;s/aarch64/arm64/').tar.gz" | tar xz mcp-publisher && sudo mv mcp-publisher /usr/local/bin/
   ```

   Or `brew install mcp-publisher`.

2. Generate a key pair and the TXT record (OpenSSL 3.0 or later; macOS system LibreSSL lacks Ed25519). Keep `key.pem` private and out of the repository:

   ```bash
   MY_DOMAIN="empoweredinvestormarketplace.com"
   openssl genpkey -algorithm Ed25519 -out key.pem
   PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
   echo "${MY_DOMAIN}. IN TXT \"v=MCPv1; k=ed25519; p=${PUBLIC_KEY}\""
   ```

3. Add that TXT record at the **apex** of `empoweredinvestormarketplace.com` (not under `_mcp-auth` or any selector). Wait for propagation and check:

   ```bash
   dig TXT empoweredinvestormarketplace.com +short
   ```

   Remove stale MCPv1 records if you rotate keys.

4. Log in with DNS auth:

   ```bash
   MY_DOMAIN="empoweredinvestormarketplace.com"
   PRIVATE_KEY="$(openssl pkey -in key.pem -noout -text | grep -A3 "priv:" | tail -n +2 | tr -d ' :\n')"
   mcp-publisher login dns --domain "${MY_DOMAIN}" --private-key "${PRIVATE_KEY}"
   ```

5. From the repository root (where `server.json` is), validate and publish:

   ```bash
   mcp-publisher validate
   mcp-publisher publish
   ```

6. Verify:

   ```bash
   curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=com.empoweredinvestormarketplace/eim"
   ```

Alternative: HTTP auth hosts the proof at `https://empoweredinvestormarketplace.com/.well-known/mcp-registry-auth` (no redirects; must be reachable from Google Cloud) and uses `mcp-publisher login http --domain ... --private-key ...`.

Each new release needs a higher `version` in `server.json` before `mcp-publisher publish`. The `$schema` in `server.json` is `https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json`, the version shown in the registry docs on 2026-12-13; check for a newer one.

## Claude Code Marketplace

`.claude-plugin/marketplace.json` lists one plugin, `eim`, from the repository root (`"source": "./"`). The marketplace name is `eim-marketplace`. Users run:

```text
/plugin marketplace add empowered-investor-marketplace/eim-mcp
/plugin install eim@eim-marketplace
```

or `claude plugin marketplace add <owner>/<repo>` then `claude plugin install eim@eim-marketplace` in a shell. Pin a release with `owner/repo#v1.0.0`. Validate before tagging:

```bash
claude plugin validate .
```

Plugins from non-official marketplaces do not auto-update by default; users update with `claude plugin update eim@eim-marketplace`. Because `plugin.json` sets `version`, bump it for every release or users will not receive changes. Plugin manifests may not use names beginning with `claude-`; `eim` is fine. Submitting to Anthropic's own directory is a separate process (see the Claude Code plugin publishing docs).

## Gemini CLI Extension

Users install from GitHub:

```bash
gemini extensions install https://github.com/empowered-investor-marketplace/eim-mcp
```

`gemini-extension.json` supplies the MCP server (`httpUrl`) and `GEMINI.md` as context; `skills/` is bundled. Bump `version` in `gemini-extension.json` with each release.

## Release Checklist

- [ ] Confirm the GitHub repository URL (owner and name). Replace `https://github.com/empowered-investor-marketplace/eim-mcp` everywhere if it differs: `server.json`, `.claude-plugin/plugin.json`, `docs/clients/*.md`, this file, README.
- [ ] Bump `version` consistently in `server.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `gemini-extension.json`.
- [ ] Check all four skills exist under `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
- [ ] Run `python3 -I -m json.tool` on every JSON file and `claude plugin validate .`.
- [ ] Confirm the endpoint still answers at `https://empoweredinvestormarketplace.com/app/mcp` and the discovery documents resolve.
- [ ] Tag and push: `git tag vX.Y.Z && git push origin vX.Y.Z`.
- [ ] Publish to the MCP Registry (steps above).
- [ ] Re-test one client end to end (sign in, run `search_listings`).
- [ ] Re-check the client docs listed in `docs/clients/` if more than a few months have passed.

Sources: [Registry quickstart](https://modelcontextprotocol.io/registry/quickstart), [Registry authentication](https://modelcontextprotocol.io/registry/authentication), [Remote servers](https://modelcontextprotocol.io/registry/remote-servers.md), [Create a marketplace](https://code.claude.com/docs/en/plugin-marketplaces), [Install plugins](https://code.claude.com/docs/en/plugins/install.md), [Gemini extensions](https://geminicli.com/docs/extensions/reference/)

Last checked against official docs: 2026-12-13
