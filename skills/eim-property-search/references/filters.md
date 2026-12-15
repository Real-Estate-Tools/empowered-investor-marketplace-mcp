# EIM Search Filters

Every argument `search_listings` accepts, generated from the MCP contract.

<!-- eim:generated search-filters (do not edit: scripts/sync_contract.py) -->
| Argument | Type | Meaning |
| --- | --- | --- |
| `q` | string | Keywords (name, description, comments); state names are extracted as state filters. |
| `state` | string | US state as a two-letter code or full name (case-insensitive), or several separated by commas (any of them), e.g. "AZ,Texas". |
| `city` | string | City name or slug; applied only when exactly one state is given. |
| `propertyType` | list of string | Any of these property types. |
| `saleStatus` | list of string | Any of these sale statuses. Default: all. |
| `propertyFilters` | list of integer | Property filter ids from get_search_options; a listing must match all of them. |
| `priceMin` | number | Minimum (inclusive). |
| `priceMax` | number | Maximum (inclusive). |
| `bedsMin` | integer | Minimum (inclusive). |
| `bedsMax` | integer | Maximum (inclusive). |
| `bathsMin` | number | Minimum (inclusive). |
| `bathsMax` | number | Maximum (inclusive). |
| `sqftMin` | integer | Minimum (inclusive). |
| `sqftMax` | integer | Maximum (inclusive). |
| `unitsMin` | integer | Minimum (inclusive). |
| `unitsMax` | integer | Maximum (inclusive). |
| `capRateMin` | number | Minimum (inclusive). |
| `capRateMax` | number | Maximum (inclusive). |
| `cashFlowMin` | number | Minimum (inclusive). |
| `cashFlowMax` | number | Maximum (inclusive). |
| `roiMin` | number | Minimum (inclusive). |
| `roiMax` | number | Maximum (inclusive). |
| `roiWithIiddMin` | number | Minimum (inclusive). |
| `roiWithIiddMax` | number | Maximum (inclusive). |
| `cocMin` | number | Minimum (inclusive). |
| `cocMax` | number | Maximum (inclusive). |
| `costPerSqftMin` | number | Minimum (inclusive). |
| `costPerSqftMax` | number | Maximum (inclusive). |
| `rentPerSqftMin` | number | Minimum (inclusive). |
| `rentPerSqftMax` | number | Maximum (inclusive). |
| `yearBuiltMin` | integer | Minimum (inclusive). |
| `yearBuiltMax` | integer | Maximum (inclusive). |
| `sort` | string | Default: the website order (newest, with showcased listings first). |
| `page` | integer | Page number, 1-based (default 1). |
| `pageSize` | integer | Rows per page (default 10; 10 recommended). |

Page size: default 10, at most 25 rows per call.

Sale statuses (`saleStatus`): `For Sale`, `In Escrow`, `Reservation Pending`, `Sold`.

Property types (`propertyType`, exact values; some contain commas): `Single Family Home - SFR`, `Co-living SFR`, `2,3,4 Plexes & Multi-Family`, `Land`, `Retail`, `Industrial`, `Office`.

Sorts (`sort`): `newest` (Newest Listings), `price_desc` (Price (high → low)), `price_asc` (Price (low → high)), `cap_rate_desc` (Cap rate), `cash_flow_desc` (Cash flow), `roi_desc` (ROI), `roi_with_iidd_desc` (ROI with IIDD).

Property filters (`propertyFilters`) are ids from `get_search_options`; a listing must match all of them.
<!-- eim:end search-filters -->
