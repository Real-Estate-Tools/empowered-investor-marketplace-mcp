#!/usr/bin/env python3
"""Check this repo against its MCP contract (Python 3 standard library only).

    python3 -I scripts/check_contract.py [--backend PATH/TO/app/docs/mcp/contract.json]

Checks: the contract parses and its bodySha256 is right; with --backend, the copy is byte-identical to
the backend's; every tool named in the skills and docs exists; every tool is documented; generated
blocks are current; manifests point at the contract's server URL; versions agree; skill frontmatter
is valid. Exit 1 with a list of problems, else 0.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("eim_contract_lib", Path(__file__).resolve().parent / "eim_contract_lib.py")
lib = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lib)

TOOL_MENTION = re.compile(r"`((?:search|get|list|create|update|calculate|delete)_[a-z_]+)`")
VERSION_HEADING = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.M)
MANIFESTS = [
    ".mcp.json",
    ".vscode/mcp.json",
    ".cursor/mcp.json",
    "gemini-extension.json",
    "server.json",
    ".claude-plugin/plugin.json",
]
VERSIONED = [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "server.json", "gemini-extension.json"]
REPO_URL = "https://github.com/Real-Estate-Tools/empowered-investor-marketplace-mcp"
# Any reference to a GitHub repository of this project (by URL or owner/repo shorthand) must be REPO_URL.
PROJECT_REPO_RE = re.compile(
    r"(?:https?://github\.com/(?P<url>[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]*(?:eim|empowered)[A-Za-z0-9_.-]*))"
    r"|(?<![\w./:-])(?P<short>[A-Za-z0-9][A-Za-z0-9_-]*/(?:eim-mcp|empowered-investor-marketplace(?:-mcp)?))(?![\w/-]|\.[a-z])",
    re.I,
)
CANONICAL_SLUG = REPO_URL.rsplit("github.com/", 1)[1].lower()
TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".toml", ".py", ".txt"}
SKILLS = ["eim-property-search", "eim-property-proforma", "eim-hot-sheet-builder", "eim-compare-properties"]


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def _frontmatter(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def foreign_repo_urls(text: str) -> list[str]:
    """Return references to this project's GitHub repository that are not the canonical one."""
    found = []
    for match in PROJECT_REPO_RE.finditer(text):
        slug = re.sub(r"(\.git)?[.,;:)\]]*$", "", match.group("url") or match.group("short")).lower()
        if slug != CANONICAL_SLUG:
            found.append(match.group(0))
    return found


def _version_of(data: dict):
    """The version of a manifest; for marketplace.json, the version of its plugin entries (all must agree)."""
    if "plugins" in data:
        versions = {plugin.get("version") for plugin in data["plugins"]}
        return versions.pop() if len(versions) == 1 else sorted(map(str, versions))
    return data.get("version")


