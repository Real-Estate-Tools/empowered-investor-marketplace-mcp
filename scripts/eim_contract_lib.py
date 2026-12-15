"""Shared helpers for the eim-mcp scripts (Python 3 standard library only).

Loaded by path from the other scripts, so they also work under `python3 -I` (isolated mode does not
put the script's folder on sys.path).
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTRACT = ROOT / "contract" / "eim-mcp-contract.json"

BLOCK_RE = re.compile(
    r"(<!-- eim:generated (?P<name>[a-z-]+) \(do not edit: scripts/sync_contract\.py\) -->\n)"
    r"(?P<body>.*?)"
    r"(<!-- eim:end (?P=name) -->)",
    re.S,
)


def load_contract(path: Path = CONTRACT) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def body_of(contract: dict) -> dict:
    return {k: v for k, v in contract.items() if k not in ("contractVersion", "bodySha256")}


def body_sha256(contract: dict) -> str:
    """SHA-256 of the canonical JSON body (same bytes as McpContract::bodySha256 in the backend)."""
    text = json.dumps(body_of(contract), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def tools(contract: dict) -> dict:
    return {tool["name"]: tool for tool in contract["tools"]}


# A period after one of these is not a sentence end ("e.g.", "i.e.", "etc.", "vs.", "approx.", "incl.").
_ABBREVIATION_END = re.compile(r"(?:\b(?:e\.g|i\.e|etc|vs|approx|incl)|\b[a-z])\.$", re.I)


def _first_sentence(text: str) -> str:
    """Return text up to the first period that ends a sentence, skipping common abbreviations."""
    for match in re.finditer(r"\.(?=\s|$)", text):
        head = text[: match.end()]
        if _ABBREVIATION_END.search(head):
            continue
        return head
    return text


def _cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _range_name(key: str) -> str:
    return key[:-3] if key.endswith(("Min", "Max")) else key


def block_tools_table(contract: dict) -> str:
    rows = ["| Tool | What it does | Scope | Changes data |", "| --- | --- | --- | --- |"]
    for tool in contract["tools"]:
        writes = "No" if tool["annotations"].get("readOnlyHint") else "Yes"
        rows.append(
            f"| `{tool['name']}` | {_cell(_first_sentence(tool['description']))} | `{tool['requiredScope']}` | {writes} |"
        )
    return "\n".join(rows) + "\n"


def block_search_filters(contract: dict) -> str:
    props = tools(contract)["search_listings"]["inputSchema"]["properties"]
    search = contract["search"]
    lines = [
        "| Argument | Type | Meaning |",
        "| --- | --- | --- |",
    ]
    for key, schema in props.items():
        kind = schema.get("type", "")
        if kind == "array":
            kind = f"list of {schema.get('items', {}).get('type', 'value')}"
        meaning = schema.get("description", "")
        if not meaning and key.endswith(("Min", "Max")):
            bound = "at least" if key.endswith("Min") else "at most"
            meaning = f"{_range_name(key)} {bound} this value"
        lines.append(f"| `{key}` | {kind} | {_cell(meaning)} |")
    lines += [
        "",
        f"Page size: default {search['defaultPageSize']}, at most {search['maxPageSize']} rows per call.",
        "",
        "Sale statuses (`saleStatus`): " + ", ".join(f"`{s}`" for s in search["saleStatuses"]) + ".",
        "",
        "Property types (`propertyType`, exact values; some contain commas): "
        + ", ".join(f"`{s}`" for s in search["propertyTypes"])
        + ".",
        "",
        "Sorts (`sort`): " + ", ".join(f"`{s['value']}` ({s['label']})" for s in search["sorts"]) + ".",
        "",
        "Property filters (`propertyFilters`) are ids from `get_search_options`; a listing must match all of them.",
    ]
    return "\n".join(lines) + "\n"


def block_hot_sheet_rules(contract: dict) -> str:
    hot = contract["hotSheets"]
    lines = ["| Frequency | Emails | Timezone required |", "| --- | --- | --- |"]
    for freq in hot["frequencies"]:
        lines.append(f"| `{freq['key']}` | {_cell(freq['schedule'])} | {'Yes' if freq['timezoneRequired'] else 'No'} |")
    lines += [
        "",
        "Alert types: " + ", ".join(f"`{a}`" for a in hot["alertTypes"]) + " (both on by default).",
        "",
        f"At most {hot['maxPerUser']} hot sheets per user; names up to {hot['maxNameLength']} characters, unique per user"
        " (case is ignored).",
        "",
        "The search criteria cannot change after saving; create a new hot sheet for different criteria."
        if not hot["criteriaChangeable"]
        else "The search criteria can be changed after saving.",
        "",
        f"Users manage hot sheets at {hot['managePage']}.",
    ]
    return "\n".join(lines) + "\n"


def _fmt(value) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value)


def block_assumptions(contract: dict) -> str:
    pro = contract["proforma"]
    lines = ["| Key | Group | Label | Unit |", "| --- | --- | --- | --- |"]
    for item in pro["assumptions"]:
        lines.append(f"| `{item['key']}` | {item['group']} | {item['label']} | {item['unit']} |")
    lines += ["", "Sources, highest priority first: " + ", ".join(f"`{s}`" for s in pro["sourceOrder"]) + ".", ""]
    defaults = pro["defaults"]
    lines.append("EIM defaults (used when the user, the listing, the network and market data give nothing):")
    lines.append("")
    for group in ("general", "zero", "investorTax", "fallbackFinancing"):
        values = ", ".join(f"`{k}` {_fmt(v)}" for k, v in defaults[group].items())
        lines.append(f"- {group}: {values}")
    lines.append(f"- inflation when no Live CPI is cached: {defaults['inflationFallback']}")
    lines += [
        "",
        f"Engine version {pro['engineVersion']}. Every input key `calculate_proforma` accepts:",
        "",
        ", ".join(f"`{k}`" for k in pro["inputKeys"]) + ".",
    ]
    return "\n".join(lines) + "\n"


BLOCKS = {
    "tools-table": block_tools_table,
    "search-filters": block_search_filters,
    "hot-sheet-rules": block_hot_sheet_rules,
    "assumptions": block_assumptions,
}


def markdown_files() -> list[Path]:
    skip = {".git", "dist", "node_modules"}
    return sorted(p for p in ROOT.rglob("*.md") if not skip.intersection(p.relative_to(ROOT).parts))


def render_blocks(text: str, contract: dict) -> tuple[str, list[str]]:
    """Return the text with every generated block regenerated, and the unknown block names."""
    unknown: list[str] = []

    def replace(match: re.Match) -> str:
        name = match.group("name")
        if name not in BLOCKS:
            unknown.append(name)
            return match.group(0)
        return match.group(1) + BLOCKS[name](contract) + match.group(4)

    return BLOCK_RE.sub(replace, text), unknown
