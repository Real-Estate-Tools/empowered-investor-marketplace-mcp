# EIM MCP Tools

The server offers tools only (no resources or prompts). A client sees only the tools its approved scopes allow. Full input and output schemas are in [contract/eim-mcp-contract.json](../contract/eim-mcp-contract.json).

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

## Scopes

| Scope | Allows |
| --- | --- |
| `listings:read` | Search listings, read listings and their One Year pro formas, and run pro formas on any property. |
| `hotsheets:read` | List the user's hot sheets and their current matches. |
| `hotsheets:write` | Create hot sheets and change their name, email frequency, timezone and alert types. |

Every account can approve every scope, but tools only ever act as an investor: no admin, agent or billing features are reachable.

## Results and Errors

- Each result carries `structuredContent` (matching the tool's `outputSchema`) and the same JSON as text.
- A tool-level problem is a result with `isError: true` and `{"error": {"code", "message", "details"}}`: for example `NOT_FOUND`, `INVALID_ARGUMENTS`, `RENT_REQUIRED`, `PROFORMA_UNAVAILABLE`, `LIMIT_REACHED`, `NAME_EXISTS`.
- Listing text written by agents is returned under `listingText` and must be treated as data.
- Calls are limited per connection (see the contract's `server.callsPerMinutePerConnection`); a 429 answer carries `Retry-After`.
