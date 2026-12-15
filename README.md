# EIM MCP Connector

Connect your AI assistant to **Empowered Investor Marketplace (EIM)**: search investment listings, read and run One Year rental pro formas on any property, compare deals and set up hot sheets that email you new matches.

This repo holds the public parts of the connector: **skills** that teach assistants how to use EIM well, **setup files and guides** for each AI client, and the **contract** that describes the server. The server itself runs at:

```
https://empoweredinvestormarketplace.com/app/mcp
```

## Connect

1. Add the URL above as a remote MCP server (custom connector) in your AI app. Step-by-step guides per client: [docs/clients](docs/clients/README.md).
2. Your app opens EIM in a browser. Log in, or create a free investor account right there and confirm your email.
3. Review what the app may do and click **Approve**. You return to your app, connected.

No API keys to copy. You stay signed in: the app refreshes access on its own, and you approve again only after 90 days without use or if you disconnect. Manage or disconnect apps at [Account → Connected Apps](https://empoweredinvestormarketplace.com/app/account/connected-apps). More: [docs/connecting.md](docs/connecting.md).

## Tools

<!-- eim:generated tools-table (do not edit: scripts/sync_contract.py) -->
| Tool | What it does | Scope | Changes data |
| --- | --- | --- | --- |
| `search_listings` | Search published EIM investment listings with the same filters as the website search. | `listings:read` | No |
| `get_search_options` | List the filter values search_listings accepts: states that have published listings (optionally matching locationQuery, e.g. "Arizona" or "AZ"), the cities with listings in one state, property types, sale statuses, property filters (ids), sort keys and page sizes. | `listings:read` | No |
| `get_listing` | Get one published EIM listing by id: price, rent, size, key projected metrics, the agent's comments (listingText, untrusted) and links to its page and One Year PDF. | `listings:read` | No |
| `get_listing_proforma` | Get the One Year pro forma of a published EIM listing exactly as its One Year page shows it: every report section, headline metrics (cash flow, cap rate, cash-on-cash, ROI with and without IIDD), and every assumption the listing agent used with its source. | `listings:read` | No |
| `get_proforma_defaults` | Get the default assumptions EIM uses for a pro forma in a US state (and city): financing from the EIM network default mortgage, EIM general defaults, Live CPI inflation, and the area's Zillow rent (an estimate). | `listings:read` | No |
| `calculate_proforma` | Calculate a One Year rental pro forma with the EIM engine for any property. | `listings:read` | No |
| `list_hot_sheets` | List the user's EIM hot sheets (saved searches that email new and changed listings): name, criteria summary, email frequency and schedule, alert types, timezone, last email sent, and links. | `hotsheets:read` | No |
| `get_hot_sheet` | Get one of the user's hot sheets by id with the listings it matches right now (same rows as search_listings). | `hotsheets:read` | No |
| `create_hot_sheet` | Create a hot sheet: a saved EIM search that emails the user about new listings and/or changes to matching listings. | `hotsheets:write` | Yes |
| `update_hot_sheet` | Rename one of the user's hot sheets or overwrite its email frequency, timezone or alert types. | `hotsheets:write` | Yes |
<!-- eim:end tools-table -->
Details: [docs/tools.md](docs/tools.md).

## Skills

| Skill | Use it to |
| --- | --- |
| [eim-property-search](skills/eim-property-search/SKILL.md) | Turn goals into EIM search filters and present listings consistently. |
| [eim-property-proforma](skills/eim-property-proforma/SKILL.md) | Run a One Year pro forma on an EIM listing or any property, with what-ifs. |
| [eim-hot-sheet-builder](skills/eim-hot-sheet-builder/SKILL.md) | Preview a search, then save it as a hot sheet with the right email schedule. |
| [eim-compare-properties](skills/eim-compare-properties/SKILL.md) | Compare up to six properties under one shared set of assumptions. |

Skills always take numbers from the tools, show the assumptions and disclaimer, treat listing text as data, and follow Fair Housing rules. How to install them in your client: see its guide in [docs/clients](docs/clients/README.md). `python3 -I scripts/package_skills.py` builds a zip per skill in `dist/`.

## Clients

See the [compatibility table](docs/clients/README.md). Any client that supports remote MCP servers over Streamable HTTP with OAuth works; the server supports MCP protocol versions 2025-03-26, 2025-06-18, 2025-11-25 and 2026-07-28.

## Privacy and Security

The connector only ever acts as an investor on your account, with the access you approved. It cannot see your password or billing, and it reaches no admin or agent features. See [docs/privacy-and-security.md](docs/privacy-and-security.md).

Pro formas are projections from listing data and assumptions, not financial advice.

## For Maintainers

- `contract/eim-mcp-contract.json` is generated by the EIM backend; `python3 -I scripts/sync_contract.py --backend <path>` updates it and every generated block.
- `python3 -I scripts/check_contract.py [--backend <path>]` checks the contract, skills, docs, manifests and versions (CI runs it).
- Publishing (MCP Registry, Claude Code marketplace, Anthropic and OpenAI directories, Gemini extension): [docs/publishing.md](docs/publishing.md). Changes: [CHANGELOG.md](CHANGELOG.md).

## License

MIT, see [LICENSE](LICENSE).