def check(backend: Path | None) -> list[str]:
    problems: list[str] = []
    root = lib.ROOT
    try:
        contract = lib.load_contract()
    except (OSError, ValueError) as error:
        return [f"contract/eim-mcp-contract.json does not parse: {error}"]

    if lib.body_sha256(contract) != contract.get("bodySha256"):
        problems.append("contract bodySha256 does not match its body (edited by hand?). Run scripts/sync_contract.py.")

    if backend is not None:
        if not backend.is_file():
            problems.append(f"backend contract not found: {backend}")
        elif backend.read_bytes() != lib.CONTRACT.read_bytes():
            problems.append(
                f"contract copy differs from the backend ({backend}). Run: python3 -I scripts/sync_contract.py --backend {backend}"
            )

    names = set(lib.tools(contract))
    docs_text = ""
    for path in lib.markdown_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root)
        for mention in sorted(set(TOOL_MENTION.findall(text))):
            if mention not in names:
                problems.append(f"{rel}: names unknown tool `{mention}`")
        rendered, unknown = lib.render_blocks(text, contract)
        for name in unknown:
            problems.append(f"{rel}: unknown generated block '{name}'")
        if rendered != text:
            problems.append(f"{rel}: generated blocks are out of date. Run scripts/sync_contract.py.")
        if rel.parts[0] in ("docs", "README.md") or rel.name == "README.md":
            docs_text += text

    tools_doc = root / "docs" / "tools.md"
    tools_text = tools_doc.read_text(encoding="utf-8") if tools_doc.is_file() else ""
    for name in sorted(names):
        if f"`{name}`" not in tools_text:
            problems.append(f"docs/tools.md does not document `{name}`")
    readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").is_file() else ""
    for name in sorted(names):
        if f"`{name}`" not in readme:
            problems.append(f"README.md does not mention `{name}`")

    url = contract["server"]["url"]
    for rel in MANIFESTS:
        path = root / rel
        if not path.is_file():
            problems.append(f"{rel} is missing")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            problems.append(f"{rel} does not parse: {error}")
            continue
        found = list(_strings(data))
        if url not in found:
            problems.append(f"{rel} does not point at {url}")
        for value in found:
            if value.startswith("http") and "/app/mcp" in value and value != url:
                problems.append(f"{rel} has a non-canonical server URL: {value}")

    changelog = root / "CHANGELOG.md"
    match = VERSION_HEADING.search(changelog.read_text(encoding="utf-8")) if changelog.is_file() else None
    if match is None:
        problems.append("CHANGELOG.md has no '## [X.Y.Z]' entry")
    else:
        version = match.group(1)
        for rel in VERSIONED:
            path = root / rel
            if path.is_file():
                try:
                    found = _version_of(json.loads(path.read_text(encoding="utf-8")))
                except ValueError:
                    continue
                if found != version:
                    problems.append(f"{rel} version {found} differs from CHANGELOG {version}")
        notes = changelog.read_text(encoding="utf-8")
        if f"contract {contract['contractVersion']}" not in notes:
            problems.append(f"CHANGELOG.md does not mention contract {contract['contractVersion']}")

    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if (
            path.is_file()
            and path.suffix in TEXT_SUFFIXES
            and not {".git", "dist", "__pycache__"} & set(rel.parts)
            and rel.name != "check_contract.py"
            and rel.parts[0] != "tests"
        ):
            for bad in foreign_repo_urls(path.read_text(encoding="utf-8")):
                problems.append(f"{rel}: repository reference '{bad}' is not {REPO_URL}")

    if (root / "CLAUDE.md").exists():
        problems.append("CLAUDE.md at the plugin root fails 'claude plugin validate --strict'; keep it at .claude/CLAUDE.md")
    if not (root / ".claude" / "CLAUDE.md").is_file():
        problems.append(".claude/CLAUDE.md is missing")
    plugin_path = root / ".claude-plugin" / "plugin.json"
    if plugin_path.is_file():
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        for field in ("homepage", "repository", "icon", "documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"):
            if not plugin.get(field):
                problems.append(f".claude-plugin/plugin.json is missing '{field}'")
        if plugin.get("repository") != REPO_URL:
            problems.append(f".claude-plugin/plugin.json repository must be {REPO_URL}")
        if plugin.get("icon") and not (root / plugin["icon"]).is_file():
            problems.append(f".claude-plugin/plugin.json icon {plugin['icon']} does not exist")
    server_path = root / "server.json"
    if server_path.is_file():
        server = json.loads(server_path.read_text(encoding="utf-8"))
        if server.get("repository", {}).get("url") != REPO_URL:
            problems.append(f"server.json repository.url must be {REPO_URL}")

    for skill in SKILLS:
        path = root / "skills" / skill / "SKILL.md"
        if not path.is_file():
            problems.append(f"skills/{skill}/SKILL.md is missing")
            continue
        meta = _frontmatter(path.read_text(encoding="utf-8"))
        if meta.get("name") != skill:
            problems.append(f"skills/{skill}/SKILL.md frontmatter name must be '{skill}'")
        description = meta.get("description", "")
        if not description or len(description) > 1024:
            problems.append(f"skills/{skill}/SKILL.md needs a description of 1 to 1024 characters")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--backend", type=Path, help="the backend's app/docs/mcp/contract.json")
    args = parser.parse_args()
    problems = check(args.backend)
    if problems:
        print("eim-mcp contract check failed:")
        for problem in problems:
            print(f"- {problem}")
        return 1
    contract = lib.load_contract()
    print(f"eim-mcp contract check passed (contract {contract['contractVersion']}, {len(contract['tools'])} tools).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
