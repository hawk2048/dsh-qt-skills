#!/usr/bin/env python3
"""Copy agent.cordis.yml into the plugins list of the preset row in cordis.patch.yml.

The bundle patch is the live declaration and cannot import a file, so the
composition is duplicated there. This script keeps the two copies identical:
edit agent.cordis.yml, run this, commit both.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEGIN = "          # >>> preset-qt-cockpit plugins (generated from agent.cordis.yml)"
END = "          # <<< preset-qt-cockpit plugins"


def main() -> int:
    composition = (ROOT / "agent.cordis.yml").read_text(encoding="utf-8").rstrip("\n")
    patch_path = ROOT / "cordis.patch.yml"
    patch = patch_path.read_text(encoding="utf-8")

    if BEGIN not in patch or END not in patch:
        sys.exit("markers missing in cordis.patch.yml")

    head, rest = patch.split(BEGIN, 1)
    _, tail = rest.split(END, 1)

    body = "\n".join("          " + line if line.strip() else "" for line in composition.split("\n"))
    patch_path.write_text(f"{head}{BEGIN}\n{body}\n{END}{tail}", encoding="utf-8")
    print("synced", len(composition.splitlines()), "lines into cordis.patch.yml")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
