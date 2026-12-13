# EIM Hot Sheet Rules

Generated from the MCP contract.

<!-- eim:generated hot-sheet-rules (do not edit: scripts/sync_contract.py) -->
| Frequency | Emails | Timezone required |
| --- | --- | --- |
| `instant` | Within about 15 minutes of a new or changed listing. | No |
| `daily` | A 7:00 AM summary every day. | Yes |
| `weekly` | A Monday 7:00 AM summary. | Yes |
| `monthly` | A summary on the 1st of the month at 7:00 AM. | Yes |
| `off` | No emails. | No |

Alert types: `notifyNewListings`, `notifyUpdates` (both on by default).

At most 25 hot sheets per user; names up to 120 characters, unique per user (case is ignored).

The search criteria cannot change after saving; create a new hot sheet for different criteria.

Users manage hot sheets at https://empoweredinvestormarketplace.com/app/account/saved-searches.
<!-- eim:end hot-sheet-rules -->
