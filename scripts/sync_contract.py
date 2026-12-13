#!/usr/bin/env python3
"""Copy the backend MCP contract into this repo and regenerate every generated block.

    python3 -I scripts/sync_contract.py --backend PATH/TO/contract.json

The backend contract is the server's generated contract file. Afterwards review the diff, update the skills and docs by hand where the meaning changed, bump the version
(CHANGELOG.md, .claude-plugin/plugin.json, server.json, gemini-extension.json) and run
scripts/check_contract.py --backend ....
"""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("eim_contract_lib", Path(__file__).resolve().parent / "eim_contract_lib.py")
lib = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lib)

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--backend", type=Path, required=True, help="the server's generated contract.json")
    args = parser.parse_args()
    if not args.backend.is_file():
        print(f"backend contract not found: {args.backend}", file=sys.stderr)
        return 2

    before = lib.CONTRACT.read_bytes() if lib.CONTRACT.is_file() else b""
    shutil.copyfile(args.backend, lib.CONTRACT)
    contract = lib.load_contract()
    if lib.body_sha256(contract) != contract.get("bodySha256"):
        print("the backend contract's bodySha256 does not match its body; regenerate it with ps:mcp-contract", file=sys.stderr)
        return 1

    changed = []
    for path in lib.markdown_files():
        text = path.read_text(encoding="utf-8")
        rendered, unknown = lib.render_blocks(text, contract)
        if unknown:
            print(f"{path.relative_to(lib.ROOT)}: unknown generated blocks {unknown}", file=sys.stderr)
            return 1
        if rendered != text:
            path.write_text(rendered, encoding="utf-8")
            changed.append(str(path.relative_to(lib.ROOT)))

    copied = "updated" if before != lib.CONTRACT.read_bytes() else "unchanged"
    print(f"contract {contract['contractVersion']} {copied}; regenerated: {', '.join(changed) or 'nothing'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
