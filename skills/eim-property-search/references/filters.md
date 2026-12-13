# EIM Search Filters

Every argument `search_listings` accepts, generated from the MCP contract.

<!-- eim:generated search-filters (do not edit: scripts/sync_contract.py) -->
| Argument | Type | Meaning |
| --- | --- | --- |
| `q` | string | Keywords (name, description, comments); state names are extracted as state filters. |
| `state` | string | Two-letter state, or several separated by commas (any of them). |
| `city` | string | City name or slug; applied only when exactly one state is given. |
| `propertyType` | list of string | Any of these property types. |
| `saleStatus` | list of string | Any of these sale statuses. Default: all. |
| `propertyFilters` | list of integer | Property filter ids from get_search_options; a listing must match all of them. |
| `priceMin` | number | price at least this value |
| `priceMax` | number | price at most this value |
| `bedsMin` | integer | beds at least this value |
| `bedsMax` | integer | beds at most this value |
| `bathsMin` | number | baths at least this value |
| `bathsMax` | number | baths at most this value |
| `sqftMin` | integer | sqft at least this value |
| `sqftMax` | integer | sqft at most this value |
| `unitsMin` | integer | units at least this value |
| `unitsMax` | integer | units at most this value |
| `capRateMin` | number | capRate at least this value |
| `capRateMax` | number | capRate at most this value |
| `cashFlowMin` | number | cashFlow at least this value |
| `cashFlowMax` | number | cashFlow at most this value |
| `roiMin` | number | roi at least this value |
| `roiMax` | number | roi at most this value |
| `roiWithIiddMin` | number | roiWithIidd at least this value |
| `roiWithIiddMax` | number | roiWithIidd at most this value |
| `cocMin` | number | coc at least this value |
| `cocMax` | number | coc at most this value |
| `costPerSqftMin` | number | costPerSqft at least this value |
| `costPerSqftMax` | number | costPerSqft at most this value |
| `rentPerSqftMin` | number | rentPerSqft at least this value |
| `rentPerSqftMax` | number | rentPerSqft at most this value |
| `yearBuiltMin` | integer | yearBuilt at least this value |
| `yearBuiltMax` | integer | yearBuilt at most this value |
| `sort` | string | Default: the website order (newest, with showcased listings first). |
| `page` | integer |  |
| `pageSize` | integer | Rows per page (default 10). |

Page size: default 10, at most 25 rows per call.

Sale statuses (`saleStatus`): `For Sale`, `In Escrow`, `Reservation Pending`, `Sold`.

Property types (`propertyType`, exact values; some contain commas): `Single Family Home - SFR`, `Co-living SFR`, `2,3,4 Plexes & Multi-Family`, `Land`, `Retail`, `Industrial`, `Office`.

Sorts (`sort`): `newest` (Newest Listings), `price_desc` (Price (high → low)), `price_asc` (Price (low → high)), `cap_rate_desc` (Cap rate), `cash_flow_desc` (Cash flow), `roi_desc` (ROI), `roi_with_iidd_desc` (ROI with IIDD).

Property filters (`propertyFilters`) are ids from `get_search_options`; a listing must match all of them.
<!-- eim:end search-filters -->
