# Changelog

## [1.1.0] - 2026-12-15

- For contract 1.1.0 of the EIM MCP server: works with the 2026-07-28 protocol (Claude Code), sign-in for claude.ai, ChatGPT, Codex and VS Code (Client ID Metadata Documents), `state` accepts full names, `update_hot_sheet` marked destructive, tool schemas valid JSON Schema 2020-12 and draft-07. Listing rows drop the duplicate `detailUrl` field (use `url`); `purchasePrice` must be at least 1. Contract 1.0.0 was never released, so these ship as a minor version.
- Client guides re-verified against vendor docs on 2026-12-15; new guides for GitHub Copilot CLI, Antigravity, Kiro, OpenCode, LM Studio, Continue, Roo Code, Copilot Studio, Le Chat, Perplexity, Raycast and Factory; GitHub Copilot cloud agent marked unsupported.
- Repository URL is now `https://github.com/Real-Estate-Tools/empowered-investor-marketplace-mcp`; `scripts/check_contract.py` rejects any other repository URL, checks `marketplace.json` versions and the plugin listing fields.
- Plugin listing fields and icon, `.claude/CLAUDE.md`, deterministic skill zips, release workflow, `server.json` schema check.

## [1.0.0] - 2026-12-13

- First release, for contract 1.0.0 of the EIM MCP server (`https://empoweredinvestormarketplace.com/app/mcp`): 10 tools for listing search, One Year pro formas and hot sheets, OAuth sign-in with automatic client registration.
- Skills: `eim-property-search`, `eim-property-proforma`, `eim-hot-sheet-builder`, `eim-compare-properties`.
- Client setup docs and manifests: Claude, Claude Code (plugin marketplace), ChatGPT, Codex, Cursor, VS Code, Gemini CLI, Windsurf, Cline, Zed, Goose, JetBrains, Amp and generic MCP clients; MCP Registry `server.json`.
- `scripts/check_contract.py`, `scripts/sync_contract.py` and `scripts/package_skills.py` (standard library only).
