# Publishing

Maintainer notes for releasing this repository (https://github.com/Real-Estate-Tools/empowered-investor-marketplace-mcp). Everything below was checked against the linked official pages on 2026-12-15. The MCP Registry is in preview; re-check before each release.

## Release Flow

1. Run `python3 -I tests/test_scripts.py` and `python3 -I scripts/check_contract.py` (CI runs both on every push).
2. Bump `version` consistently in `server.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `gemini-extension.json` and `CHANGELOG.md` (the check fails if they differ).
3. Run `claude plugin validate . --strict`.
4. Tag and push: `git tag vX.Y.Z && git push origin vX.Y.Z`. The workflow `.github/workflows/release.yml` then verifies the tag matches the manifests, builds deterministic skill zips (sorted entries, fixed timestamp) and attaches them to the GitHub release, and publishes `server.json` to the MCP Registry.
5. Do the manual submissions below if the listing changed.

CI (`.github/workflows/check.yml`) also validates `server.json` against the registry schema `https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json` and checks each `SKILL.md` frontmatter (via `check_contract.py`).

## MCP Registry (HTTP Domain Auth)

Server name `com.empoweredinvestormarketplace/eim`; domain-based names must be the reverse-DNS of the domain you prove. The registry limits `description` to 100 characters.

1. Generate an Ed25519 key (OpenSSL 3 or later; keep `key.pem` out of the repository) and the proof file:

   ```bash
   openssl genpkey -algorithm Ed25519 -out key.pem
   PUBLIC_KEY="$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)"
   echo "v=MCPv1; k=ed25519; p=${PUBLIC_KEY}"
   ```

2. Set the output as env `MCP_REGISTRY_AUTH_PUBLIC_KEY` on the EIM app; the app serves it as plain text at `https://empoweredinvestormarketplace.com/.well-known/mcp-registry-auth`.
3. Store the private key as the GitHub secret `MCP_REGISTRY_PRIVATE_KEY`:

   ```bash
   openssl pkey -in key.pem -noout -text | grep -A3 "priv:" | tail -n +2 | tr -d ' :\n'
   ```

4. The registry fetches the file itself from Google Cloud: it must answer `200` at a public address (no redirects, at most 4096 bytes, within 10 seconds, no WAF or bot challenge, a reachable AAAA record if one exists). Test with `curl -sS -H 'Accept: text/plain' -A 'mcp-registry/1.0' https://empoweredinvestormarketplace.com/.well-known/mcp-registry-auth`.
5. Publish (by hand or through the release workflow): `mcp-publisher login http --domain empoweredinvestormarketplace.com --private-key "$KEY"`, then `mcp-publisher validate` and `mcp-publisher publish`. Each release needs a higher `version`. Verify: `curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=com.empoweredinvestormarketplace/eim"`.

The workflow pins `MCP_PUBLISHER_VERSION` and verifies the download with cosign, as the registry's own example does. DNS auth (`login dns`, TXT record at the domain apex) is the alternative.

Sources: [Authentication](https://modelcontextprotocol.io/registry/authentication), [GitHub Actions](https://modelcontextprotocol.io/registry/github-actions), [server.json schema](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json).

## Claude Plugin Marketplace (Claude Code)

`.claude-plugin/marketplace.json` lists one plugin, `eim`, from the repository root, marketplace name `eim-marketplace`. Users run `claude plugin marketplace add Real-Estate-Tools/empowered-investor-marketplace-mcp` then `claude plugin install eim@eim-marketplace` (pin with `#vX.Y.Z`). Because `plugin.json` sets `version`, bump it for every release. `plugin.json` carries the directory listing fields `icon`, `documentationUrl`, `supportUrl`, `privacyPolicyUrl` and `termsOfServiceUrl` (Claude Code ignores them at load time; Anthropic's directory reads them; set them only in `plugin.json`, not in the marketplace entry). A `CLAUDE.md` at the plugin root is warned about by `claude plugin validate`, so ours lives at `.claude/CLAUDE.md`. Plugin names may not start with `claude-`.

Source: [Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference), [Publish a plugin](https://code.claude.com/docs/en/plugins/publish.md).

## Anthropic Connectors Directory and Plugin Directory

Submit at <https://claude.ai/directory/manage> (choose **MCP connector**; a paid Claude plan is required, an Owner submits on Team and Enterprise). The plugin is submitted separately in the same portal. Requirements:

- Remote server on `https://`; OAuth 2.0 for authenticated services; every tool has a `title` and `readOnlyHint` or `destructiveHint` (check the contract); tool names at most 64 characters; read and write operations in separate tools; no prompt-injection wording in descriptions; actionable error messages.
- Listing fields: name (100 characters), one-liner (200), description (2,000), one to five categories, documentation URL (`https://empoweredinvestormarketplace.com/app/connect-ai`), privacy policy URL (`.../app/privacy`), support contact (`.../app/support`), icon (`assets/icon.png`), permanent URL slug, company name and website, a primary contact, use cases and what users need first (a free EIM investor account), data-handling answers, seven compliance acknowledgments.
- Test every tool with the MCP Inspector and as a custom connector in Claude before submitting.
- Verified review: a reviewer emails you for test access. Prepare a test account with sample data and **no MFA** (OpenAI requires no MFA; Anthropic asks for a test or sandbox account with sample data). Do not enter credentials in the portal.
- Allowlists: if your firewall limits Anthropic, allow its outbound ranges `160.79.104.0/21` and `153.61.208.0/20` (connector traffic comes from `160.79.104.0/21` or `153.61.216.0/21`, which `153.61.208.0/20` covers). These are shared by all Anthropic customers, so never use them as the only access control. Also make sure a WAF or CDN does not return `403` to them.
- Escalations: `mcp-review@anthropic.com`.

Sources: [Submit a connector](https://claude.com/docs/connectors/building/submission.md), [Review criteria](https://claude.com/docs/connectors/building/review-criteria.md), [Testing](https://claude.com/docs/connectors/building/testing.md), [IP addresses](https://platform.claude.com/docs/en/api/ip-addresses).

## OpenAI App Submission (ChatGPT)

Submit in the OpenAI developer dashboard. Requirements from the submission guide:

- A stable public HTTPS MCP URL and its authentication settings (in the submission ZIP).
- Website plus privacy, terms and support URLs; all four listing URLs are required and must be HTTPS.
- Domain verification: host the exact challenge token as plain text at `https://empoweredinvestormarketplace.com/.well-known/openai-apps-challenge`, returning only the token (not JSON). The EIM app serves it from env `OPENAI_APPS_CHALLENGE_TOKEN`; copy the token from the dashboard.
- A dedicated reviewer test account with login URL and sign-in instructions, sample data, working **without MFA prompts or codes** (enter it in the dashboard Review details, not the ZIP).
- Exactly five positive test cases (prompt, expected tools, expected result) and three negative cases (prompts where the app should not act).
- A demo video URL (`demo_recording_url`) walking through the test cases.
- A primary square app icon of at least 48 by 48 pixels. Screenshots are not listed as required on the page fetched.
- Tools without `readOnlyHint` are treated as writes and ask for confirmation, so annotate read tools.

Source: [Apps SDK submission](https://developers.openai.com/apps-sdk/deploy/submission), [Developer mode](https://developers.openai.com/api/docs/guides/developer-mode).

## Gemini CLI Extensions Gallery

The repository must be public on GitHub, have the topic `gemini-cli-extension` in its About section, and have `gemini-extension.json` at the repository root (or release archive root). Users install with `gemini extensions install https://github.com/Real-Estate-Tools/empowered-investor-marketplace-mcp`. Bump `version` in `gemini-extension.json` each release. Release archives, if used, must be self-contained and named `{platform}.{arch}.{name}.{extension}`. Source: [Releasing extensions](https://geminicli.com/docs/extensions/releasing/).

## VS Code MCP Registry

Not verified: the VS Code docs page fetched does not say how a server enters the VS Code MCP listing; it only lists discovery routes (**MCP: Browse MCP Servers**, the Customization Marketplace via **Chat: Open Customizations** > **Browse**, plugin marketplaces). Publishing to the official MCP Registry (above) is the documented upstream route; confirm in VS Code's docs whether listings are mirrored from it. Source: [MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/customization/mcp-servers).

## Release Checklist

- [ ] Versions consistent (`check_contract.py`) and `CHANGELOG.md` updated.
- [ ] `claude plugin validate . --strict` passes.
- [ ] Endpoint answers at `https://empoweredinvestormarketplace.com/app/mcp`; `/.well-known/oauth-protected-resource`, `/.well-known/mcp-registry-auth` and `/.well-known/openai-apps-challenge` resolve.
- [ ] Tag pushed; release workflow green; zips attached; registry shows the new version.
- [ ] Re-test one client end to end (sign in, run `search_listings`).
- [ ] Re-check client docs in `docs/clients/` if more than a few months have passed.
