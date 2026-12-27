#!/usr/bin/env python3
"""Rebuild downloads/ from skill/. Run: python build.py"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
SKILL = ROOT / "skill" / "job-hunt-denmark"
OUT = ROOT / "downloads"
FENCE = "~~~~"


def main():
    OUT.mkdir(exist_ok=True)
    files = sorted(p for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts)

    with zipfile.ZipFile(OUT / "job-hunt-denmark.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for path in files:
            # A fixed date keeps the ZIP identical when nothing has changed
            info = zipfile.ZipInfo(path.relative_to(SKILL.parent).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, path.read_bytes())

    main_text = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2].strip()
    parts = [
        main_text,
        "## About this file\n\nEverything is in this one file. When the text says to read "
        "`references/...` or use `scripts/...`, find the part with that name below. To use the "
        "script, first save its code as a file with the same name.",
    ]
    for path in files:
        name = path.relative_to(SKILL).as_posix()
        text = path.read_text(encoding="utf-8").strip()
        if name.startswith("references/"):
            parts.append(f"---\n\n<!-- {name} -->\n\n**FILE: {name}**\n\n{text}")
        elif name.startswith("scripts/"):
            kind = "python" if path.suffix == ".py" else "json"
            parts.append(f"---\n\n**FILE: {name}**\n\n{FENCE}{kind}\n{text}\n{FENCE}")
    (OUT / "job-hunt-all-in-one.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print("Built:", *(p.name for p in sorted(OUT.iterdir())))


if __name__ == "__main__":
    main()
