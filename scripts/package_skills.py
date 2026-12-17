#!/usr/bin/env python3
"""Build one upload-ready ZIP per skill for Claude (Customize > Skills > Upload).

Usage (from the repo folder):
    python scripts/package_skills.py            # all skills
    python scripts/package_skills.py ig-reel    # just one

ZIPs are written to dist/. Each ZIP holds one folder: <skill-name>/SKILL.md + files.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SKIP = {"__pycache__", ".DS_Store"}
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


def check(skill_dir: Path) -> None:
    md = skill_dir / "SKILL.md"
    if not md.exists():
        raise SystemExit(f"{skill_dir.name}: SKILL.md is missing")
    text = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit(f"{skill_dir.name}: SKILL.md must start with --- frontmatter ---")
    front = m.group(1)
    name = re.search(r"^name:\s*(.+)$", front, re.M)
    if not name or not NAME_RE.match(name.group(1).strip()):
        raise SystemExit(f"{skill_dir.name}: 'name:' must be lowercase letters, digits, hyphens")
    if not re.search(r"^description:", front, re.M):
        raise SystemExit(f"{skill_dir.name}: 'description:' is missing")


def build(skill_dir: Path) -> Path:
    check(skill_dir)
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill_dir.rglob("*")):
            if f.is_file() and not (SKIP & set(f.parts)):
                z.write(f, Path(skill_dir.name) / f.relative_to(skill_dir))
    return out


def main() -> None:
    wanted = sys.argv[1:]
    dirs = [d for d in sorted(SKILLS.iterdir()) if d.is_dir()]
    if wanted:
        dirs = [d for d in dirs if d.name in wanted]
    for d in dirs:
        print("built", build(d).relative_to(ROOT))


if __name__ == "__main__":
    main()
