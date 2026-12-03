#!/usr/bin/env python3
"""Paketiert Skills aus skills/<name>/ als dist/<name>.skill (ZIP).

Aufruf (im Hauptordner des Repos):
    python3 tools/package_skill.py planform     # einen Skill
    python3 tools/package_skill.py --all        # alle Skills unter skills/

Ins Paket kommt der Skill-Ordner ohne Systemdateien. README, Bilder und
Testfälle gehören nach docs/<name>/ bzw. evals/<name>/ – liegen sie trotzdem
im Skill-Ordner, warnt das Skript (npx skills add würde sie mitkopieren).
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
WARN_TOP = {"README.md", "docs", "evals", "CHANGELOG.md"}
WARN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
EXCLUDE_ANY = {".DS_Store", "__pycache__", ".git"}


def check(skill_dir: Path) -> list[str]:
    errors = []
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return [f"{skill_dir.name}: SKILL.md fehlt."]
    text = md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return [f"{skill_dir.name}: SKILL.md hat keinen Frontmatter-Block (--- … ---)."]
    front = m.group(1)
    name = re.search(r"^name:\s*(.+)$", front, re.M)
    desc = re.search(r"^description:\s*(.+)$", front, re.M)
    if not name:
        errors.append(f"{skill_dir.name}: 'name' fehlt im Frontmatter.")
    elif name.group(1).strip() != skill_dir.name:
        errors.append(f"{skill_dir.name}: 'name' ({name.group(1).strip()}) passt nicht zum Ordnernamen.")
    if not desc or not desc.group(1).strip():
        errors.append(f"{skill_dir.name}: 'description' fehlt im Frontmatter.")
    return errors


def included(rel: Path) -> bool:
    return not any(p in EXCLUDE_ANY for p in rel.parts)


def warnings(skill_dir: Path, files: list[Path]) -> list[str]:
    out = []
    for f in files:
        rel = f.relative_to(skill_dir)
        if rel.parts[0] in WARN_TOP or f.suffix.lower() in WARN_EXT:
            out.append(f"{skill_dir.name}/{rel} gehört nach docs/ oder evals/ – wird sonst mitinstalliert.")
    return out


def package(name: str) -> int:
    skill_dir = SKILLS / name
    if not skill_dir.is_dir():
        print(f"FEHLER: {skill_dir} gibt es nicht.")
        return 1
    errors = check(skill_dir)
    if errors:
        for e in errors:
            print(f"FEHLER: {e}")
        return 1
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{name}.skill"
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file() and included(p.relative_to(skill_dir)))
    for w in warnings(skill_dir, files):
        print(f"WARNUNG: {w}")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, Path(name) / f.relative_to(skill_dir))
    size = out.stat().st_size / 1024
    print(f"Paketiert: {out.relative_to(ROOT)} – {len(files)} Dateien, {size:.0f} KB")
    return 0


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    names = sorted(p.name for p in SKILLS.iterdir() if p.is_dir()) if argv == ["--all"] else argv
    return max(package(n) for n in names)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
