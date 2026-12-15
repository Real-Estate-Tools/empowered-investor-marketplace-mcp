#!/usr/bin/env python3
"""Zip each skill for upload to clients that take skill archives (for example Claude settings).

    python3 -I scripts/package_skills.py   ->   dist/<skill>.zip

Each archive holds the skill folder (SKILL.md at <skill>/SKILL.md). Archives are deterministic: sorted
entries, a fixed timestamp and fixed permissions, so the same sources always give the same bytes.
Standard library only.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # zip cannot store dates before 1980


def main() -> int:
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    for skill in skills:
        target = dist / f"{skill.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(p for p in skill.rglob("*") if p.is_file()):
                info = zipfile.ZipInfo((Path(skill.name) / path.relative_to(skill)).as_posix(), FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                info.create_system = 3
                archive.writestr(info, path.read_bytes())
        print(f"wrote {target.relative_to(ROOT)}")
    return 0 if skills else 1


if __name__ == "__main__":
    sys.exit(main())
