#!/usr/bin/env python3
"""Zip each skill for upload to clients that take skill archives (for example Claude settings).

    python3 -I scripts/package_skills.py   ->   dist/<skill>.zip

Each archive holds the skill folder (SKILL.md at <skill>/SKILL.md). Standard library only.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    for skill in skills:
        target = dist / f"{skill.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(skill.rglob("*")):
                if path.is_file():
                    archive.write(path, Path(skill.name) / path.relative_to(skill))
        print(f"wrote {target.relative_to(ROOT)}")
    return 0 if skills else 1


if __name__ == "__main__":
    sys.exit(main())
