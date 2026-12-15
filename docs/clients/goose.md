# Goose

Goose supports remote Streamable HTTP extensions with automatic OAuth client registration. SSE is not supported by Goose, which is fine because EIM uses Streamable HTTP.

## Requirements

- Goose desktop or CLI. No plan limits (open source).
- A browser on the same computer; the callback runs on `127.0.0.1` with an ephemeral port. If the authorization server needs a fixed redirect, set `GOOSE_OAUTH_CALLBACK_PORT` (EIM does not).

## Connect

Desktop: sidebar > **Extensions** > **Add custom extension**, type Streamable HTTP, URL below.

CLI, one session:

```bash
goose session --with-streamable-http-extension "https://empoweredinvestormarketplace.com/app/mcp"
```

CLI, permanent: `goose configure` > **Add Extension** > **Remote Extension (Streamable HTTP)**.

Or `config.yaml` (macOS: `~/.config/goose/config.yaml`):

```yaml
extensions:
  eim:
    name: eim
    type: streamable_http
    uri: https://empoweredinvestormarketplace.com/app/mcp
    enabled: true
```

The docs list the remote fields as `name`, `type`, `uri`, `client_id`, `client_secret_key`, `scopes`, `enabled`, `timeout`. The exact top-level layout of `config.yaml` is based on a third-party description and not on the page checked; prefer the UI or `goose configure`. Do not set `client_id`.

## Sign In

Goose gets a client ID automatically via Client ID Metadata Documents or Dynamic Client Registration. A browser opens at EIM: log in or sign up, then click **Approve**.

## Skills

The Skills platform extension is enabled by default and loads built-in and filesystem skills. Where Goose looks for skill folders is not confirmed on the page checked (it links to a "Using Skills" guide). Fallback: paste `SKILL.md` into your recipe or instructions.

## Troubleshooting

- **Timeout on startup:** raise `timeout` for the extension.
- **Wrong key:** config uses `uri`, while deeplinks use `url`.
- **Browser flow fails:** set `GOOSE_OAUTH_CALLBACK_PORT` and retry.

Sources: [Using extensions](https://goose-docs.ai/docs/getting-started/using-extensions)

Verified 2026-12-15 against https://goose-docs.ai/docs/getting-started/using-extensions
